"""Style regressions using the shared ComfyUI CPU registry."""

from types import SimpleNamespace
from unittest.mock import patch

import torch


class StyleDeviceTests:
    def test_clownstyle_masks_reach_the_selected_block(self):
        mask = torch.arange(16, dtype=torch.float32).reshape(1, 4, 4) / 16
        expected = mask[0, ::2, ::2].flatten()
        for name, kind, attr, target in (
            ("ClownStyle_Block_MMDiT", "single", "attn", lambda b: b.img),
            ("ClownStyle_Attn_MMDiT", "double", "q_proj", lambda b: b.img.ATTN),
            ("ClownStyle_Block_UNet", "input", "res", lambda b: b),
            ("ClownStyle_Attn_UNet", "output", "q_proj", lambda b: b.spatial_block.TFMR.ATTN1),
        ):
            with self.subTest(node=name):
                node = self.registry[name]()
                options = {attr: 1.0}
                if name.endswith("MMDiT"):
                    options["apply_to"] = "img"
                blocks, = node.main(block_type=kind, block_list="0", mask=mask, **options)
                model = blocks["StyleMMDiT"]
                owner = getattr(model, kind + "_blocks")[0]
                if name.endswith("UNet"):
                    # Match ReUNetModel's slices and a downsampled spatial transformer.
                    model.set_len(4, 4, slice(None, -1), slice(None, -1), HEADS=10)
                else:
                    model.set_len(2, 2, slice(0, 4), slice(4, None), HEADS=1)
                block = target(owner)
                self.assertEqual(block.mask[0].device, model.device)
                x = torch.zeros(2, 32, 2, 2)
                x[1] = 1
                if kind == "output":
                    x = owner.spatial_block(x, "spatial_norm_in")
                if kind != "input":
                    x = x.movedim(1, -1).flatten(1, 2).contiguous()
                actual = block(x, attr)[0]
                if kind == "input":
                    actual = actual.movedim(0, -1).flatten(0, 1)
                torch.testing.assert_close(actual, expected[:, None].expand_as(actual))

    @torch.no_grad()
    def test_redux_wct_respects_eigh_device_for_cpu_features(self):
        redux = self.module("flux.redux")
        features = torch.arange(12, dtype=torch.float32).reshape(1, 4, 3) / 12
        clip = SimpleNamespace(last_hidden_state=features)
        original_to = torch.Tensor.to

        def simulate_transfer(tensor, *args, **kwargs):
            if args and isinstance(args[0], torch.device) and args[0].type == "mps":
                args = (torch.device("cpu"), *args[1:])
            return original_to(tensor, *args, **kwargs)

        for device, expected in (("cpu", torch.float64), ("mps", torch.float32)):
            with self.subTest(device=device), \
                    patch.object(redux, "get_torch_device", return_value=torch.device(device)), \
                    patch.object(torch.Tensor, "to", simulate_transfer), \
                    patch.object(torch.linalg, "eigh", wraps=torch.linalg.eigh) as eigh:
                encoder = redux.ReReduxImageEncoder(redux_dim=3, txt_in_features=4)
                encoder.style_dtype = torch.float64
                for layer in (encoder.redux_up, encoder.redux_down):
                    torch.nn.init.eye_(layer.weight)
                    torch.nn.init.zeros_(layer.bias)
                result, = encoder.feature_match([[torch.eye(4).unsqueeze(0), {}]], clip)
                self.assertEqual([call.args[0].dtype for call in eigh.call_args_list], [expected, expected])
                self.assertTrue(torch.isfinite(result[0][0]).all())
