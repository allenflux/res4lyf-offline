# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `ClownOptions_Combine`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions Combine"]
    A["options_group · COMFY_AUTOGROW_V3"] -->|必填| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `options_group` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-172"></a>

### ClownOptions Cycles

工作流标识 `ClownOptions_Cycles_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions Cycles"]
    A["cycles · FLOAT<br/>eta_decay_scale · FLOAT<br/>unsample_eta · FLOAT<br/>unsampler_override · COMBO<br/>另有 3 项"] -->|必填| N
    B["options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cycles` | `FLOAT` | 0.0 ～ 10000 |
| 必填 | `eta_decay_scale` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `unsample_eta` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `unsampler_override` | `COMBO` | 下拉选项 |
| 必填 | `unsample_steps_to_run` | `INT` | -1 ～ 10000 |
| 必填 | `unsample_cfg` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `unsample_bongmath` | `BOOLEAN` | 布尔值 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-173"></a>

### ClownOptions Detail Boost

工作流标识 `ClownOptions_DetailBoost_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions Detail Boost"]
    A["weight · FLOAT<br/>method · COMBO<br/>mode · COMBO<br/>eta · FLOAT<br/>另有 2 项"] -->|必填| N
    B["weights · SIGMAS<br/>etas · SIGMAS<br/>options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `method` | `COMBO` | 下拉选项 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `eta` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | -1 ～ 10000 |
| 可选 | `weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `etas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-174"></a>

### ClownOptions Extra Options

工作流标识 `ClownOptions_ExtraOptions_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions Extra Options"]
    A["extra_options · STRING"] -->|必填| N
    B["options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `extra_options` | `STRING` | 文本 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-175"></a>

### ClownOptions Frameweights

工作流标识 `ClownOptions_Frameweights`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions Frameweights"]
    A["config_name · COMBO<br/>dynamics · COMBO<br/>schedule · COMBO<br/>scale · FLOAT<br/>另有 1 项"] -->|必填| N
    B["frame_weights · SIGMAS<br/>custom_string · STRING<br/>options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `config_name` | `COMBO` | 下拉选项 |
| 必填 | `dynamics` | `COMBO` | 下拉选项 |
| 必填 | `schedule` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `reverse` | `BOOLEAN` | 布尔值 |
| 可选 | `frame_weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `custom_string` | `STRING` | 文本 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-176"></a>

### ClownOptions Implicit Steps

工作流标识 `ClownOptions_ImplicitSteps_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions Implicit Steps"]
    A["implicit_type · COMBO<br/>implicit_type_substeps · COMBO<br/>implicit_steps · INT<br/>implicit_substeps · INT"] -->|必填| N
    B["options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `implicit_type` | `COMBO` | 下拉选项 |
| 必填 | `implicit_type_substeps` | `COMBO` | 下拉选项 |
| 必填 | `implicit_steps` | `INT` | 0 ～ 10000 |
| 必填 | `implicit_substeps` | `INT` | 0 ～ 10000 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-177"></a>

### ClownOptions Latent Normalize

工作流标识 `ClownOptions_LatentNormalize`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions Latent Normalize"]
    A["latent_idx_0 · STRING<br/>latent_idx_1 · STRING"] -->|必填| N
    B["options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_idx_0` | `STRING` | 文本 |
| 必填 | `latent_idx_1` | `STRING` | 文本 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-178"></a>

### ClownOptions Momentum

工作流标识 `ClownOptions_Momentum_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions Momentum"]
    A["momentum · FLOAT"] -->|必填| N
    B["options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `momentum` | `FLOAT` | -10000.0 ～ 10000.0 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-179"></a>

### ClownOptions SDE

工作流标识 `ClownOptions_SDE_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions SDE"]
    A["noise_type_sde · COMBO<br/>noise_type_sde_substep · COMBO<br/>noise_mode_sde · COMBO<br/>noise_mode_sde_substep · COMBO<br/>另有 3 项"] -->|必填| N
    B["etas · SIGMAS<br/>etas_substep · SIGMAS<br/>options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `noise_type_sde` | `COMBO` | 下拉选项 |
| 必填 | `noise_type_sde_substep` | `COMBO` | 下拉选项 |
| 必填 | `noise_mode_sde` | `COMBO` | 下拉选项 |
| 必填 | `noise_mode_sde_substep` | `COMBO` | 下拉选项 |
| 必填 | `eta` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `eta_substep` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `etas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `etas_substep` | `SIGMAS` | 噪声强度序列 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-180"></a>

### ClownOptions SDE Mask

工作流标识 `ClownOptions_SDE_Mask_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions SDE Mask"]
    A["max · FLOAT<br/>min · FLOAT<br/>invert_mask · BOOLEAN"] -->|必填| N
    B["mask · MASK<br/>options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `max` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `min` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)
