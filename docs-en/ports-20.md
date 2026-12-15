# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-19.md) · [Next](ports-21.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [SharkOptions Guider Input](#node-191) | `SharkOptions_GuiderInput` | 1 / 1 | `OPTIONS` |
| [SharkOptions Start Step](#node-192) | `SharkOptions_StartStep_Beta` | 1 / 1 | `OPTIONS` |
| [SharkOptions UltraCascade Latent](#node-193) | `SharkOptions_UltraCascade_Latent_Beta` | 2 / 1 | `OPTIONS` |
| [BongSampler](#node-194) | `BongSampler` | 7 / 3 | `LATENT` |
| [ClownSampler](#node-195) | `ClownSampler_Beta` | 4 / 2 | `SAMPLER` |
| [ClownSamplerAdvanced](#node-196) | `ClownSamplerAdvanced_Beta` | 25 / 4 | `SAMPLER` |
| [ClownsharkChainsampler](#node-197) | `ClownsharkChainsampler_Beta` | 6 / 7 | `LATENT` · `OPTIONS` |
| [ClownsharKSampler](#node-198) | `ClownsharKSampler_Beta` | 10 / 7 | `LATENT` · `OPTIONS` |
| [SharkChainsampler](#node-199) | `SharkChainsampler_Beta` | 3 / 7 | `LATENT` · `OPTIONS` |
| [SharkSampler](#node-200) | `SharkSampler_Beta` | 7 / 7 | `LATENT` · `OPTIONS` |

<a name="node-191"></a>

### SharkOptions Guider Input

Workflow ID `SharkOptions_GuiderInput` · Menu `RES4LYF/sampler_options`

![SharkOptions Guider Input · wiring diagram](../docs-cn/art/node-191.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `guider` | `GUIDER` | — |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-192"></a>

### SharkOptions Start Step

Workflow ID `SharkOptions_StartStep_Beta` · Menu `RES4LYF/sampler_options`

![SharkOptions Start Step · wiring diagram](../docs-cn/art/node-192.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `start_at_step` | `INT` | -1 to 10000 |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-193"></a>

### SharkOptions UltraCascade Latent

Workflow ID `SharkOptions_UltraCascade_Latent_Beta` · Menu `RES4LYF/sampler_options`

![SharkOptions UltraCascade Latent · wiring diagram](../docs-cn/art/node-193.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 1 to 16384 |
| Required | `height` | `INT` | 1 to 16384 |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-194"></a>

### BongSampler

Workflow ID `BongSampler` · Menu `RES4LYF/samplers`

![BongSampler · wiring diagram](../docs-cn/art/node-194.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | -100.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `denoise` | `FLOAT` | -10000 to 10000 |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Output 1 | `output` | `LATENT` | Latent samples |

<a name="node-195"></a>

### ClownSampler

Workflow ID `ClownSampler_Beta` · Menu `RES4LYF/samplers`

![ClownSampler · wiring diagram](../docs-cn/art/node-195.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `eta` | `FLOAT` | -100.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Required | `bongmath` | `BOOLEAN` | Boolean |
| Optional | `guides` | `GUIDES` | — |
| Optional | `options_group` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `sampler` | `SAMPLER` | Sampler |

<a name="node-196"></a>

### ClownSamplerAdvanced

Workflow ID `ClownSamplerAdvanced_Beta` · Menu `RES4LYF/samplers`

![ClownSamplerAdvanced · wiring diagram](../docs-cn/art/node-196.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `noise_type_sde` | `COMBO` | Dropdown |
| Required | `noise_type_sde_substep` | `COMBO` | Dropdown |
| Required | `noise_mode_sde` | `COMBO` | Dropdown |
| Required | `noise_mode_sde_substep` | `COMBO` | Dropdown |
| Required | `overshoot_mode` | `COMBO` | Dropdown |
| Required | `overshoot_mode_substep` | `COMBO` | Dropdown |
| Required | `eta` | `FLOAT` | -100.0 to 100.0 |
| Required | `eta_substep` | `FLOAT` | -100.0 to 100.0 |
| Required | `overshoot` | `FLOAT` | -100.0 to 100.0 |
| Required | `overshoot_substep` | `FLOAT` | -100.0 to 100.0 |
| Required | `noise_scaling_weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `noise_boost_step` | `FLOAT` | -100.0 to 100.0 |
| Required | `noise_boost_substep` | `FLOAT` | -100.0 to 100.0 |
| Required | `noise_anchor` | `FLOAT` | -100.0 to 100.0 |
| Required | `s_noise` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `s_noise_substep` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `d_noise` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `momentum` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `noise_seed_sde` | `INT` | Integer |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `implicit_type` | `COMBO` | Dropdown |
| Required | `implicit_type_substeps` | `COMBO` | Dropdown |
| Required | `implicit_steps` | `INT` | 0 to 10000 |
| Required | `implicit_substeps` | `INT` | 0 to 10000 |
| Required | `bongmath` | `BOOLEAN` | Boolean |
| Optional | `guides` | `GUIDES` | — |
| Optional | `automation` | `AUTOMATION` | — |
| Optional | `extra_options` | `STRING` | Text |
| Optional | `options_group` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `sampler` | `SAMPLER` | Sampler |

<a name="node-197"></a>

### ClownsharkChainsampler

Workflow ID `ClownsharkChainsampler_Beta` · Menu `RES4LYF/samplers`

![ClownsharkChainsampler · wiring diagram](../docs-cn/art/node-197.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `eta` | `FLOAT` | -100.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `steps_to_run` | `INT` | -1 to 10000 |
| Required | `cfg` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `sampler_mode` | `COMBO` | Dropdown |
| Required | `bongmath` | `BOOLEAN` | Boolean |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `guides` | `GUIDES` | — |
| Optional | `options_group` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `output` | `LATENT` | Latent samples |
| Output 2 | `denoised` | `LATENT` | Latent samples |
| Output 3 | `options` | `OPTIONS` | — |

<a name="node-198"></a>

### ClownsharKSampler

Workflow ID `ClownsharKSampler_Beta` · Menu `RES4LYF/samplers`

![ClownsharKSampler · wiring diagram](../docs-cn/art/node-198.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `eta` | `FLOAT` | -100.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `steps_to_run` | `INT` | -1 to 10000 |
| Required | `denoise` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `cfg` | `FLOAT` | -100.0 to 100.0 |
| Required | `seed` | `INT` | Integer |
| Required | `sampler_mode` | `COMBO` | Dropdown |
| Required | `bongmath` | `BOOLEAN` | Boolean |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `guides` | `GUIDES` | — |
| Optional | `options_group` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `output` | `LATENT` | Latent samples |
| Output 2 | `denoised` | `LATENT` | Latent samples |
| Output 3 | `options` | `OPTIONS` | — |

<a name="node-199"></a>

### SharkChainsampler

Workflow ID `SharkChainsampler_Beta` · Menu `RES4LYF/samplers`

![SharkChainsampler · wiring diagram](../docs-cn/art/node-199.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps_to_run` | `INT` | -1 to 10000 |
| Required | `cfg` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `sampler_mode` | `COMBO` | Dropdown |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `sampler` | `SAMPLER` | Sampler |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `options_group` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `output` | `LATENT` | Latent samples |
| Output 2 | `denoised` | `LATENT` | Latent samples |
| Output 3 | `options` | `OPTIONS` | — |

<a name="node-200"></a>

### SharkSampler

Workflow ID `SharkSampler_Beta` · Menu `RES4LYF/samplers`

![SharkSampler · wiring diagram](../docs-cn/art/node-200.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `steps_to_run` | `INT` | -1 to 10000 |
| Required | `denoise` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `cfg` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `seed` | `INT` | Integer |
| Required | `sampler_mode` | `COMBO` | Dropdown |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `sampler` | `SAMPLER` | Sampler |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `options_group` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `output` | `LATENT` | Latent samples |
| Output 2 | `denoised` | `LATENT` | Latent samples |
| Output 3 | `options` | `OPTIONS` | — |

[Node index](nodes.md) · [Previous](ports-19.md) · [Next](ports-21.md)
