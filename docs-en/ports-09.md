# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Legacy2\_ClownsharKSampler](#node-81) | `ClownsharKSampler` | 16 / 7 | `LATENT` |
| [Legacy\_ClownSampler](#node-82) | `Legacy_ClownSampler` | 17 / 5 | `SAMPLER` |
| [Legacy\_ClownsharKSampler](#node-83) | `Legacy_ClownsharKSampler` | 18 / 6 | `LATENT` |
| [Legacy\_ClownsharKSamplerGuides](#node-84) | `Legacy_ClownsharKSamplerGuides` | 6 / 4 | `GUIDES` |
| [Legacy\_SharkSampler](#node-85) | `Legacy_SharkSampler` | 20 / 3 | `LATENT` |
| [Legacy2\_UltraSharkSampler](#node-86) | `UltraSharkSampler` | 15 / 2 | `LATENT` |
| [UltraSharkSampler Tiled](#node-87) | `UltraSharkSampler Tiled` | 22 / 4 | `LATENT` |
| [ClownModelLoader](#node-88) | `ClownModelLoader` | 8 / 0 | `MODEL` · `CLIP` · `VAE` |
| [FluxLoader](#node-89) | `FluxLoader` | 7 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [SD35Loader](#node-90) | `SD35Loader` | 6 / 0 | `MODEL` · `CLIP` · `VAE` |

<a name="node-81"></a>

### Legacy2\_ClownsharKSampler

Workflow ID `ClownsharKSampler` · Menu `RES4LYF/legacy/samplers`

![Legacy2_ClownsharKSampler · wiring diagram](../docs-cn/art/node-081.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `noise_type_init` | `COMBO` | Dropdown |
| Required | `noise_type_sde` | `COMBO` | Dropdown |
| Required | `noise_mode_sde` | `COMBO` | Dropdown |
| Required | `eta` | `FLOAT` | -100.0 to 100.0 |
| Required | `noise_seed` | `INT` | Integer |
| Required | `sampler_mode` | `COMBO` | Dropdown |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `implicit_sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `implicit_steps` | `INT` | 0 to 10000 |
| Required | `denoise` | `FLOAT` | -10000 to 10000 |
| Required | `denoise_alt` | `FLOAT` | -10000 to 10000 |
| Required | `cfg` | `FLOAT` | -100.0 to 100.0 |
| Required | `extra_options` | `STRING` | Text |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `guides` | `GUIDES` | — |
| Optional | `options` | `OPTIONS` | — |
| Optional | `automation` | `AUTOMATION` | — |
| Output 1 | `output` | `LATENT` | Latent samples |
| Output 2 | `denoised` | `LATENT` | Latent samples |
| Output 3 | `sde_noise` | `LATENT` | Latent samples |

<a name="node-82"></a>

### Legacy\_ClownSampler

Workflow ID `Legacy_ClownSampler` · Menu `RES4LYF/legacy/samplers`

![Legacy_ClownSampler · wiring diagram](../docs-cn/art/node-082.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `eta` | `FLOAT` | -100.0 to 100.0 |
| Required | `eta_var` | `FLOAT` | -100.0 to 100.0 |
| Required | `s_noise` | `FLOAT` | -100.0 to 100.0 |
| Required | `d_noise` | `FLOAT` | -100.0 to 100.0 |
| Required | `noise_mode` | `COMBO` | Dropdown |
| Required | `noise_sampler_type` | `COMBO` | Dropdown |
| Required | `alpha` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `k` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `noise_seed` | `INT` | Integer |
| Required | `rk_type` | `COMBO` | Dropdown |
| Required | `exp_mode` | `BOOLEAN` | Boolean |
| Required | `multistep` | `BOOLEAN` | Boolean |
| Required | `implicit_steps` | `INT` | 0 to 100 |
| Required | `cfgpp` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `latent_guide_weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `guide_mode` | `COMBO` | Dropdown |
| Required | `rescale_floor` | `BOOLEAN` | Boolean |
| Optional | `latent_guide` | `LATENT` | Latent samples |
| Optional | `latent_guide_inv` | `LATENT` | Latent samples |
| Optional | `latent_guide_mask` | `MASK` | Mask |
| Optional | `latent_guide_weights` | `SIGMAS` | Sigma schedule |
| Optional | `sigmas_override` | `SIGMAS` | Sigma schedule |
| Output 1 | `SAMPLER` | `SAMPLER` | Sampler |

<a name="node-83"></a>

### Legacy\_ClownsharKSampler

Workflow ID `Legacy_ClownsharKSampler` · Menu `RES4LYF/legacy/samplers`

![Legacy_ClownsharKSampler · wiring diagram](../docs-cn/art/node-083.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `noise_type_init` | `COMBO` | Dropdown |
| Required | `noise_type_sde` | `COMBO` | Dropdown |
| Required | `noise_mode_sde` | `COMBO` | Dropdown |
| Required | `eta` | `FLOAT` | -100.0 to 100.0 |
| Required | `noise_seed` | `INT` | Integer |
| Required | `sampler_mode` | `COMBO` | Dropdown |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `implicit_sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `implicit_steps` | `INT` | 0 to 10000 |
| Required | `denoise` | `FLOAT` | -10000 to 10000 |
| Required | `denoise_alt` | `FLOAT` | -10000 to 10000 |
| Required | `cfg` | `FLOAT` | -100.0 to 100.0 |
| Required | `shift` | `FLOAT` | -1.0 to 100.0 |
| Required | `base_shift` | `FLOAT` | -1.0 to 100.0 |
| Required | `truncate_conditioning` | `COMBO` | Dropdown |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Optional | `guides` | `GUIDES` | — |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `output` | `LATENT` | Latent samples |
| Output 2 | `denoised` | `LATENT` | Latent samples |

<a name="node-84"></a>

### Legacy\_ClownsharKSamplerGuides

Workflow ID `Legacy_ClownsharKSamplerGuides` · Menu `RES4LYF/legacy/samplers`

![Legacy_ClownsharKSamplerGuides · wiring diagram](../docs-cn/art/node-084.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `guide_mode` | `COMBO` | Dropdown |
| Required | `latent_guide_weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `denoise` | `FLOAT` | -100.0 to 100.0 |
| Required | `rescale_floor` | `BOOLEAN` | Boolean |
| Optional | `latent_guide` | `LATENT` | Latent samples |
| Optional | `latent_guide_inv` | `LATENT` | Latent samples |
| Optional | `latent_guide_mask` | `MASK` | Mask |
| Optional | `latent_guide_weights` | `SIGMAS` | Sigma schedule |
| Output 1 | `GUIDES` | `GUIDES` | — |

<a name="node-85"></a>

### Legacy\_SharkSampler

Workflow ID `Legacy_SharkSampler` · Menu `RES4LYF/legacy/samplers`

![Legacy_SharkSampler · wiring diagram](../docs-cn/art/node-085.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `add_noise` | `BOOLEAN` | Boolean |
| Required | `noise_normalize` | `BOOLEAN` | Boolean |
| Required | `noise_stdev` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `noise_mean` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `noise_is_latent` | `BOOLEAN` | Boolean |
| Required | `noise_type` | `COMBO` | Dropdown |
| Required | `alpha` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `k` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `noise_seed` | `INT` | Integer |
| Required | `sampler_mode` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `denoise` | `FLOAT` | 0.0 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `truncate_conditioning` | `COMBO` | Dropdown |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `sampler` | `SAMPLER` | Sampler |
| Required | `latent_image` | `LATENT` | Latent samples |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `latent_noise` | `LATENT` | Latent samples |
| Optional | `latent_noise_match` | `LATENT` | Latent samples |
| Output 1 | `output` | `LATENT` | Latent samples |
| Output 2 | `denoised` | `LATENT` | Latent samples |
| Output 3 | `output_fp64` | `LATENT` | Latent samples |
| Output 4 | `denoised_fp64` | `LATENT` | Latent samples |

<a name="node-86"></a>

### Legacy2\_UltraSharkSampler

Workflow ID `UltraSharkSampler` · Menu `RES4LYF/legacy/samplers/UltraCascade`

![Legacy2_UltraSharkSampler · wiring diagram](../docs-cn/art/node-086.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `add_noise` | `BOOLEAN` | Boolean |
| Required | `normalize_noise` | `BOOLEAN` | Boolean |
| Required | `noise_type` | `COMBO` | Dropdown |
| Required | `alpha` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `k` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `noise_seed` | `INT` | Integer |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `sampler` | `SAMPLER` | Sampler |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `guide_type` | `COMBO` | Dropdown |
| Required | `guide_weight` | `FLOAT` | -100.0 to 100.0 |
| Optional | `guide` | `LATENT` | Latent samples |
| Optional | `guide_weights` | `SIGMAS` | Sigma schedule |
| Output 1 | `output` | `LATENT` | Latent samples |
| Output 2 | `denoised_output` | `LATENT` | Latent samples |
| Output 3 | `latent_batch` | `LATENT` | Latent samples |

<a name="node-87"></a>

### UltraSharkSampler Tiled

Workflow ID `UltraSharkSampler Tiled` · Menu `RES4LYF/legacy/samplers/ultracascade`

![UltraSharkSampler Tiled · wiring diagram](../docs-cn/art/node-087.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `add_noise` | `BOOLEAN` | Boolean |
| Required | `noise_is_latent` | `BOOLEAN` | Boolean |
| Required | `noise_type` | `COMBO` | Dropdown |
| Required | `alpha` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `k` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `noise_seed` | `INT` | Integer |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `guide_type` | `COMBO` | Dropdown |
| Required | `guide_weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `tile_width` | `INT` | 2 to 16384 |
| Required | `tile_height` | `INT` | 2 to 16384 |
| Required | `tiling_strategy` | `COMBO` | Dropdown |
| Required | `max_tile_batch_size` | `INT` | 1 to 256 |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `sampler` | `SAMPLER` | Sampler |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `clip_name` | `COMBO` | Dropdown |
| Required | `strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `noise_augment` | `FLOAT` | 0.0 to 1.0 |
| Optional | `latent_noise` | `LATENT` | Latent samples |
| Optional | `guide` | `LATENT` | Latent samples |
| Optional | `guide_weights` | `SIGMAS` | Sigma schedule |
| Optional | `image_cv` | `IMAGE` | Image batch |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-88"></a>

### ClownModelLoader

Workflow ID `ClownModelLoader` · Menu `RES4LYF/loaders`

![ClownModelLoader · wiring diagram](../docs-cn/art/node-088.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `weight_dtype` | `COMBO` | Dropdown |
| Required | `clip_name1_opt` | `COMBO` | Dropdown |
| Required | `clip_name2_opt` | `COMBO` | Dropdown |
| Required | `clip_name3_opt` | `COMBO` | Dropdown |
| Required | `clip_name4_opt` | `COMBO` | Dropdown |
| Required | `clip_type` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `vae` | `VAE` | VAE |

<a name="node-89"></a>

### FluxLoader

Workflow ID `FluxLoader` · Menu `RES4LYF/loaders`

![FluxLoader · wiring diagram](../docs-cn/art/node-089.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `weight_dtype` | `COMBO` | Dropdown |
| Required | `clip_name1` | `COMBO` | Dropdown |
| Required | `clip_name2_opt` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Required | `clip_vision_name` | `COMBO` | Dropdown |
| Required | `style_model_name` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `vae` | `VAE` | VAE |
| Output 4 | `clip_vision` | `CLIP_VISION` | — |
| Output 5 | `style_model` | `STYLE_MODEL` | — |

<a name="node-90"></a>

### SD35Loader

Workflow ID `SD35Loader` · Menu `RES4LYF/loaders`

![SD35Loader · wiring diagram](../docs-cn/art/node-090.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `weight_dtype` | `COMBO` | Dropdown |
| Required | `clip_name1` | `COMBO` | Dropdown |
| Required | `clip_name2_opt` | `COMBO` | Dropdown |
| Required | `clip_name3_opt` | `COMBO` | Dropdown |
| Required | `vae_name` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `clip` | `CLIP` | Text encoder |
| Output 3 | `vae` | `VAE` | VAE |

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)
