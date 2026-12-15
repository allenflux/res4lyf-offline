# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ClownOptions Combine](#node-171) | `ClownOptions_Combine` | 1 / 0 | `OPTIONS` |
| [ClownOptions Cycles](#node-172) | `ClownOptions_Cycles_Beta` | 7 / 1 | `OPTIONS` |
| [ClownOptions Detail Boost](#node-173) | `ClownOptions_DetailBoost_Beta` | 6 / 3 | `OPTIONS` |
| [ClownOptions Extra Options](#node-174) | `ClownOptions_ExtraOptions_Beta` | 1 / 1 | `OPTIONS` |
| [ClownOptions Frameweights](#node-175) | `ClownOptions_Frameweights` | 5 / 3 | `OPTIONS` |
| [ClownOptions Implicit Steps](#node-176) | `ClownOptions_ImplicitSteps_Beta` | 4 / 1 | `OPTIONS` |
| [ClownOptions Latent Normalize](#node-177) | `ClownOptions_LatentNormalize` | 2 / 1 | `OPTIONS` |
| [ClownOptions Momentum](#node-178) | `ClownOptions_Momentum_Beta` | 1 / 1 | `OPTIONS` |
| [ClownOptions SDE](#node-179) | `ClownOptions_SDE_Beta` | 7 / 3 | `OPTIONS` |
| [ClownOptions SDE Mask](#node-180) | `ClownOptions_SDE_Mask_Beta` | 3 / 2 | `OPTIONS` |

<a name="node-171"></a>

### ClownOptions Combine

Workflow ID `ClownOptions_Combine` · Menu `RES4LYF/sampler_options`

![ClownOptions Combine · wiring diagram](../docs-cn/art/node-171.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `options_group` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-172"></a>

### ClownOptions Cycles

Workflow ID `ClownOptions_Cycles_Beta` · Menu `RES4LYF/sampler_options`

![ClownOptions Cycles · wiring diagram](../docs-cn/art/node-172.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cycles` | `FLOAT` | 0.0 to 10000 |
| Required | `eta_decay_scale` | `FLOAT` | -10000 to 10000 |
| Required | `unsample_eta` | `FLOAT` | -10000 to 10000 |
| Required | `unsampler_override` | `COMBO` | Dropdown |
| Required | `unsample_steps_to_run` | `INT` | -1 to 10000 |
| Required | `unsample_cfg` | `FLOAT` | -10000 to 10000 |
| Required | `unsample_bongmath` | `BOOLEAN` | Boolean |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-173"></a>

### ClownOptions Detail Boost

Workflow ID `ClownOptions_DetailBoost_Beta` · Menu `RES4LYF/sampler_options`

![ClownOptions Detail Boost · wiring diagram](../docs-cn/art/node-173.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `method` | `COMBO` | Dropdown |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `eta` | `FLOAT` | -100.0 to 100.0 |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | -1 to 10000 |
| Optional | `weights` | `SIGMAS` | Sigma schedule |
| Optional | `etas` | `SIGMAS` | Sigma schedule |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-174"></a>

### ClownOptions Extra Options

Workflow ID `ClownOptions_ExtraOptions_Beta` · Menu `RES4LYF/sampler_options`

![ClownOptions Extra Options · wiring diagram](../docs-cn/art/node-174.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `extra_options` | `STRING` | Text |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-175"></a>

### ClownOptions Frameweights

Workflow ID `ClownOptions_Frameweights` · Menu `RES4LYF/sampler_options`

![ClownOptions Frameweights · wiring diagram](../docs-cn/art/node-175.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `config_name` | `COMBO` | Dropdown |
| Required | `dynamics` | `COMBO` | Dropdown |
| Required | `schedule` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 0.0 to 1.0 |
| Required | `reverse` | `BOOLEAN` | Boolean |
| Optional | `frame_weights` | `SIGMAS` | Sigma schedule |
| Optional | `custom_string` | `STRING` | Text |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-176"></a>

### ClownOptions Implicit Steps

Workflow ID `ClownOptions_ImplicitSteps_Beta` · Menu `RES4LYF/sampler_options`

![ClownOptions Implicit Steps · wiring diagram](../docs-cn/art/node-176.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `implicit_type` | `COMBO` | Dropdown |
| Required | `implicit_type_substeps` | `COMBO` | Dropdown |
| Required | `implicit_steps` | `INT` | 0 to 10000 |
| Required | `implicit_substeps` | `INT` | 0 to 10000 |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-177"></a>

### ClownOptions Latent Normalize

Workflow ID `ClownOptions_LatentNormalize` · Menu `RES4LYF/sampler_options`

![ClownOptions Latent Normalize · wiring diagram](../docs-cn/art/node-177.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_idx_0` | `STRING` | Text |
| Required | `latent_idx_1` | `STRING` | Text |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-178"></a>

### ClownOptions Momentum

Workflow ID `ClownOptions_Momentum_Beta` · Menu `RES4LYF/sampler_options`

![ClownOptions Momentum · wiring diagram](../docs-cn/art/node-178.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `momentum` | `FLOAT` | -10000.0 to 10000.0 |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-179"></a>

### ClownOptions SDE

Workflow ID `ClownOptions_SDE_Beta` · Menu `RES4LYF/sampler_options`

![ClownOptions SDE · wiring diagram](../docs-cn/art/node-179.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `noise_type_sde` | `COMBO` | Dropdown |
| Required | `noise_type_sde_substep` | `COMBO` | Dropdown |
| Required | `noise_mode_sde` | `COMBO` | Dropdown |
| Required | `noise_mode_sde_substep` | `COMBO` | Dropdown |
| Required | `eta` | `FLOAT` | -100.0 to 100.0 |
| Required | `eta_substep` | `FLOAT` | -100.0 to 100.0 |
| Required | `seed` | `INT` | Integer |
| Optional | `etas` | `SIGMAS` | Sigma schedule |
| Optional | `etas_substep` | `SIGMAS` | Sigma schedule |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-180"></a>

### ClownOptions SDE Mask

Workflow ID `ClownOptions_SDE_Mask_Beta` · Menu `RES4LYF/sampler_options`

![ClownOptions SDE Mask · wiring diagram](../docs-cn/art/node-180.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `max` | `FLOAT` | -100.0 to 100.0 |
| Required | `min` | `FLOAT` | -100.0 to 100.0 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `mask` | `MASK` | Mask |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)
