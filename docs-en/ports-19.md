# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ClownOptions Sigma Scaling](#node-181) | `ClownOptions_SigmaScaling_Beta` | 7 / 3 | `OPTIONS` |
| [ClownOptions Step Size](#node-182) | `ClownOptions_StepSize_Beta` | 4 / 1 | `OPTIONS` |
| [ClownOptions Swap Sampler](#node-183) | `ClownOptions_SwapSampler_Beta` | 4 / 1 | `OPTIONS` |
| [ClownOptions Tile](#node-184) | `ClownOptions_Tile_Beta` | 2 / 1 | `OPTIONS` |
| [ClownOptions Tile Advanced](#node-185) | `ClownOptions_Tile_Advanced_Beta` | 1 / 1 | `OPTIONS` |
| [ClownOptions\_FlowGuide](#node-186) | `ClownOptions_FlowGuide` | 1 / 1 | `OPTIONS` |
| [ClownSamplerSelector](#node-187) | `ClownSamplerSelector_Beta` | 1 / 0 | `COMBO` |
| [SharkOptions](#node-188) | `SharkOptions_Beta` | 4 / 1 | `OPTIONS` |
| [SharkOptions Guide Cond](#node-189) | `SharkOptions_GuideCond_Beta` | 0 / 4 | `OPTIONS` |
| [SharkOptions Guide Conds](#node-190) | `SharkOptions_GuideConds_Beta` | 0 / 7 | `OPTIONS` |

<a name="node-181"></a>

### ClownOptions Sigma Scaling

Workflow ID `ClownOptions_SigmaScaling_Beta` · Menu `RES4LYF/sampler_options`

![ClownOptions Sigma Scaling · wiring diagram](../docs-cn/art/node-181.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `s_noise` | `FLOAT` | -10000 to 10000 |
| Required | `s_noise_substep` | `FLOAT` | -10000 to 10000 |
| Required | `noise_anchor_sde` | `FLOAT` | -100.0 to 100.0 |
| Required | `lying` | `FLOAT` | -10000 to 10000 |
| Required | `lying_inv` | `FLOAT` | -10000 to 10000 |
| Required | `lying_start_step` | `INT` | 0 to 10000 |
| Required | `lying_inv_start_step` | `INT` | 0 to 10000 |
| Optional | `s_noises` | `SIGMAS` | Sigma schedule |
| Optional | `s_noises_substep` | `SIGMAS` | Sigma schedule |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-182"></a>

### ClownOptions Step Size

Workflow ID `ClownOptions_StepSize_Beta` · Menu `RES4LYF/sampler_options`

![ClownOptions Step Size · wiring diagram](../docs-cn/art/node-182.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `overshoot_mode` | `COMBO` | Dropdown |
| Required | `overshoot_mode_substep` | `COMBO` | Dropdown |
| Required | `overshoot` | `FLOAT` | -100.0 to 100.0 |
| Required | `overshoot_substep` | `FLOAT` | -100.0 to 100.0 |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-183"></a>

### ClownOptions Swap Sampler

Workflow ID `ClownOptions_SwapSampler_Beta` · Menu `RES4LYF/sampler_options`

![ClownOptions Swap Sampler · wiring diagram](../docs-cn/art/node-183.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `swap_below_err` | `FLOAT` | -100.0 to 100.0 |
| Required | `swap_at_step` | `INT` | 1 to 10000 |
| Required | `log_err_to_console` | `BOOLEAN` | Boolean |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-184"></a>

### ClownOptions Tile

Workflow ID `ClownOptions_Tile_Beta` · Menu `RES4LYF/sampler_options`

![ClownOptions Tile · wiring diagram](../docs-cn/art/node-184.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tile_width` | `INT` | -1 to 10000 |
| Required | `tile_height` | `INT` | -1 to 10000 |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-185"></a>

### ClownOptions Tile Advanced

Workflow ID `ClownOptions_Tile_Advanced_Beta` · Menu `RES4LYF/sampler_options`

![ClownOptions Tile Advanced · wiring diagram](../docs-cn/art/node-185.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tile_sizes` | `STRING` | Text |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-186"></a>

### ClownOptions\_FlowGuide

Workflow ID `ClownOptions_FlowGuide` · Menu `RES4LYF/sampler_options`

![ClownOptions_FlowGuide · wiring diagram](../docs-cn/art/node-186.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sync_eps` | `FLOAT` | -10000.0 to 10000.0 |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-187"></a>

### ClownSamplerSelector

Workflow ID `ClownSamplerSelector_Beta` · Menu `RES4LYF/sampler_options`

![ClownSamplerSelector · wiring diagram](../docs-cn/art/node-187.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sampler_name` | `COMBO` | Dropdown |
| Output 1 | `sampler_name` | `COMBO` | Dropdown |

<a name="node-188"></a>

### SharkOptions

Workflow ID `SharkOptions_Beta` · Menu `RES4LYF/sampler_options`

![SharkOptions · wiring diagram](../docs-cn/art/node-188.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `noise_type_init` | `COMBO` | Dropdown |
| Required | `s_noise_init` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `denoise_alt` | `FLOAT` | -10000 to 10000 |
| Required | `channelwise_cfg` | `BOOLEAN` | Boolean |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-189"></a>

### SharkOptions Guide Cond

Workflow ID `SharkOptions_GuideCond_Beta` · Menu `RES4LYF/sampler_options`

![SharkOptions Guide Cond · wiring diagram](../docs-cn/art/node-189.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `cfg` | `FLOAT` | -10000 to 10000 |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

<a name="node-190"></a>

### SharkOptions Guide Conds

Workflow ID `SharkOptions_GuideConds_Beta` · Menu `RES4LYF/sampler_options`

![SharkOptions Guide Conds · wiring diagram](../docs-cn/art/node-190.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `positive_masked` | `CONDITIONING` | Conditioning |
| Optional | `positive_unmasked` | `CONDITIONING` | Conditioning |
| Optional | `negative_masked` | `CONDITIONING` | Conditioning |
| Optional | `negative_unmasked` | `CONDITIONING` | Conditioning |
| Optional | `cfg_masked` | `FLOAT` | -10000 to 10000 |
| Optional | `cfg_unmasked` | `FLOAT` | -10000 to 10000 |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)
