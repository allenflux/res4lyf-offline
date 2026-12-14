# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `CLIPTextEncodeFluxUnguided`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["CLIPTextEncodeFluxUnguided"]
    A["clip · CLIP<br/>clip_l · STRING<br/>t5xxl · STRING"] -->|必填| N
    N -->|输出| Z["conditioning · CONDITIONING<br/>clip_l_end · INT<br/>t5xxl_end · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `clip_l` | `STRING` | 文本 |
| 必填 | `t5xxl` | `STRING` | 文本 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |
| 输出 2 | `clip_l_end` | `INT` | 整数 |
| 输出 3 | `t5xxl_end` | `INT` | 整数 |

<a name="node-2"></a>

### ClownRegionalConditioning

工作流标识 `ClownRegionalConditioning`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ClownRegionalConditioning"]
    A["spineless · BOOLEAN<br/>edge_width · INT"] -->|必填| N
    B["cond_regions · COND_REGIONS<br/>conditioning · CONDITIONING<br/>mask · MASK"] -->|可选| N
    N -->|输出| Z["cond_regions · COND_REGIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `spineless` | `BOOLEAN` | 布尔值 |
| 必填 | `edge_width` | `INT` | -10000 ～ 10000 |
| 可选 | `cond_regions` | `COND_REGIONS` | — |
| 可选 | `conditioning` | `CONDITIONING` | 条件数据 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `cond_regions` | `COND_REGIONS` | — |

<a name="node-3"></a>

### ClownRegionalConditioning2

工作流标识 `ClownRegionalConditioning2`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ClownRegionalConditioning2"]
    A["weight · FLOAT<br/>region_bleed · FLOAT<br/>region_bleed_start_step · INT<br/>weight_scheduler · COMBO<br/>另有 5 项"] -->|必填| N
    B["conditioning_masked · CONDITIONING<br/>conditioning_unmasked · CONDITIONING<br/>mask · MASK<br/>weights · SIGMAS<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `weight` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `region_bleed` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `region_bleed_start_step` | `INT` | 0 ～ 10000 |
| 必填 | `weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | -1 ～ 10000 |
| 必填 | `mask_type` | `COMBO` | 下拉选项 |
| 必填 | `edge_width` | `INT` | -10000 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `conditioning_masked` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_unmasked` | `CONDITIONING` | 条件数据 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `region_bleeds` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-4"></a>

### ClownRegionalConditioning3

工作流标识 `ClownRegionalConditioning3`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ClownRegionalConditioning3"]
    A["weight · FLOAT<br/>region_bleed · FLOAT<br/>region_bleed_start_step · INT<br/>weight_scheduler · COMBO<br/>另有 5 项"] -->|必填| N
    B["conditioning_A · CONDITIONING<br/>conditioning_B · CONDITIONING<br/>conditioning_unmasked · CONDITIONING<br/>mask_A · MASK<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `weight` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `region_bleed` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `region_bleed_start_step` | `INT` | 0 ～ 10000 |
| 必填 | `weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | -1 ～ 10000 |
| 必填 | `mask_type` | `COMBO` | 下拉选项 |
| 必填 | `edge_width` | `INT` | 0 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `conditioning_A` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_B` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_unmasked` | `CONDITIONING` | 条件数据 |
| 可选 | `mask_A` | `MASK` | 遮罩 |
| 可选 | `mask_B` | `MASK` | 遮罩 |
| 可选 | `weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `region_bleeds` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-5"></a>

### ClownRegionalConditioning\_AB

工作流标识 `ClownRegionalConditioning_AB`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ClownRegionalConditioning_AB"]
    A["weight · FLOAT<br/>region_bleed · FLOAT<br/>region_bleed_start_step · INT<br/>weight_scheduler · COMBO<br/>另有 5 项"] -->|必填| N
    B["conditioning_A · CONDITIONING<br/>conditioning_B · CONDITIONING<br/>mask_A · MASK<br/>mask_B · MASK<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `weight` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `region_bleed` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `region_bleed_start_step` | `INT` | 0 ～ 10000 |
| 必填 | `weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | -1 ～ 10000 |
| 必填 | `mask_type` | `COMBO` | 下拉选项 |
| 必填 | `edge_width` | `INT` | 0 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `conditioning_A` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_B` | `CONDITIONING` | 条件数据 |
| 可选 | `mask_A` | `MASK` | 遮罩 |
| 可选 | `mask_B` | `MASK` | 遮罩 |
| 可选 | `weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `region_bleeds` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-6"></a>

### ClownRegionalConditioning\_ABC

工作流标识 `ClownRegionalConditioning_ABC`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ClownRegionalConditioning_ABC"]
    A["weight · FLOAT<br/>region_bleed · FLOAT<br/>region_bleed_start_step · INT<br/>weight_scheduler · COMBO<br/>另有 5 项"] -->|必填| N
    B["conditioning_A · CONDITIONING<br/>conditioning_B · CONDITIONING<br/>conditioning_C · CONDITIONING<br/>mask_A · MASK<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `weight` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `region_bleed` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `region_bleed_start_step` | `INT` | 0 ～ 10000 |
| 必填 | `weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | -1 ～ 10000 |
| 必填 | `mask_type` | `COMBO` | 下拉选项 |
| 必填 | `edge_width` | `INT` | 0 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `conditioning_A` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_B` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_C` | `CONDITIONING` | 条件数据 |
| 可选 | `mask_A` | `MASK` | 遮罩 |
| 可选 | `mask_B` | `MASK` | 遮罩 |
| 可选 | `mask_C` | `MASK` | 遮罩 |
| 可选 | `weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `region_bleeds` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-7"></a>

### ClownRegionalConditionings

工作流标识 `ClownRegionalConditionings`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ClownRegionalConditionings"]
    A["weight · FLOAT<br/>region_bleed · FLOAT<br/>region_bleed_start_step · INT<br/>weight_scheduler · COMBO<br/>另有 4 项"] -->|必填| N
    B["cond_regions · COND_REGIONS<br/>weights · SIGMAS<br/>region_bleeds · SIGMAS"] -->|可选| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `weight` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `region_bleed` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `region_bleed_start_step` | `INT` | 0 ～ 10000 |
| 必填 | `weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | -1 ～ 10000 |
| 必填 | `mask_type` | `COMBO` | 下拉选项 |
| 必填 | `invert_masks` | `BOOLEAN` | 布尔值 |
| 可选 | `cond_regions` | `COND_REGIONS` | — |
| 可选 | `weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `region_bleeds` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-8"></a>

### Conditioning Multiply (RES4LYF)

工作流标识 `RES4LYFConditioningMultiply`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["Conditioning Multiply (RES4LYF)"]
    A["conditioning · CONDITIONING<br/>multiplier · FLOAT"] -->|必填| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `multiplier` | `FLOAT` | 浮点数 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-9"></a>

### ConditioningAdd

工作流标识 `ConditioningAdd`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ConditioningAdd"]
    A["conditioning_1 · CONDITIONING<br/>conditioning_2 · CONDITIONING<br/>multiplier · FLOAT"] -->|必填| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 必填 | `conditioning_2` | `CONDITIONING` | 条件数据 |
| 必填 | `multiplier` | `FLOAT` | 浮点数 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-10"></a>

### ConditioningAverageScheduler

工作流标识 `ConditioningAverageScheduler`　·　菜单 `RES4LYF/conditioning`

```mermaid
flowchart LR
    N["ConditioningAverageScheduler"]
    A["conditioning_0 · CONDITIONING<br/>conditioning_1 · CONDITIONING<br/>ratio · SIGMAS"] -->|必填| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_0` | `CONDITIONING` | 条件数据 |
| 必填 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 必填 | `ratio` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
