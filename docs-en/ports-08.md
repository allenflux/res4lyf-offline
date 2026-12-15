# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Legacy2\_ClownsharKSamplerAutomation\_Advanced](#node-71) | `ClownsharKSamplerAutomation_Advanced` | 0 / 7 | `AUTOMATION` |
| [Legacy2\_ClownsharKSamplerGuide](#node-72) | `ClownsharKSamplerGuide` | 5 / 3 | `GUIDES` |
| [Legacy2\_ClownsharKSamplerGuides](#node-73) | `ClownsharKSamplerGuides` | 9 / 6 | `GUIDES` |
| [Legacy2\_ClownsharKSamplerOptions](#node-74) | `ClownsharKSamplerOptions` | 18 / 1 | `OPTIONS` |
| [Legacy2\_SamplerOptions\_GarbageCollection](#node-75) | `SamplerOptions_GarbageCollection` | 2 / 0 | `SAMPLER` |
| [Legacy2\_SamplerOptions\_TimestepScaling](#node-76) | `SamplerOptions_TimestepScaling` | 3 / 0 | `SAMPLER` |
| [Legacy2\_ClownOptions\_FrameWeights](#node-77) | `ClownOptions_FrameWeights` | 1 / 1 | `OPTIONS` |
| [Legacy2\_ClownOptions\_SDE\_Noise](#node-78) | `ClownOptions_SDE_Noise` | 1 / 2 | `OPTIONS` |
| [Legacy2\_ClownSampler](#node-79) | `ClownSampler` | 9 / 4 | `SAMPLER` |
| [Legacy2\_ClownSamplerAdvanced](#node-80) | `ClownSamplerAdvanced` | 12 / 4 | `SAMPLER` |

<a name="node-71"></a>

### Legacy2\_ClownsharKSamplerAutomation\_Advanced

Workflow ID `ClownsharKSamplerAutomation_Advanced` · Menu `RES4LYF/legacy/sampler_extensions`

![Legacy2_ClownsharKSamplerAutomation_Advanced · wiring diagram](../docs-cn/art/node-071.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `automation` | `AUTOMATION` | — |
| Optional | `etas` | `SIGMAS` | Sigma schedule |
| Optional | `etas_substep` | `SIGMAS` | Sigma schedule |
| Optional | `s_noises` | `SIGMAS` | Sigma schedule |
| Optional | `unsample_resample_scales` | `SIGMAS` | Sigma schedule |
| Optional | `frame_weights` | `SIGMAS` | Sigma schedule |
| Optional | `frame_weights_bkg` | `SIGMAS` | Sigma schedule |
| Output 1 | `automation` | `AUTOMATION` | — |

<a name="node-72"></a>

### Legacy2\_ClownsharKSamplerGuide

Workflow ID `ClownsharKSamplerGuide` · Menu `RES4LYF/legacy/sampler_extensions`

![Legacy2_ClownsharKSamplerGuide · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `guide_mode` | `COMBO` | Dropdown |
| Required | `guide_weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `guide_weight_scale` | `FLOAT` | 0.0 to 1.0 |
| Required | `guide_weight_scheduler` | `COMBO` | Dropdown |
| Required | `guide_end_step` | `INT` | 1 to 10000 |
| Optional | `guide` | `LATENT` | Latent samples |
| Optional | `guide_mask` | `MASK` | Mask |
| Optional | `guide_weights` | `SIGMAS` | Sigma schedule |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-73"></a>

### Legacy2\_ClownsharKSamplerGuides

Workflow ID `ClownsharKSamplerGuides` · Menu `RES4LYF/legacy/sampler_extensions`

![Legacy2_ClownsharKSamplerGuides · wiring diagram](../docs-cn/art/node-073.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `guide_mode` | `COMBO` | Dropdown |
| Required | `guide_weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `guide_weight_bkg` | `FLOAT` | -100.0 to 100.0 |
| Required | `guide_weight_scale` | `FLOAT` | 0.0 to 1.0 |
| Required | `guide_weight_bkg_scale` | `FLOAT` | -100.0 to 100.0 |
| Required | `guide_weight_scheduler` | `COMBO` | Dropdown |
| Required | `guide_weight_scheduler_bkg` | `COMBO` | Dropdown |
| Required | `guide_end_step` | `INT` | 1 to 10000 |
| Required | `guide_bkg_end_step` | `INT` | 1 to 10000 |
| Optional | `guide` | `LATENT` | Latent samples |
| Optional | `guide_bkg` | `LATENT` | Latent samples |
| Optional | `guide_mask` | `MASK` | Mask |
| Optional | `guide_mask_bkg` | `MASK` | Mask |
| Optional | `guide_weights` | `SIGMAS` | Sigma schedule |
| Optional | `guide_weights_bkg` | `SIGMAS` | Sigma schedule |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-74"></a>

### Legacy2\_ClownsharKSamplerOptions

Workflow ID `ClownsharKSamplerOptions` · Menu `RES4LYF/legacy/sampler_extensions`

![Legacy2_ClownsharKSamplerOptions · wiring diagram](../docs-cn/art/node-074.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `noise_init_stdev` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `noise_init_mean` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `noise_type_init` | `COMBO` | Dropdown |
| Required | `noise_type_sde` | `COMBO` | Dropdown |
| Required | `noise_mode_sde` | `COMBO` | Dropdown |
| Required | `eta` | `FLOAT` | -100.0 to 100.0 |
| Required | `s_noise` | `FLOAT` | -10000 to 10000 |
| Required | `d_noise` | `FLOAT` | -10000 to 10000 |
| Required | `alpha_init` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `k_init` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `alpha_sde` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `k_sde` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `noise_seed` | `INT` | Integer |
| Required | `c1` | `FLOAT` | -1.0 to 10000.0 |
| Required | `c2` | `FLOAT` | -1.0 to 10000.0 |
| Required | `c3` | `FLOAT` | -1.0 to 10000.0 |
| Required | `t_fn_formula` | `STRING` | Text |
| Required | `sigma_fn_formula` | `STRING` | Text |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-75"></a>

### Legacy2\_SamplerOptions\_GarbageCollection

Workflow ID `SamplerOptions_GarbageCollection` · Menu `RES4LYF/legacy/sampler_extensions`

![Legacy2_SamplerOptions_GarbageCollection · wiring diagram](../docs-cn/art/node-075.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sampler` | `SAMPLER` | Sampler |
| Required | `garbage_collection` | `BOOLEAN` | Boolean |
| Output 1 | `sampler` | `SAMPLER` | Sampler |

<a name="node-76"></a>

### Legacy2\_SamplerOptions\_TimestepScaling

Workflow ID `SamplerOptions_TimestepScaling` · Menu `RES4LYF/legacy/sampler_extensions`

![Legacy2_SamplerOptions_TimestepScaling · wiring diagram](../docs-cn/art/node-076.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sampler` | `SAMPLER` | Sampler |
| Required | `t_fn_formula` | `STRING` | Text |
| Required | `sigma_fn_formula` | `STRING` | Text |
| Output 1 | `sampler` | `SAMPLER` | Sampler |

<a name="node-77"></a>

### Legacy2\_ClownOptions\_FrameWeights

Workflow ID `ClownOptions_FrameWeights` · Menu `RES4LYF/legacy/sampler_options`

![Legacy2_ClownOptions_FrameWeights · wiring diagram](../docs-cn/art/node-077.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frame_weights` | `SIGMAS` | Sigma schedule |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-78"></a>

### Legacy2\_ClownOptions\_SDE\_Noise

Workflow ID `ClownOptions_SDE_Noise` · Menu `RES4LYF/legacy/sampler_options`

![Legacy2_ClownOptions_SDE_Noise · wiring diagram](../docs-cn/art/node-078.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sde_noise_steps` | `INT` | 1 to 10000 |
| Optional | `sde_noise` | `LATENT` | Latent samples |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-79"></a>

### Legacy2\_ClownSampler

Workflow ID `ClownSampler` · Menu `RES4LYF/legacy/samplers`

![Legacy2_ClownSampler · wiring diagram](../docs-cn/art/node-079.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `noise_type_sde` | `COMBO` | Dropdown |
| Required | `noise_mode_sde` | `COMBO` | Dropdown |
| Required | `eta` | `FLOAT` | -100.0 to 100.0 |
| Required | `s_noise` | `FLOAT` | -10000 to 10000 |
| Required | `d_noise` | `FLOAT` | -10000 to 10000 |
| Required | `noise_seed_sde` | `INT` | Integer |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `implicit_sampler_name` | `COMBO` | Dropdown |
| Required | `implicit_steps` | `INT` | 0 to 10000 |
| Optional | `guides` | `GUIDES` | — |
| Optional | `options` | `OPTIONS` | — |
| Optional | `automation` | `AUTOMATION` | — |
| Optional | `extra_options` | `STRING` | Text |
| Output 1 | `sampler` | `SAMPLER` | Sampler |

<a name="node-80"></a>

### Legacy2\_ClownSamplerAdvanced

Workflow ID `ClownSamplerAdvanced` · Menu `RES4LYF/legacy/samplers`

![Legacy2_ClownSamplerAdvanced · wiring diagram](../docs-cn/art/node-080.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `noise_type_sde` | `COMBO` | Dropdown |
| Required | `noise_type_sde_substep` | `COMBO` | Dropdown |
| Required | `noise_mode_sde` | `COMBO` | Dropdown |
| Required | `noise_mode_sde_substep` | `COMBO` | Dropdown |
| Required | `eta` | `FLOAT` | -100.0 to 100.0 |
| Required | `eta_substep` | `FLOAT` | -100.0 to 100.0 |
| Required | `s_noise` | `FLOAT` | -10000 to 10000 |
| Required | `d_noise` | `FLOAT` | -10000 to 10000 |
| Required | `noise_seed_sde` | `INT` | Integer |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `implicit_sampler_name` | `COMBO` | Dropdown |
| Required | `implicit_steps` | `INT` | 0 to 10000 |
| Optional | `guides` | `GUIDES` | — |
| Optional | `options` | `OPTIONS` | — |
| Optional | `automation` | `AUTOMATION` | — |
| Optional | `extra_options` | `STRING` | Text |
| Output 1 | `sampler` | `SAMPLER` | Sampler |

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)
