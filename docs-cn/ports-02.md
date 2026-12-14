# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ConditioningBatch4](#node-11) | `ConditioningBatch4` | 1 / 3 | `CONDITIONING` |
| [ConditioningBatch8](#node-12) | `ConditioningBatch8` | 1 / 7 | `CONDITIONING` |
| [ConditioningDownsample (T5)](#node-13) | `ConditioningDownsample (T5)` | 2 / 0 | `CONDITIONING` |
| [ConditioningOrthoCollin](#node-14) | `ConditioningOrthoCollin` | 4 / 0 | `CONDITIONING` |
| [ConditioningTruncate](#node-15) | `ConditioningTruncate` | 1 / 0 | `CONDITIONING` |
| [ConditioningZeroAndTruncate](#node-16) | `ConditioningZeroAndTruncate` | 1 / 1 | `CONDITIONING` |
| [StableCascade\_StageB\_Conditioning64](#node-17) | `StableCascade_StageB_Conditioning64` | 2 / 0 | `CONDITIONING` |
| [StyleModelApplyStyle](#node-18) | `StyleModelApplyStyle` | 4 / 0 | `CONDITIONING` |
| [Film Grain](#node-19) | `Film Grain` | 6 / 0 | `IMAGE` |
| [Frame Select](#node-20) | `Frame Select` | 2 / 0 | `IMAGE` |

<a name="node-11"></a>

### ConditioningBatch4

工作流标识 `ConditioningBatch4`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ConditioningBatch4"]
    A["conditioning_0 · CONDITIONING"] -->|必填| N
    B["conditioning_1 · CONDITIONING<br/>conditioning_2 · CONDITIONING<br/>conditioning_3 · CONDITIONING"] -->|可选| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_0` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_2` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_3` | `CONDITIONING` | 条件数据 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-12"></a>

### ConditioningBatch8

工作流标识 `ConditioningBatch8`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ConditioningBatch8"]
    A["conditioning_0 · CONDITIONING"] -->|必填| N
    B["conditioning_1 · CONDITIONING<br/>conditioning_2 · CONDITIONING<br/>conditioning_3 · CONDITIONING<br/>conditioning_4 · CONDITIONING<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_0` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_2` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_3` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_4` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_5` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_6` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_7` | `CONDITIONING` | 条件数据 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-13"></a>

### ConditioningDownsample (T5)

工作流标识 `ConditioningDownsample (T5)`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ConditioningDownsample (T5)"]
    A["conditioning · CONDITIONING<br/>token_limit · INT"] -->|必填| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `token_limit` | `INT` | 1 ～ 16384 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-14"></a>

### ConditioningOrthoCollin

工作流标识 `ConditioningOrthoCollin`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ConditioningOrthoCollin"]
    A["conditioning_0 · CONDITIONING<br/>conditioning_1 · CONDITIONING<br/>t5_strength · FLOAT<br/>clip_strength · FLOAT"] -->|必填| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_0` | `CONDITIONING` | 条件数据 |
| 必填 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 必填 | `t5_strength` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `clip_strength` | `FLOAT` | -10000 ～ 10000 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-15"></a>

### ConditioningTruncate

工作流标识 `ConditioningTruncate`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ConditioningTruncate"]
    A["conditioning · CONDITIONING"] -->|必填| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-16"></a>

### ConditioningZeroAndTruncate

工作流标识 `ConditioningZeroAndTruncate`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ConditioningZeroAndTruncate"]
    A["conditioning · CONDITIONING"] -->|必填| N
    B["model · MODEL"] -->|可选| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-17"></a>

### StableCascade\_StageB\_Conditioning64

工作流标识 `StableCascade_StageB_Conditioning64`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["StableCascade_StageB_Conditioning64"]
    A["conditioning · CONDITIONING<br/>stage_c · LATENT"] -->|必填| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `stage_c` | `LATENT` | 潜空间样本 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-18"></a>

### StyleModelApplyStyle

工作流标识 `StyleModelApplyStyle`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["StyleModelApplyStyle"]
    A["conditioning · CONDITIONING<br/>style_model · STYLE_MODEL<br/>clip_vision_output · CLIP_VISION_OUTPUT<br/>strength · FLOAT"] -->|必填| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `style_model` | `STYLE_MODEL` | — |
| 必填 | `clip_vision_output` | `CLIP_VISION_OUTPUT` | — |
| 必填 | `strength` | `FLOAT` | -10.0 ～ 10.0 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-19"></a>

### Film Grain

工作流标识 `Film Grain`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Film Grain"]
    A["image · IMAGE<br/>density · FLOAT<br/>intensity · FLOAT<br/>highlights · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `density` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `intensity` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `highlights` | `FLOAT` | 0.01 ～ 255.0 |
| 必填 | `supersample_factor` | `INT` | 1 ～ 8 |
| 必填 | `repeats` | `INT` | 1 ～ 1000 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-20"></a>

### Frame Select

工作流标识 `Frame Select`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Frame Select"]
    A["frames · IMAGE<br/>select · INT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `select` | `INT` | 0 ～ 10000 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
