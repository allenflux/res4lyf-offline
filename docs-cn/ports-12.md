# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ReChromaPatcher](#node-111) | `ReChromaPatcher` | 3 / 0 | `MODEL` |
| [ReChromaPatcherAdvanced](#node-112) | `ReChromaPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReFluxPatcher](#node-113) | `ReFluxPatcher` | 3 / 0 | `MODEL` |
| [ReFluxPatcherAdvanced](#node-114) | `ReFluxPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReHiDreamPatcher](#node-115) | `ReHiDreamPatcher` | 3 / 0 | `MODEL` |
| [ReHiDreamPatcherAdvanced](#node-116) | `ReHiDreamPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReLTXVPatcher](#node-117) | `ReLTXVPatcher` | 3 / 0 | `MODEL` |
| [ReLTXVPatcherAdvanced](#node-118) | `ReLTXVPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReReduxPatcher](#node-119) | `ReReduxPatcher` | 3 / 0 | `STYLE_MODEL` |
| [ReSD35Patcher](#node-120) | `ReSD35Patcher` | 3 / 0 | `MODEL` |

<a name="node-111"></a>

### ReChromaPatcher

工作流标识 `ReChromaPatcher`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReChromaPatcher"]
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

<a name="node-112"></a>

### ReChromaPatcherAdvanced

工作流标识 `ReChromaPatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReChromaPatcherAdvanced"]
    A["model · MODEL<br/>doublestream_blocks · STRING<br/>singlestream_blocks · STRING<br/>style_dtype · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `doublestream_blocks` | `STRING` | 文本 |
| 必填 | `singlestream_blocks` | `STRING` | 文本 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-113"></a>

### ReFluxPatcher

工作流标识 `ReFluxPatcher`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReFluxPatcher"]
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

<a name="node-114"></a>

### ReFluxPatcherAdvanced

工作流标识 `ReFluxPatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReFluxPatcherAdvanced"]
    A["model · MODEL<br/>doublestream_blocks · STRING<br/>singlestream_blocks · STRING<br/>style_dtype · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `doublestream_blocks` | `STRING` | 文本 |
| 必填 | `singlestream_blocks` | `STRING` | 文本 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-115"></a>

### ReHiDreamPatcher

工作流标识 `ReHiDreamPatcher`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReHiDreamPatcher"]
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

<a name="node-116"></a>

### ReHiDreamPatcherAdvanced

工作流标识 `ReHiDreamPatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReHiDreamPatcherAdvanced"]
    A["model · MODEL<br/>double_stream_blocks · STRING<br/>single_stream_blocks · STRING<br/>style_dtype · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `double_stream_blocks` | `STRING` | 文本 |
| 必填 | `single_stream_blocks` | `STRING` | 文本 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-117"></a>

### ReLTXVPatcher

工作流标识 `ReLTXVPatcher`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReLTXVPatcher"]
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

<a name="node-118"></a>

### ReLTXVPatcherAdvanced

工作流标识 `ReLTXVPatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReLTXVPatcherAdvanced"]
    A["model · MODEL<br/>doublestream_blocks · STRING<br/>singlestream_blocks · STRING<br/>style_dtype · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `doublestream_blocks` | `STRING` | 文本 |
| 必填 | `singlestream_blocks` | `STRING` | 文本 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-119"></a>

### ReReduxPatcher

工作流标识 `ReReduxPatcher`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReReduxPatcher"]
    A["style_model · STYLE_MODEL<br/>style_dtype · COMBO<br/>enable · BOOLEAN"] -->|必填| N
    N -->|输出| Z["style_model · STYLE_MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `style_model` | `STYLE_MODEL` | — |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `style_model` | `STYLE_MODEL` | — |

<a name="node-120"></a>

### ReSD35Patcher

工作流标识 `ReSD35Patcher`　·　菜单 `RES4LYF/model_patches`

```mermaid
flowchart LR
    N["ReSD35Patcher"]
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

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)
