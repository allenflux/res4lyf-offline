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

```mermaid
flowchart LR
    N["TemporalCrossAttnMask"]
    A["cross_attn_start · INT<br/>cross_attn_stop · INT"] -->|必填| N
    N -->|输出| Z["temporal_mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cross_attn_start` | `INT` | 整数 |
| 必填 | `cross_attn_stop` | `INT` | 整数 |
| 输出 1 | `temporal_mask` | `MASK` | 遮罩 |

<a name="node-102"></a>

### TemporalMaskGenerator

工作流标识 `TemporalMaskGenerator`　·　菜单 `RES4LYF/masks`

```mermaid
flowchart LR
    N["TemporalMaskGenerator"]
    A["switch_frame · INT<br/>frames · INT<br/>invert_mask · BOOLEAN"] -->|必填| N
    N -->|输出| Z["temporal_mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `switch_frame` | `INT` | 整数 |
| 必填 | `frames` | `INT` | 整数 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 输出 1 | `temporal_mask` | `MASK` | 遮罩 |

<a name="node-103"></a>

### TemporalSplitAttnMask

工作流标识 `TemporalSplitAttnMask`　·　菜单 `RES4LYF/masks`

```mermaid
flowchart LR
    N["TemporalSplitAttnMask"]
    A["self_attn_start · INT<br/>self_attn_stop · INT<br/>cross_attn_start · INT<br/>cross_attn_stop · INT"] -->|必填| N
    N -->|输出| Z["temporal_mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["TemporalSplitAttnMask (Midframe)"]
    A["self_attn_midframe · INT<br/>cross_attn_midframe · INT<br/>self_attn_invert · BOOLEAN<br/>cross_attn_invert · BOOLEAN<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["temporal_mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["ClownpileModelWanVideo"]
    A["model · MODEL<br/>backend · COMBO<br/>fullgraph · BOOLEAN<br/>mode · COMBO<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["UNetSave"]
    A["model · MODEL<br/>filename_prefix · STRING"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `filename_prefix` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-107"></a>

### FluxGuidanceDisable

工作流标识 `FluxGuidanceDisable`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["FluxGuidanceDisable"]
    A["model · MODEL<br/>disable · BOOLEAN<br/>zero_clip_L · BOOLEAN"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `disable` | `BOOLEAN` | 布尔值 |
| 必填 | `zero_clip_L` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-108"></a>

### FluxOrthoCFGPatcher

工作流标识 `FluxOrthoCFGPatcher`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["FluxOrthoCFGPatcher"]
    A["model · MODEL<br/>enable · BOOLEAN<br/>ortho_T5 · BOOLEAN<br/>ortho_clip_L · BOOLEAN<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["ReAuraPatcher"]
    A["model · MODEL<br/>style_dtype · COMBO<br/>enable · BOOLEAN"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-110"></a>

### ReAuraPatcherAdvanced

工作流标识 `ReAuraPatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReAuraPatcherAdvanced"]
    A["model · MODEL<br/>doublelayer_blocks · STRING<br/>singlelayer_blocks · STRING<br/>style_dtype · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `doublelayer_blocks` | `STRING` | 文本 |
| 必填 | `singlelayer_blocks` | `STRING` | 文本 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)
