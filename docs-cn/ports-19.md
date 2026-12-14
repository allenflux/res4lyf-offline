# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `ClownOptions_SigmaScaling_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions Sigma Scaling"]
    A["s_noise · FLOAT<br/>s_noise_substep · FLOAT<br/>noise_anchor_sde · FLOAT<br/>lying · FLOAT<br/>另有 3 项"] -->|必填| N
    B["s_noises · SIGMAS<br/>s_noises_substep · SIGMAS<br/>options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `s_noise` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `s_noise_substep` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `noise_anchor_sde` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `lying` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `lying_inv` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `lying_start_step` | `INT` | 0 ～ 10000 |
| 必填 | `lying_inv_start_step` | `INT` | 0 ～ 10000 |
| 可选 | `s_noises` | `SIGMAS` | 噪声强度序列 |
| 可选 | `s_noises_substep` | `SIGMAS` | 噪声强度序列 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-182"></a>

### ClownOptions Step Size

工作流标识 `ClownOptions_StepSize_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions Step Size"]
    A["overshoot_mode · COMBO<br/>overshoot_mode_substep · COMBO<br/>overshoot · FLOAT<br/>overshoot_substep · FLOAT"] -->|必填| N
    B["options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `overshoot_mode` | `COMBO` | 下拉选项 |
| 必填 | `overshoot_mode_substep` | `COMBO` | 下拉选项 |
| 必填 | `overshoot` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `overshoot_substep` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-183"></a>

### ClownOptions Swap Sampler

工作流标识 `ClownOptions_SwapSampler_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions Swap Sampler"]
    A["sampler_name · COMBO<br/>swap_below_err · FLOAT<br/>swap_at_step · INT<br/>log_err_to_console · BOOLEAN"] -->|必填| N
    B["options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `swap_below_err` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `swap_at_step` | `INT` | 1 ～ 10000 |
| 必填 | `log_err_to_console` | `BOOLEAN` | 布尔值 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-184"></a>

### ClownOptions Tile

工作流标识 `ClownOptions_Tile_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions Tile"]
    A["tile_width · INT<br/>tile_height · INT"] -->|必填| N
    B["options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tile_width` | `INT` | -1 ～ 10000 |
| 必填 | `tile_height` | `INT` | -1 ～ 10000 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-185"></a>

### ClownOptions Tile Advanced

工作流标识 `ClownOptions_Tile_Advanced_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions Tile Advanced"]
    A["tile_sizes · STRING"] -->|必填| N
    B["options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tile_sizes` | `STRING` | 文本 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-186"></a>

### ClownOptions\_FlowGuide

工作流标识 `ClownOptions_FlowGuide`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownOptions_FlowGuide"]
    A["sync_eps · FLOAT"] -->|必填| N
    B["options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sync_eps` | `FLOAT` | -10000.0 ～ 10000.0 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-187"></a>

### ClownSamplerSelector

工作流标识 `ClownSamplerSelector_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["ClownSamplerSelector"]
    A["sampler_name · COMBO"] -->|必填| N
    N -->|输出| Z["sampler_name · COMBO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 输出 1 | `sampler_name` | `COMBO` | 下拉选项 |

<a name="node-188"></a>

### SharkOptions

工作流标识 `SharkOptions_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["SharkOptions"]
    A["noise_type_init · COMBO<br/>s_noise_init · FLOAT<br/>denoise_alt · FLOAT<br/>channelwise_cfg · BOOLEAN"] -->|必填| N
    B["options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `noise_type_init` | `COMBO` | 下拉选项 |
| 必填 | `s_noise_init` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `denoise_alt` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `channelwise_cfg` | `BOOLEAN` | 布尔值 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-189"></a>

### SharkOptions Guide Cond

工作流标识 `SharkOptions_GuideCond_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["SharkOptions Guide Cond"]
    B["positive · CONDITIONING<br/>negative · CONDITIONING<br/>cfg · FLOAT<br/>options · OPTIONS"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `cfg` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-190"></a>

### SharkOptions Guide Conds

工作流标识 `SharkOptions_GuideConds_Beta`　·　菜单 `RES4LYF/sampler_options`

```mermaid
flowchart LR
    N["SharkOptions Guide Conds"]
    B["positive_masked · CONDITIONING<br/>positive_unmasked · CONDITIONING<br/>negative_masked · CONDITIONING<br/>negative_unmasked · CONDITIONING<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["options · OPTIONS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `positive_masked` | `CONDITIONING` | 条件数据 |
| 可选 | `positive_unmasked` | `CONDITIONING` | 条件数据 |
| 可选 | `negative_masked` | `CONDITIONING` | 条件数据 |
| 可选 | `negative_unmasked` | `CONDITIONING` | 条件数据 |
| 可选 | `cfg_masked` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `cfg_unmasked` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)
