# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [TemporalCrossAttnMask](#node-101) | `TemporalCrossAttnMask` | 2 / 0 | `MASK` |
| [TemporalMaskGenerator](#node-102) | `TemporalMaskGenerator` | 3 / 0 | `MASK` |
| [TemporalSplitAttnMask](#node-103) | `TemporalSplitAttnMask` | 4 / 0 | `MASK` |
| [TemporalSplitAttnMask (Midframe)](#node-104) | `TemporalSplitAttnMask (Midframe)` | 5 / 0 | `MASK` |
| [ClownpileModelWanVideo](#node-105) | `ClownpileModelWanVideo` | 9 / 0 | `MODEL` |
| [UNetSave](#node-106) | `UNetSave` | 2 / 0 | 执行终点 |
| [FluxGuidanceDisable](#node-107) | `FluxGuidanceDisable` | 3 / 0 | `MODEL` |
| [FluxOrthoCFGPatcher](#node-108) | `FluxOrthoCFGPatcher` | 5 / 0 | `MODEL` |
| [ReAuraPatcher](#node-109) | `ReAuraPatcher` | 3 / 0 | `MODEL` |
| [ReAuraPatcherAdvanced](#node-110) | `ReAuraPatcherAdvanced` | 5 / 0 | `MODEL` |

<a name="node-101"></a>

### TemporalCrossAttnMask

工作流标识 `TemporalCrossAttnMask`　·　菜单 `RES4LYF/masks`

![TemporalCrossAttnMask · 接线图](art/node-101.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cross_attn_start` | `INT` | 整数 |
| 必填 | `cross_attn_stop` | `INT` | 整数 |
| 输出 1 | `temporal_mask` | `MASK` | 遮罩 |

<a name="node-102"></a>

### TemporalMaskGenerator

工作流标识 `TemporalMaskGenerator`　·　菜单 `RES4LYF/masks`

![TemporalMaskGenerator · 接线图](art/node-102.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `switch_frame` | `INT` | 整数 |
| 必填 | `frames` | `INT` | 整数 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 输出 1 | `temporal_mask` | `MASK` | 遮罩 |

<a name="node-103"></a>

### TemporalSplitAttnMask

工作流标识 `TemporalSplitAttnMask`　·　菜单 `RES4LYF/masks`

![TemporalSplitAttnMask · 接线图](art/node-103.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `self_attn_start` | `INT` | 整数 |
| 必填 | `self_attn_stop` | `INT` | 整数 |
| 必填 | `cross_attn_start` | `INT` | 整数 |
| 必填 | `cross_attn_stop` | `INT` | 整数 |
| 输出 1 | `temporal_mask` | `MASK` | 遮罩 |

<a name="node-104"></a>

### TemporalSplitAttnMask (Midframe)

工作流标识 `TemporalSplitAttnMask (Midframe)`　·　菜单 `RES4LYF/masks`

![TemporalSplitAttnMask (Midframe) · 接线图](art/node-104.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `self_attn_midframe` | `INT` | 整数 |
| 必填 | `cross_attn_midframe` | `INT` | 整数 |
| 必填 | `self_attn_invert` | `BOOLEAN` | 布尔值 |
| 必填 | `cross_attn_invert` | `BOOLEAN` | 布尔值 |
| 必填 | `frames` | `INT` | 整数 |
| 输出 1 | `temporal_mask` | `MASK` | 遮罩 |

<a name="node-105"></a>

### ClownpileModelWanVideo

工作流标识 `ClownpileModelWanVideo`　·　菜单 `RES4LYF/model`

![ClownpileModelWanVideo · 接线图](art/node-105.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `fullgraph` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `dynamic` | `BOOLEAN` | 布尔值 |
| 必填 | `dynamo_cache_size_limit` | `INT` | 0 ～ 1024 |
| 必填 | `skip_self_attn_blocks` | `STRING` | 文本 |
| 必填 | `compile_transformer_blocks` | `BOOLEAN` | 布尔值 |
| 必填 | `force_recompile` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-106"></a>

### UNetSave

工作流标识 `UNetSave`　·　菜单 `RES4LYF/model_merging`

![UNetSave · 接线图](art/node-106.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `filename_prefix` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-107"></a>

### FluxGuidanceDisable

工作流标识 `FluxGuidanceDisable`　·　菜单 `RES4LYF/model_patches`

![FluxGuidanceDisable · 接线图](art/node-107.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `disable` | `BOOLEAN` | 布尔值 |
| 必填 | `zero_clip_L` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-108"></a>

### FluxOrthoCFGPatcher

工作流标识 `FluxOrthoCFGPatcher`　·　菜单 `RES4LYF/model_patches`

![FluxOrthoCFGPatcher · 接线图](art/node-108.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 必填 | `ortho_T5` | `BOOLEAN` | 布尔值 |
| 必填 | `ortho_clip_L` | `BOOLEAN` | 布尔值 |
| 必填 | `zero_clip_L` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-109"></a>

### ReAuraPatcher

工作流标识 `ReAuraPatcher`　·　菜单 `RES4LYF/model_patches`

![ReAuraPatcher · 接线图](art/node-109.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-110"></a>

### ReAuraPatcherAdvanced

工作流标识 `ReAuraPatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

![ReAuraPatcherAdvanced · 接线图](art/node-110.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `doublelayer_blocks` | `STRING` | 文本 |
| 必填 | `singlelayer_blocks` | `STRING` | 文本 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)
