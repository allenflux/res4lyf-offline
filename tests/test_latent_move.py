"""Latent transfer checks for the shared ComfyUI test fixture."""

from types import SimpleNamespace
from unittest.mock import patch

import torch


class LatentMoveTests:
    def test_latent_move_keeps_runtime_handles_and_copies_metadata(self):
        ops = self.module("nodes_latents")
        guider = SimpleNamespace(model_patcher=SimpleNamespace(model=torch.nn.Linear(2, 2)))
        source = {"samples": torch.ones(1, 4, 2, 2), "guider": guider, "sampler": object(),
                  "state_info": {"raw_x": torch.ones(1, dtype=torch.float64), "steps": [1]}}
        moved, = ops.latent_to_cuda().main(source, to_cuda=False)
        self.assertIs(moved["guider"], guider)
        self.assertIs(moved["sampler"], source["sampler"])
        self.assertEqual(moved["state_info"]["raw_x"].dtype, torch.float64)
        moved["state_info"]["steps"].append(2)
        self.assertEqual(source["state_info"]["steps"], [1])

    def test_latent_move_clamps_fp64_per_tensor(self):
        import comfy.model_management as mm
        from comfy.nested_tensor import NestedTensor

        ops = self.module("nodes_latents")
        samples = NestedTensor([torch.ones(2, dtype=torch.float64), torch.ones(1, dtype=torch.float16)])
        source, = ops.latent_to_raw_x().main({"samples": samples, "indices": torch.arange(2)})
        # Exercise the no-fp64 path on a CPU host without allocating an accelerator tensor.
        with patch.object(ops, "get_torch_device", return_value=torch.device("meta")), \
                patch.object(mm, "is_directml_enabled", return_value=True, create=True):
            moved, = ops.latent_to_cuda().main(source, to_cuda=True)
            partial, = ops.latent_to_cuda().main(source, to_cuda=True, full_latent=False)
            raw, = ops.latent_to_raw_x().main(moved)
        for result in (moved, partial):
            self.assertEqual([t.dtype for t in result["samples"].unbind()], [torch.float32, torch.float16])
            self.assertEqual(result["samples"].device.type, "meta")
        self.assertEqual(moved["indices"].dtype, torch.int64)
        self.assertEqual(moved["state_info"]["raw_x"].dtype, torch.float32)
        self.assertEqual(raw["state_info"]["raw_x"].dtype, torch.float32)
        self.assertIs(partial["state_info"], source["state_info"])
        self.assertEqual(source["state_info"]["raw_x"].dtype, torch.float64)
        self.assertEqual(source["samples"].device.type, "cpu")
