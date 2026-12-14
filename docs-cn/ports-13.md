# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ReSD35PatcherAdvanced](#node-121) | `ReSD35PatcherAdvanced` | 4 / 0 | `MODEL` |
| [ReSDPatcher](#node-122) | `ReSDPatcher` | 3 / 0 | `MODEL` |
| [ReWanPatcher](#node-123) | `ReWanPatcher` | 2 / 0 | `MODEL` |
| [ReWanPatcherAdvanced](#node-124) | `ReWanPatcherAdvanced` | 6 / 0 | `MODEL` |
| [TorchCompileModelAura](#node-125) | `TorchCompileModelAura` | 6 / 0 | `MODEL` |
| [TorchCompileModelFluxAdv](#node-126) | `TorchCompileModelFluxAdv` | 7 / 0 | `MODEL` |
| [TorchCompileModels](#node-127) | `TorchCompileModels` | 7 / 0 | `MODEL` |
| [TorchCompileModelSD35](#node-128) | `TorchCompileModelSD35` | 6 / 0 | `MODEL` |
| [ModelSamplingAdvanced](#node-129) | `ModelSamplingAdvanced` | 3 / 0 | `MODEL` |
| [ModelSamplingAdvancedResolution](#node-130) | `ModelSamplingAdvancedResolution` | 5 / 0 | `MODEL` |

<a name="node-121"></a>

### ReSD35PatcherAdvanced

工作流标识 `ReSD35PatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReSD35PatcherAdvanced"]
    A["model · MODEL<br/>joint_blocks · STRING<br/>style_dtype · COMBO<br/>enable · BOOLEAN"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `joint_blocks` | `STRING` | 文本 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-122"></a>

### ReSDPatcher

工作流标识 `ReSDPatcher`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReSDPatcher"]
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

<a name="node-123"></a>

### ReWanPatcher

工作流标识 `ReWanPatcher`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReWanPatcher"]
    A["model · MODEL<br/>enable · BOOLEAN"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-124"></a>

### ReWanPatcherAdvanced

工作流标识 `ReWanPatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReWanPatcherAdvanced"]
    A["model · MODEL<br/>self_attn_blocks · STRING<br/>cross_attn_blocks · STRING<br/>enable · BOOLEAN<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `self_attn_blocks` | `STRING` | 文本 |
| 必填 | `cross_attn_blocks` | `STRING` | 文本 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 必填 | `sliding_window_self_attn` | `COMBO` | 下拉选项 |
| 必填 | `sliding_window_frames` | `INT` | 整数 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-125"></a>

### TorchCompileModelAura

工作流标识 `TorchCompileModelAura`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["TorchCompileModelAura"]
    A["model · MODEL<br/>backend · COMBO<br/>fullgraph · BOOLEAN<br/>mode · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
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
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-126"></a>

### TorchCompileModelFluxAdv

工作流标识 `TorchCompileModelFluxAdv`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["TorchCompileModelFluxAdv"]
    A["model · MODEL<br/>backend · COMBO<br/>fullgraph · BOOLEAN<br/>mode · COMBO<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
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
| 必填 | `double_blocks` | `STRING` | 文本 |
| 必填 | `single_blocks` | `STRING` | 文本 |
| 必填 | `dynamic` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-127"></a>

### TorchCompileModels

工作流标识 `TorchCompileModels`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["TorchCompileModels"]
    A["model · MODEL<br/>backend · COMBO<br/>fullgraph · BOOLEAN<br/>mode · COMBO<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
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
| 必填 | `triton_max_block_x` | `INT` | 整数 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-128"></a>

### TorchCompileModelSD35

工作流标识 `TorchCompileModelSD35`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["TorchCompileModelSD35"]
    A["model · MODEL<br/>backend · COMBO<br/>fullgraph · BOOLEAN<br/>mode · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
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
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-129"></a>

### ModelSamplingAdvanced

工作流标识 `ModelSamplingAdvanced`　·　菜单 `RES4LYF/model_shift`

```mermaid
flowchart LR
    N["ModelSamplingAdvanced"]
    A["model · MODEL<br/>scaling · COMBO<br/>shift · FLOAT"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `scaling` | `COMBO` | 下拉选项 |
| 必填 | `shift` | `FLOAT` | -100.0 ～ 100.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-130"></a>

### ModelSamplingAdvancedResolution

工作流标识 `ModelSamplingAdvancedResolution`　·　菜单 `RES4LYF/model_shift`

```mermaid
flowchart LR
    N["ModelSamplingAdvancedResolution"]
    A["model · MODEL<br/>scaling · COMBO<br/>max_shift · FLOAT<br/>base_shift · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `scaling` | `COMBO` | 下拉选项 |
| 必填 | `max_shift` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `base_shift` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)
