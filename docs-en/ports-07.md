# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LatentBatch\_channels](#node-61) | `LatentBatch_channels` | 6 / 4 | `LATENT` |
| [LatentBatch\_channels\_16](#node-62) | `LatentBatch_channels_16` | 18 / 16 | `LATENT` |
| [LatentPhaseMagnitude](#node-63) | `LatentPhaseMagnitude` | 21 / 10 | `LATENT` |
| [LatentPhaseMagnitudeMultiply](#node-64) | `LatentPhaseMagnitudeMultiply` | 11 / 8 | `LATENT` |
| [LatentPhaseMagnitudeOffset](#node-65) | `LatentPhaseMagnitudeOffset` | 11 / 8 | `LATENT` |
| [LatentPhaseMagnitudePower](#node-66) | `LatentPhaseMagnitudePower` | 11 / 8 | `LATENT` |
| [LatentUpscaleWithVAE](#node-67) | `LatentUpscaleWithVAE` | 4 / 0 | `LATENT` |
| [Legacy2\_ClownInpaint](#node-68) | `ClownInpaint` | 6 / 8 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [Legacy2\_ClownInpaintSimple](#node-69) | `ClownInpaintSimple` | 3 / 5 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [Legacy2\_ClownsharKSamplerAutomation](#node-70) | `ClownsharKSamplerAutomation` | 0 / 3 | `AUTOMATION` |

<a name="node-61"></a>

### LatentBatch\_channels

Workflow ID `LatentBatch_channels` · Menu `RES4LYF/latents`

![LatentBatch_channels · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `mode` | `COMBO` | `offset` / `multiply` / `power` |
| Required | `luminosity` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `cyan_red` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `lime_purple` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `pattern_structure` | `FLOAT` | -10000.0 to 10000.0 |
| Optional | `luminositys` | `SIGMAS` | Sigma schedule |
| Optional | `cyan_reds` | `SIGMAS` | Sigma schedule |
| Optional | `lime_purples` | `SIGMAS` | Sigma schedule |
| Optional | `pattern_structures` | `SIGMAS` | Sigma schedule |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-62"></a>

### LatentBatch\_channels\_16

Workflow ID `LatentBatch_channels_16` · Menu `RES4LYF/latents`

![LatentBatch_channels_16 · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `mode` | `COMBO` | `offset` / `multiply` / `power` |
| Required | `chan_1` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_2` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_3` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_4` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_5` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_6` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_7` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_8` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_9` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_10` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_11` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_12` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_13` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_14` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_15` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `chan_16` | `FLOAT` | -10000.0 to 10000.0 |
| Optional | `chan_1s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_2s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_3s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_4s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_5s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_6s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_7s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_8s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_9s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_10s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_11s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_12s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_13s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_14s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_15s` | `SIGMAS` | Sigma schedule |
| Optional | `chan_16s` | `SIGMAS` | Sigma schedule |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-63"></a>

### LatentPhaseMagnitude

Workflow ID `LatentPhaseMagnitude` · Menu `RES4LYF/latents`

![LatentPhaseMagnitude · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_0_batch` | `LATENT` | Latent samples |
| Required | `latent_1_batch` | `LATENT` | Latent samples |
| Required | `phase_mix_power` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_mix_power` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `phase_luminosity` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `phase_cyan_red` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `phase_lime_purple` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `phase_pattern_structure` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_luminosity` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_cyan_red` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_lime_purple` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_pattern_structure` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `latent_0_normal` | `BOOLEAN` | Boolean |
| Required | `latent_1_normal` | `BOOLEAN` | Boolean |
| Required | `latent_out_normal` | `BOOLEAN` | Boolean |
| Required | `latent_0_stdize` | `BOOLEAN` | Boolean |
| Required | `latent_1_stdize` | `BOOLEAN` | Boolean |
| Required | `latent_out_stdize` | `BOOLEAN` | Boolean |
| Required | `latent_0_meancenter` | `BOOLEAN` | Boolean |
| Required | `latent_1_meancenter` | `BOOLEAN` | Boolean |
| Required | `latent_out_meancenter` | `BOOLEAN` | Boolean |
| Optional | `phase_mix_powers` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_mix_powers` | `SIGMAS` | Sigma schedule |
| Optional | `phase_luminositys` | `SIGMAS` | Sigma schedule |
| Optional | `phase_cyan_reds` | `SIGMAS` | Sigma schedule |
| Optional | `phase_lime_purples` | `SIGMAS` | Sigma schedule |
| Optional | `phase_pattern_structures` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_luminositys` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_cyan_reds` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_lime_purples` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_pattern_structures` | `SIGMAS` | Sigma schedule |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-64"></a>

### LatentPhaseMagnitudeMultiply

Workflow ID `LatentPhaseMagnitudeMultiply` · Menu `RES4LYF/latents`

![LatentPhaseMagnitudeMultiply · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_0_batch` | `LATENT` | Latent samples |
| Required | `phase_luminosity` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `phase_cyan_red` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `phase_lime_purple` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `phase_pattern_structure` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_luminosity` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_cyan_red` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_lime_purple` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_pattern_structure` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `latent_0_normal` | `BOOLEAN` | Boolean |
| Required | `latent_out_normal` | `BOOLEAN` | Boolean |
| Optional | `phase_luminositys` | `SIGMAS` | Sigma schedule |
| Optional | `phase_cyan_reds` | `SIGMAS` | Sigma schedule |
| Optional | `phase_lime_purples` | `SIGMAS` | Sigma schedule |
| Optional | `phase_pattern_structures` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_luminositys` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_cyan_reds` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_lime_purples` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_pattern_structures` | `SIGMAS` | Sigma schedule |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-65"></a>

### LatentPhaseMagnitudeOffset

Workflow ID `LatentPhaseMagnitudeOffset` · Menu `RES4LYF/latents`

![LatentPhaseMagnitudeOffset · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_0_batch` | `LATENT` | Latent samples |
| Required | `phase_luminosity` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `phase_cyan_red` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `phase_lime_purple` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `phase_pattern_structure` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_luminosity` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_cyan_red` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_lime_purple` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_pattern_structure` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `latent_0_normal` | `BOOLEAN` | Boolean |
| Required | `latent_out_normal` | `BOOLEAN` | Boolean |
| Optional | `phase_luminositys` | `SIGMAS` | Sigma schedule |
| Optional | `phase_cyan_reds` | `SIGMAS` | Sigma schedule |
| Optional | `phase_lime_purples` | `SIGMAS` | Sigma schedule |
| Optional | `phase_pattern_structures` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_luminositys` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_cyan_reds` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_lime_purples` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_pattern_structures` | `SIGMAS` | Sigma schedule |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-66"></a>

### LatentPhaseMagnitudePower

Workflow ID `LatentPhaseMagnitudePower` · Menu `RES4LYF/latents`

![LatentPhaseMagnitudePower · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_0_batch` | `LATENT` | Latent samples |
| Required | `phase_luminosity` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `phase_cyan_red` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `phase_lime_purple` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `phase_pattern_structure` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_luminosity` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_cyan_red` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_lime_purple` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `magnitude_pattern_structure` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `latent_0_normal` | `BOOLEAN` | Boolean |
| Required | `latent_out_normal` | `BOOLEAN` | Boolean |
| Optional | `phase_luminositys` | `SIGMAS` | Sigma schedule |
| Optional | `phase_cyan_reds` | `SIGMAS` | Sigma schedule |
| Optional | `phase_lime_purples` | `SIGMAS` | Sigma schedule |
| Optional | `phase_pattern_structures` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_luminositys` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_cyan_reds` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_lime_purples` | `SIGMAS` | Sigma schedule |
| Optional | `magnitude_pattern_structures` | `SIGMAS` | Sigma schedule |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-67"></a>

### LatentUpscaleWithVAE

Workflow ID `LatentUpscaleWithVAE` · Menu `RES4LYF/latents`

![LatentUpscaleWithVAE · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `width` | `INT` | 8 to 1048576 |
| Required | `height` | `INT` | 8 to 1048576 |
| Required | `vae` | `VAE` | VAE |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-68"></a>

### Legacy2\_ClownInpaint

Workflow ID `ClownInpaint` · Menu `RES4LYF/legacy/sampler_extensions`

![Legacy2_ClownInpaint · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `guide_weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `guide_weight_bkg` | `FLOAT` | -100.0 to 100.0 |
| Required | `guide_weight_scheduler` | `COMBO` | Dropdown |
| Required | `guide_weight_scheduler_bkg` | `COMBO` | Dropdown |
| Required | `guide_end_step` | `INT` | 1 to 10000 |
| Required | `guide_bkg_end_step` | `INT` | 1 to 10000 |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `positive_inpaint` | `CONDITIONING` | Conditioning |
| Optional | `positive_bkg` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Optional | `guide_weights` | `SIGMAS` | Sigma schedule |
| Optional | `guide_weights_bkg` | `SIGMAS` | Sigma schedule |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `negative` | `CONDITIONING` | Conditioning |
| Output 4 | `latent` | `LATENT` | Latent samples |
| Output 5 | `guides` | `GUIDES` | — |

<a name="node-69"></a>

### Legacy2\_ClownInpaintSimple

Workflow ID `ClownInpaintSimple` · Menu `RES4LYF/legacy/sampler_extensions`

![Legacy2_ClownInpaintSimple · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `guide_weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `guide_weight_scheduler` | `COMBO` | Dropdown |
| Required | `guide_end_step` | `INT` | 1 to 10000 |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `positive_inpaint` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `negative` | `CONDITIONING` | Conditioning |
| Output 4 | `latent` | `LATENT` | Latent samples |
| Output 5 | `guides` | `GUIDES` | — |

<a name="node-70"></a>

### Legacy2\_ClownsharKSamplerAutomation

Workflow ID `ClownsharKSamplerAutomation` · Menu `RES4LYF/legacy/sampler_extensions`

![Legacy2_ClownsharKSamplerAutomation · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `etas` | `SIGMAS` | Sigma schedule |
| Optional | `s_noises` | `SIGMAS` | Sigma schedule |
| Optional | `unsample_resample_scales` | `SIGMAS` | Sigma schedule |
| Output 1 | `automation` | `AUTOMATION` | — |

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
