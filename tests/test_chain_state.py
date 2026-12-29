"""Chain regressions for the CPU node registry in test_upstream_compat."""

from types import SimpleNamespace
from unittest.mock import Mock, patch

import torch


def _model():
    objects = {
        "latent_format": SimpleNamespace(latent_channels=4, latent_dimensions=2),
        "model_sampling": SimpleNamespace(sigma_min=0., sigma_max=1.),
    }
    return SimpleNamespace(
        model=SimpleNamespace(model_config=SimpleNamespace(unet_config={}),
                              diffusion_model=object(), process_latent_out=lambda x: x),
        model_options={}, load_device=torch.device("cpu"), is_dynamic=lambda: False,
        get_model_object=objects.__getitem__,
    )


def _cond(value, **metadata):
    return [[torch.full((1, 2, 4), float(value)), metadata]]


class ChainStateTests:
    def _sample_chain(self, latent, **overrides):
        samplers = self.module("beta.samplers")
        inputs = dict(model=None if "guider" in latent else _model(),
                      positive=_cond(0), negative=_cond(-1), latent_image=latent,
                      sampler=SimpleNamespace(extra_options={"BONGMATH": False, "sampler_mode": "standard"}),
                      sigmas=torch.tensor([1., .5, 0.]), noise_seed=42)
        inputs.update(overrides)

        # Record distinct preview, raw result and input tensors without loading a network.
        def callback(model, steps, output, **kwargs):
            return lambda step, x0, x, total: output.update(x0=x0)

        def sample(guider, noise, x, sampler, sigmas, **kwargs):
            kwargs["callback"](0, x + 2, x, 2)
            sampler.extra_options["state_info_out"].update(
                raw_x=x + 3, sigmas=sigmas, end_step=1, completed=False,
                sampler_mode=sampler.extra_options["sampler_mode"])
            return x + 3

        with patch.object(samplers.CFGGuider, "sample", sample), \
                patch.object(samplers.latent_preview, "prepare_callback", callback):
            return samplers.SharkSampler().main(**inputs)[:2]

    def test_masked_chain_resumes_raw_and_denoised_separately(self):
        source = {"samples": torch.ones(1, 4, 4, 4), "noise_mask": torch.ones(1, 4, 4)}
        raw, denoised = self._sample_chain(source)
        self.assertEqual(denoised["state_info"]["end_step"], 1)
        torch.testing.assert_close(denoised["samples"], source["samples"] + 2)
        for mode in ("resample", "unsample"):
            with self.subTest(mode=mode):
                resumed, _ = self._sample_chain(raw, sampler_mode=mode, noise_seed=43)
                opts = resumed["sampler"].extra_options
                torch.testing.assert_close(opts["image_initial"], source["samples"])
                torch.testing.assert_close(opts["noise_initial"], raw["state_info"]["noise_initial"])
                torch.testing.assert_close(opts["state_info"]["raw_x"], raw["samples"])
                restarted, _ = self._sample_chain(denoised, sampler_mode=mode, noise_seed=43)
                torch.testing.assert_close(restarted["samples"], denoised["samples"] + 3)

    def test_chained_cfg_is_local_to_each_branch(self):
        raw, denoised = self._sample_chain({"samples": torch.ones(1, 4, 4, 4)}, cfg=5.5)
        left, _ = self._sample_chain(denoised, cfg=2.)
        right, _ = self._sample_chain(raw, cfg=4.)
        for result, cfg in ((raw, 5.5), (denoised, 5.5), (left, 2.), (right, 4.)):
            self.assertEqual(result["guider"].cfg, cfg)
            self.assertEqual(result["guider"].cfgs["xt"], cfg)

    def test_chained_regions_use_inherited_model(self):
        _, denoised = self._sample_chain({"samples": torch.ones(1, 4, 4, 4)})
        pos, neg = Mock(), Mock()
        self._sample_chain(denoised, model=None,
                           positive=_cond(0, AttnMask=pos, RegParam=None, RegContext=None),
                           negative=_cond(1, AttnMask=neg, RegParam=None, RegContext=None))
        pos.generate.assert_called_once()
        neg.generate.assert_called_once()

    def test_chained_core_guiders_accept_new_conditions(self):
        from comfy_extras.nodes_custom_sampler import Guider_Basic, Guider_DualCFG

        for kind in (Guider_Basic, Guider_DualCFG):
            with self.subTest(guider=kind.__name__):
                guider = kind(_model())
                if kind is Guider_Basic:
                    guider.set_conds(_cond(1))
                else:
                    guider.set_conds(_cond(1), _cond(2), _cond(3))
                    guider.set_cfg(3., 1., nested=True)
                options, = self.registry["SharkOptions_GuiderInput"]().main(guider)
                _, denoised = self._sample_chain({"samples": torch.ones(1, 4, 4, 4)}, options=options)
                result, _ = self._sample_chain(denoised, positive=_cond(4), negative=_cond(5))
                updated = result["guider"]
                torch.testing.assert_close(updated.original_conds["positive"][0]["cross_attn"], _cond(4)[0][0])
                torch.testing.assert_close(denoised["guider"].original_conds["positive"][0]["cross_attn"], _cond(1)[0][0])
                if kind is Guider_Basic:
                    self.assertNotIn("negative", updated.original_conds)
                else:
                    torch.testing.assert_close(updated.original_conds["middle"][0]["cross_attn"], _cond(2)[0][0])
                    torch.testing.assert_close(updated.original_conds["negative"][0]["cross_attn"], _cond(5)[0][0])
                    self.assertEqual((updated.cfg1, updated.cfg2, updated.nested), (3., 1., True))
