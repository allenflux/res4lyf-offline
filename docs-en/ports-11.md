# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [TemporalCrossAttnMask](#node-101) | `TemporalCrossAttnMask` | 2 / 0 | `MASK` |
| [TemporalMaskGenerator](#node-102) | `TemporalMaskGenerator` | 3 / 0 | `MASK` |
| [TemporalSplitAttnMask](#node-103) | `TemporalSplitAttnMask` | 4 / 0 | `MASK` |
| [TemporalSplitAttnMask (Midframe)](#node-104) | `TemporalSplitAttnMask (Midframe)` | 5 / 0 | `MASK` |
| [ClownpileModelWanVideo](#node-105) | `ClownpileModelWanVideo` | 9 / 0 | `MODEL` |
| [UNetSave](#node-106) | `UNetSave` | 2 / 0 | Output node |
| [FluxGuidanceDisable](#node-107) | `FluxGuidanceDisable` | 3 / 0 | `MODEL` |
| [FluxOrthoCFGPatcher](#node-108) | `FluxOrthoCFGPatcher` | 5 / 0 | `MODEL` |
| [ReAuraPatcher](#node-109) | `ReAuraPatcher` | 3 / 0 | `MODEL` |
| [ReAuraPatcherAdvanced](#node-110) | `ReAuraPatcherAdvanced` | 5 / 0 | `MODEL` |

<a name="node-101"></a>

### TemporalCrossAttnMask

Workflow ID `TemporalCrossAttnMask` · Menu `RES4LYF/masks`

![TemporalCrossAttnMask · wiring diagram](../docs-cn/art/node-101.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cross_attn_start` | `INT` | Integer |
| Required | `cross_attn_stop` | `INT` | Integer |
| Output 1 | `temporal_mask` | `MASK` | Mask |

<a name="node-102"></a>

### TemporalMaskGenerator

Workflow ID `TemporalMaskGenerator` · Menu `RES4LYF/masks`

![TemporalMaskGenerator · wiring diagram](../docs-cn/art/node-102.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `switch_frame` | `INT` | Integer |
| Required | `frames` | `INT` | Integer |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Output 1 | `temporal_mask` | `MASK` | Mask |

<a name="node-103"></a>

### TemporalSplitAttnMask

Workflow ID `TemporalSplitAttnMask` · Menu `RES4LYF/masks`

![TemporalSplitAttnMask · wiring diagram](../docs-cn/art/node-103.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `self_attn_start` | `INT` | Integer |
| Required | `self_attn_stop` | `INT` | Integer |
| Required | `cross_attn_start` | `INT` | Integer |
| Required | `cross_attn_stop` | `INT` | Integer |
| Output 1 | `temporal_mask` | `MASK` | Mask |

<a name="node-104"></a>

### TemporalSplitAttnMask (Midframe)

Workflow ID `TemporalSplitAttnMask (Midframe)` · Menu `RES4LYF/masks`

![TemporalSplitAttnMask (Midframe) · wiring diagram](../docs-cn/art/node-104.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `self_attn_midframe` | `INT` | Integer |
| Required | `cross_attn_midframe` | `INT` | Integer |
| Required | `self_attn_invert` | `BOOLEAN` | Boolean |
| Required | `cross_attn_invert` | `BOOLEAN` | Boolean |
| Required | `frames` | `INT` | Integer |
| Output 1 | `temporal_mask` | `MASK` | Mask |

<a name="node-105"></a>

### ClownpileModelWanVideo

Workflow ID `ClownpileModelWanVideo` · Menu `RES4LYF/model`

![ClownpileModelWanVideo · wiring diagram](../docs-cn/art/node-105.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `fullgraph` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `dynamic` | `BOOLEAN` | Boolean |
| Required | `dynamo_cache_size_limit` | `INT` | 0 to 1024 |
| Required | `skip_self_attn_blocks` | `STRING` | Text |
| Required | `compile_transformer_blocks` | `BOOLEAN` | Boolean |
| Required | `force_recompile` | `BOOLEAN` | Boolean |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-106"></a>

### UNetSave

Workflow ID `UNetSave` · Menu `RES4LYF/model_merging`

![UNetSave · wiring diagram](../docs-cn/art/node-106.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `filename_prefix` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-107"></a>

### FluxGuidanceDisable

Workflow ID `FluxGuidanceDisable` · Menu `RES4LYF/model_patches`

![FluxGuidanceDisable · wiring diagram](../docs-cn/art/node-107.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `disable` | `BOOLEAN` | Boolean |
| Required | `zero_clip_L` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-108"></a>

### FluxOrthoCFGPatcher

Workflow ID `FluxOrthoCFGPatcher` · Menu `RES4LYF/model_patches`

![FluxOrthoCFGPatcher · wiring diagram](../docs-cn/art/node-108.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `enable` | `BOOLEAN` | Boolean |
| Required | `ortho_T5` | `BOOLEAN` | Boolean |
| Required | `ortho_clip_L` | `BOOLEAN` | Boolean |
| Required | `zero_clip_L` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-109"></a>

### ReAuraPatcher

Workflow ID `ReAuraPatcher` · Menu `RES4LYF/model_patches`

![ReAuraPatcher · wiring diagram](../docs-cn/art/node-109.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-110"></a>

### ReAuraPatcherAdvanced

Workflow ID `ReAuraPatcherAdvanced` · Menu `RES4LYF/model_patches`

![ReAuraPatcherAdvanced · wiring diagram](../docs-cn/art/node-110.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `doublelayer_blocks` | `STRING` | Text |
| Required | `singlelayer_blocks` | `STRING` | Text |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)
