"""CPU regressions. Run unittest discovery in a fresh process with ComfyUI on PYTHONPATH."""

import asyncio
from importlib import import_module
from importlib.util import find_spec
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import torch

if __package__:
    from .test_chain_state import ChainStateTests
    from .test_latent_move import LatentMoveTests
    from .test_style_devices import StyleDeviceTests
else:
    from test_chain_state import ChainStateTests
    from test_latent_move import LatentMoveTests
    from test_style_devices import StyleDeviceTests


@unittest.skipUnless(find_spec("comfy"), "requires the ComfyUI runtime")
class UpstreamCompatibility(ChainStateTests, LatentMoveTests, StyleDeviceTests, unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from comfy.cli_args import args
        from aiohttp import web

        args.cpu = True
        import nodes
        import server

        root = Path(__file__).resolve().parents[1]
        core_multiply = nodes.NODE_CLASS_MAPPINGS.get("ConditioningMultiply")
        routes = SimpleNamespace(routes=web.RouteTableDef())
        with patch.object(server.PromptServer, "instance", routes, create=True):
            loaded = asyncio.run(nodes.load_custom_node(str(root), ignore=set(nodes.NODE_CLASS_MAPPINGS)))
        if not loaded:
            raise RuntimeError("ComfyUI failed to load the node pack")
        cls.registry = nodes.NODE_CLASS_MAPPINGS
        cls.core_multiply = core_multiply
        cls.package = cls.registry["Sigmas Easing"].__module__.rsplit(".", 1)[0]

    def module(self, name):
        return import_module("." + name, self.package)

    def test_registration_keeps_builtin_and_easing(self):
        if self.core_multiply is not None:
            self.assertIs(self.registry["ConditioningMultiply"], self.core_multiply)
            self.assertIsNot(self.registry["RES4LYFConditioningMultiply"], self.core_multiply)
        easing = self.registry["Sigmas Easing"]()
        sigmas = torch.tensor([1., .75, .5, .25, 0.])
        result, = easing.main(sigmas, "cubic", "in_out", True, True, 1.0)
        torch.testing.assert_close(result, torch.tensor([1., .9375, .5, .0625, 0.]))

    def test_rotary_embeddings_with_and_without_directml_hook(self):
        import comfy.model_management as mm

        positions = torch.arange(4).reshape(1, 4)
        for name in ("flux.math", "chroma.math"):
            rope = self.module(name).rope
            with self.subTest(module=name), patch.dict(vars(mm)):
                vars(mm).pop("is_directml_enabled", None)
                baseline = rope(positions, 8, 10000)
                self.assertEqual(baseline.shape, (1, 4, 4, 2, 2))
                self.assertTrue(torch.isfinite(baseline).all())
                torch.testing.assert_close(baseline[0, 0, 0], torch.eye(2))
                for enabled in (False, True):
                    mm.is_directml_enabled = Mock(return_value=enabled)
                    torch.testing.assert_close(rope(positions, 8, 10000), baseline)

    def test_precision_accounts_for_work_and_model_devices(self):
        import comfy.model_management as mm

        clamp = self.module("helper").clamp_dtype
        self.assertEqual(clamp(torch.float64, "cpu", "mps"), torch.float32)
        self.assertEqual(clamp(torch.float16, "mps"), torch.float16)
        with patch.object(mm, "is_directml_enabled", return_value=True, create=True):
            self.assertEqual(clamp(torch.float64, "cpu"), torch.float64)
            self.assertEqual(clamp(torch.float64, "cpu", "privateuseone"), torch.float32)

    def test_detail_boost_cpu_schedules(self):
        detail = self.module("beta.samplers_extensions").ClownOptions_DetailBoost_Beta()
        weights = torch.tensor([.75, .5])
        options, = detail.main(weights=weights, start_step=1, end_step=3, eta=.25)
        for key, expected in (("weights", [0., .75, .5]), ("etas", [0., .25, .25])):
            actual = options["noise_scaling_" + key]
            self.assertEqual(actual.device.type, "cpu")
            torch.testing.assert_close(actual[:3], torch.tensor(expected, dtype=torch.float64))

    def test_rk_cpu_work_buffers_respect_the_model_device(self):
        rk = self.module("beta.rk_method_beta").RK_Method_Beta
        sampling = SimpleNamespace(sigma_min=torch.tensor(0.), sigma_max=torch.tensor(1.))
        model = SimpleNamespace(model=SimpleNamespace(model_sampling=sampling))
        for device, expected in (("mps", torch.float32), ("cpu", torch.float64)):
            actual = rk(model, "euler", False, 0., model_device=device, work_device="cpu",
                        extra_options="work_dtype=float64")
            self.assertEqual((actual.sigma_min.dtype, actual.work_dtype), (expected, expected))

    def test_directml_scheduler_uses_supported_dtype(self):
        import comfy.model_management as mm
        with patch.object(mm, "get_torch_device", return_value=torch.device("meta")), \
                patch.object(mm, "is_directml_enabled", return_value=True, create=True):
            values, = self.registry["ClownScheduler"]().main(
                model=object(), scheduler="constant", total_steps=4, scheduler_end_step=4, pad_end_value=0.)
        self.assertEqual(values.dtype, torch.float32)

    def test_layer_patch_respects_destination_precision(self):
        import comfy.model_management as mm
        loader = self.module("loaders")
        layer = torch.nn.Linear(2, 2, device="meta")
        model = SimpleNamespace(model=SimpleNamespace(
            diffusion_model=SimpleNamespace(x_embedder=SimpleNamespace(proj=layer))))
        embedder = {"x_embedder.proj.weight": torch.eye(2), "x_embedder.proj.bias": torch.zeros(2)}
        with patch.object(loader, "get_torch_device", return_value=torch.device("meta")), \
                patch.object(mm, "is_directml_enabled", return_value=True, create=True), \
                patch.object(loader.folder_paths, "get_full_path_or_raise", return_value="fixture"), \
                patch.object(loader.comfy.utils, "load_torch_file", side_effect=[embedder, {}, {}]):
            loader.LayerPatcher().main(model, "embedder", "gates", "last")
        proj = model.model.diffusion_model.x_embedder.proj
        self.assertEqual((proj.weight.dtype, proj.bias.dtype), (torch.float32, torch.float32))

    def test_scheduler_uses_selected_device(self):
        scheduler = self.registry["ClownScheduler"]()
        result, = scheduler.main(model=object(), scheduler="constant", total_steps=5,
                                 scheduler_start_step=1, scheduler_end_step=4, pad_end_value=0.)
        torch.testing.assert_close(result, torch.tensor([1., 0., .5, 1., 0.], dtype=torch.float64))

    def test_regional_mask_is_contiguous_at_attention_boundary(self):
        attention = self.module("sd.attention")
        q = torch.arange(12, dtype=torch.float32).view(1, 3, 4) / 12
        mask = torch.zeros(3, 6)[:, :3]
        self.assertFalse(mask.is_contiguous())
        expected = attention.attention_pytorch(q, q, q, 2, mask.contiguous())
        fn = torch.nn.functional.scaled_dot_product_attention
        with patch.object(torch.nn.functional, "scaled_dot_product_attention", wraps=fn) as sdpa:
            actual = attention.attention_pytorch(q, q, q, 2, mask)
            self.assertTrue(sdpa.call_args.kwargs["attn_mask"].is_contiguous())
        torch.testing.assert_close(actual, expected)

    def test_mask_copy_rejects_over_budget_before_attention_and_recovers(self):
        attention = self.module("sd.attention")
        memory = self.module("_offline_memory")
        # This view needs one element until a contiguous copy is requested.
        q = torch.zeros(1, 4096, 4)
        mask = torch.zeros(1, dtype=torch.float32).expand(4096, 4096)
        with patch.object(memory, "check_allocation", side_effect=memory.MemoryBudgetExceeded) as check, \
                patch.object(torch.nn.functional, "scaled_dot_product_attention") as sdpa:
            with self.assertRaises(memory.MemoryBudgetExceeded):
                attention.attention_pytorch(q, q, q, 1, mask)
            self.assertEqual(check.call_args.args[:2], (64 * 1024**2, q.device))
            sdpa.assert_not_called()
        small = q[:, :2]
        torch.testing.assert_close(attention.attention_pytorch(small, small, small, 1, mask[:2, :2]), small)

    def test_latent_edits_do_not_modify_source_or_sibling_branches(self):
        ops = self.module("nodes_latents")
        source = {"samples": torch.ones(1, 4, 2, 2), "state_info": {"start_step": 2}}
        first, = ops.latent_to_raw_x().main(source)
        second, = ops.latent_replace_state_info().main(source, True, False, False, False, start_step=9)
        self.assertEqual(source["state_info"], {"start_step": 2})
        self.assertEqual(first["state_info"]["start_step"], 2)
        self.assertEqual(first["state_info"]["raw_x"].dtype, torch.float64)
        self.assertEqual(second["state_info"], {"start_step": 9})
        moved, = ops.latent_to_cuda().main(first, "gpu")
        self.assertEqual(moved["state_info"]["raw_x"].device.type, "cpu")

    def test_precision_change_preserves_original_samples(self):
        mod = self.module("nodes_precision")
        self.addCleanup(torch.set_default_dtype, torch.get_default_dtype())
        self.addCleanup(mod.precision_tool.set_cast_type, mod.precision_tool.cast_type)
        samples = torch.ones(1, 4, 2, 2, dtype=torch.float32)
        source = {"samples": samples}
        outputs = mod.set_precision_advanced().main(global_precision="64", latent_image=source)
        self.assertIs(source["samples"], samples)
        self.assertEqual(outputs[1]["samples"].dtype, torch.float64)

    def test_image_frequency_split_round_trip(self):
        split = self.module("images").Frequency_Separation_Linear_Light()
        image = torch.linspace(.25, .75, 12).reshape(1, 2, 2, 3)
        low = torch.full_like(image, .5)
        high, _, _ = split.main(original=image, low_pass=low)
        _, result, _ = split.main(high_pass=high, low_pass=low)
        torch.testing.assert_close(result, image.double())

    def test_sigma_math_stays_restricted(self):
        node = self.module("sigmas").sigmas_math1()
        values = torch.tensor([0., .5, 1.])
        actual, = node.main(a=values, f1="a * a + 1")
        torch.testing.assert_close(actual, values.square() + 1)
        with self.assertRaises(ValueError):
            node.main(a=values, f1="a.__class__")

    def test_empty_video_latent_and_denoised_chain_state(self):
        samplers = self.module("beta.samplers")
        latent_format = SimpleNamespace(
            latent_channels=4, latent_dimensions=3, spacial_downscale_ratio=16,
            temporal_downscale_ratio=4, fix_empty_latent=lambda x: x,
        )
        objects = {"latent_format": latent_format, "model_sampling": SimpleNamespace(sigma_min=0., sigma_max=1.)}
        model = SimpleNamespace(
            model=SimpleNamespace(model_config=SimpleNamespace(unet_config={})),
            model_options={}, load_device=torch.device("cpu"), is_dynamic=lambda: False,
            get_model_object=objects.__getitem__,
        )
        latent = {"samples": torch.zeros(1, 4, 4, 8, 12),
                  "downscale_ratio_spacial": 8, "downscale_ratio_temporal": 2}
        cond = [[torch.zeros(1, 2, 4), {}]]
        schedule = torch.tensor([1., .5, 0.])

        # Exercise the real sampler wrapper and Core latent conversion without model weights.
        def sample(guider, noise, x, sampler, sigmas, **kwargs):
            self.assertEqual(x.shape, (1, 4, 2, 4, 6))
            self.assertEqual(noise.shape, x.shape)
            sampler.extra_options["state_info_out"].update(raw_x=x, sigmas=sigmas, end_step=1)
            return x + 1

        with patch.object(samplers.SharkGuider, "sample", sample), \
                patch.object(samplers.latent_preview, "prepare_callback", return_value=None):
            output, denoised, _ = samplers.SharkSampler().main(
                model=model, positive=cond, negative=cond, latent_image=latent, noise_seed=42,
                sampler=SimpleNamespace(extra_options={"BONGMATH": False}), sigmas=schedule,
            )
        self.assertEqual(latent["samples"].shape, (1, 4, 4, 8, 12))
        self.assertIn("raw_x", output["state_info"])
        self.assertNotIn("raw_x", denoised["state_info"])
        self.assertIs(denoised["guider"], output["guider"])
        self.assertIs(denoised["sampler"], output["sampler"])
        self.assertEqual(denoised["state_info"]["end_step"], 1)
        _, resumed = samplers.chainsampler_steps_and_sigmas(denoised, None, "standard")
        torch.testing.assert_close(resumed, schedule.double())
