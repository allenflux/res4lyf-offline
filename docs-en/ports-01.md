# RES4LYF · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [CLIPTextEncodeFluxUnguided](#node-1) | `CLIPTextEncodeFluxUnguided` | 3 / 0 | `CONDITIONING` · `INT` |
| [ClownRegionalConditioning](#node-2) | `ClownRegionalConditioning` | 2 / 3 | `COND_REGIONS` |
| [ClownRegionalConditioning2](#node-3) | `ClownRegionalConditioning2` | 9 / 5 | `CONDITIONING` |
| [ClownRegionalConditioning3](#node-4) | `ClownRegionalConditioning3` | 9 / 7 | `CONDITIONING` |
| [ClownRegionalConditioning\_AB](#node-5) | `ClownRegionalConditioning_AB` | 9 / 6 | `CONDITIONING` |
| [ClownRegionalConditioning\_ABC](#node-6) | `ClownRegionalConditioning_ABC` | 9 / 8 | `CONDITIONING` |
| [ClownRegionalConditionings](#node-7) | `ClownRegionalConditionings` | 8 / 3 | `CONDITIONING` |
| [Conditioning Multiply (RES4LYF)](#node-8) | `RES4LYFConditioningMultiply` | 2 / 0 | `CONDITIONING` |
| [ConditioningAdd](#node-9) | `ConditioningAdd` | 3 / 0 | `CONDITIONING` |
| [ConditioningAverageScheduler](#node-10) | `ConditioningAverageScheduler` | 3 / 0 | `CONDITIONING` |

<a name="node-1"></a>

### CLIPTextEncodeFluxUnguided

Workflow ID `CLIPTextEncodeFluxUnguided` · Menu `RES4LYF/conditioning`

![CLIPTextEncodeFluxUnguided · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `clip_l` | `STRING` | Text |
| Required | `t5xxl` | `STRING` | Text |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |
| Output 2 | `clip_l_end` | `INT` | Integer |
| Output 3 | `t5xxl_end` | `INT` | Integer |

<a name="node-2"></a>

### ClownRegionalConditioning

Workflow ID `ClownRegionalConditioning` · Menu `RES4LYF/conditioning`

![ClownRegionalConditioning · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `spineless` | `BOOLEAN` | Boolean |
| Required | `edge_width` | `INT` | -10000 to 10000 |
| Optional | `cond_regions` | `COND_REGIONS` | — |
| Optional | `conditioning` | `CONDITIONING` | Conditioning |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `cond_regions` | `COND_REGIONS` | — |

<a name="node-3"></a>

### ClownRegionalConditioning2

Workflow ID `ClownRegionalConditioning2` · Menu `RES4LYF/conditioning`

![ClownRegionalConditioning2 · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `weight` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `region_bleed` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `region_bleed_start_step` | `INT` | 0 to 10000 |
| Required | `weight_scheduler` | `COMBO` | Dropdown |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | -1 to 10000 |
| Required | `mask_type` | `COMBO` | Dropdown |
| Required | `edge_width` | `INT` | -10000 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `conditioning_masked` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_unmasked` | `CONDITIONING` | Conditioning |
| Optional | `mask` | `MASK` | Mask |
| Optional | `weights` | `SIGMAS` | Sigma schedule |
| Optional | `region_bleeds` | `SIGMAS` | Sigma schedule |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-4"></a>

### ClownRegionalConditioning3

Workflow ID `ClownRegionalConditioning3` · Menu `RES4LYF/conditioning`

![ClownRegionalConditioning3 · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `weight` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `region_bleed` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `region_bleed_start_step` | `INT` | 0 to 10000 |
| Required | `weight_scheduler` | `COMBO` | Dropdown |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | -1 to 10000 |
| Required | `mask_type` | `COMBO` | Dropdown |
| Required | `edge_width` | `INT` | 0 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `conditioning_A` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_B` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_unmasked` | `CONDITIONING` | Conditioning |
| Optional | `mask_A` | `MASK` | Mask |
| Optional | `mask_B` | `MASK` | Mask |
| Optional | `weights` | `SIGMAS` | Sigma schedule |
| Optional | `region_bleeds` | `SIGMAS` | Sigma schedule |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-5"></a>

### ClownRegionalConditioning\_AB

Workflow ID `ClownRegionalConditioning_AB` · Menu `RES4LYF/conditioning`

![ClownRegionalConditioning_AB · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `weight` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `region_bleed` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `region_bleed_start_step` | `INT` | 0 to 10000 |
| Required | `weight_scheduler` | `COMBO` | Dropdown |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | -1 to 10000 |
| Required | `mask_type` | `COMBO` | Dropdown |
| Required | `edge_width` | `INT` | 0 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `conditioning_A` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_B` | `CONDITIONING` | Conditioning |
| Optional | `mask_A` | `MASK` | Mask |
| Optional | `mask_B` | `MASK` | Mask |
| Optional | `weights` | `SIGMAS` | Sigma schedule |
| Optional | `region_bleeds` | `SIGMAS` | Sigma schedule |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-6"></a>

### ClownRegionalConditioning\_ABC

Workflow ID `ClownRegionalConditioning_ABC` · Menu `RES4LYF/conditioning`

![ClownRegionalConditioning_ABC · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `weight` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `region_bleed` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `region_bleed_start_step` | `INT` | 0 to 10000 |
| Required | `weight_scheduler` | `COMBO` | Dropdown |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | -1 to 10000 |
| Required | `mask_type` | `COMBO` | Dropdown |
| Required | `edge_width` | `INT` | 0 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `conditioning_A` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_B` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_C` | `CONDITIONING` | Conditioning |
| Optional | `mask_A` | `MASK` | Mask |
| Optional | `mask_B` | `MASK` | Mask |
| Optional | `mask_C` | `MASK` | Mask |
| Optional | `weights` | `SIGMAS` | Sigma schedule |
| Optional | `region_bleeds` | `SIGMAS` | Sigma schedule |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-7"></a>

### ClownRegionalConditionings

Workflow ID `ClownRegionalConditionings` · Menu `RES4LYF/conditioning`

![ClownRegionalConditionings · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `weight` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `region_bleed` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `region_bleed_start_step` | `INT` | 0 to 10000 |
| Required | `weight_scheduler` | `COMBO` | Dropdown |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | -1 to 10000 |
| Required | `mask_type` | `COMBO` | Dropdown |
| Required | `invert_masks` | `BOOLEAN` | Boolean |
| Optional | `cond_regions` | `COND_REGIONS` | — |
| Optional | `weights` | `SIGMAS` | Sigma schedule |
| Optional | `region_bleeds` | `SIGMAS` | Sigma schedule |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-8"></a>

### Conditioning Multiply (RES4LYF)

Workflow ID `RES4LYFConditioningMultiply` · Menu `RES4LYF/conditioning`

![Conditioning Multiply (RES4LYF) · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `multiplier` | `FLOAT` | Float |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-9"></a>

### ConditioningAdd

Workflow ID `ConditioningAdd` · Menu `RES4LYF/conditioning`

![ConditioningAdd · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning_1` | `CONDITIONING` | Conditioning |
| Required | `conditioning_2` | `CONDITIONING` | Conditioning |
| Required | `multiplier` | `FLOAT` | Float |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-10"></a>

### ConditioningAverageScheduler

Workflow ID `ConditioningAverageScheduler` · Menu `RES4LYF/conditioning`

![ConditioningAverageScheduler · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning_0` | `CONDITIONING` | Conditioning |
| Required | `conditioning_1` | `CONDITIONING` | Conditioning |
| Required | `ratio` | `SIGMAS` | Sigma schedule |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

[Node index](nodes.md) · [Next](ports-02.md)
