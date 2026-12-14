# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-25.md)　·　[下一页](ports-27.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Sigmas Mult](#node-251) | `Sigmas Mult` | 2 / 1 | `SIGMAS` |
| [Sigmas Noise Inversion](#node-252) | `Sigmas Noise Inversion` | 1 / 0 | `SIGMAS` |
| [Sigmas NormalizingFlows](#node-253) | `Sigmas NormalizingFlows` | 6 / 0 | `SIGMAS` |
| [Sigmas Pad](#node-254) | `Sigmas Pad` | 2 / 0 | `SIGMAS` |
| [Sigmas Percentile](#node-255) | `Sigmas Percentile` | 6 / 0 | `SIGMAS` |
| [Sigmas PersistentHomology](#node-256) | `Sigmas PersistentHomology` | 6 / 0 | `SIGMAS` |
| [Sigmas Power](#node-257) | `Sigmas Power` | 2 / 0 | `SIGMAS` |
| [Sigmas QuantileNorm](#node-258) | `Sigmas QuantileNorm` | 3 / 1 | `SIGMAS` |
| [Sigmas Quotient](#node-259) | `Sigmas Quotient` | 2 / 0 | `SIGMAS` |
| [Sigmas ReactionDiffusion](#node-260) | `Sigmas ReactionDiffusion` | 9 / 0 | `SIGMAS` |

<a name="node-251"></a>

### Sigmas Mult

工作流标识 `Sigmas Mult`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Mult"]
    A["sigmas · SIGMAS<br/>multiplier · FLOAT"] -->|必填| N
    B["sigmas2 · SIGMAS"] -->|可选| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `multiplier` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `sigmas2` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-252"></a>

### Sigmas Noise Inversion

工作流标识 `Sigmas Noise Inversion`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Noise Inversion"]
    A["sigmas · SIGMAS"] -->|必填| N
    N -->|输出| Z["sigmas_fwd · SIGMAS<br/>sigmas_rev · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 输出 1 | `sigmas_fwd` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `sigmas_rev` | `SIGMAS` | 噪声强度序列 |

<a name="node-253"></a>

### Sigmas NormalizingFlows

工作流标识 `Sigmas NormalizingFlows`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas NormalizingFlows"]
    A["steps · INT<br/>start_value · FLOAT<br/>end_value · FLOAT<br/>flow_type · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 5 ～ 100 |
| 必填 | `start_value` | `FLOAT` | 0.1 ～ 50.0 |
| 必填 | `end_value` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `flow_type` | `COMBO` | 下拉选项 |
| 必填 | `num_transforms` | `INT` | 1 ～ 10 |
| 必填 | `seed` | `INT` | 0 ～ 99999 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-254"></a>

### Sigmas Pad

工作流标识 `Sigmas Pad`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Pad"]
    A["sigmas · SIGMAS<br/>value · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `value` | `FLOAT` | -10000 ～ 10000 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-255"></a>

### Sigmas Percentile

工作流标识 `Sigmas Percentile`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Percentile"]
    A["sigmas · SIGMAS<br/>percentile_min · FLOAT<br/>percentile_max · FLOAT<br/>target_min · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `percentile_min` | `FLOAT` | 0.0 ～ 49.0 |
| 必填 | `percentile_max` | `FLOAT` | 51.0 ～ 100.0 |
| 必填 | `target_min` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `target_max` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `clip_outliers` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-256"></a>

### Sigmas PersistentHomology

工作流标识 `Sigmas PersistentHomology`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas PersistentHomology"]
    A["steps · INT<br/>start_value · FLOAT<br/>end_value · FLOAT<br/>persistence_type · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 5 ～ 100 |
| 必填 | `start_value` | `FLOAT` | 0.1 ～ 50.0 |
| 必填 | `end_value` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `persistence_type` | `COMBO` | 下拉选项 |
| 必填 | `birth_density` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `death_density` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-257"></a>

### Sigmas Power

工作流标识 `Sigmas Power`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Power"]
    A["sigmas · SIGMAS<br/>power · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `power` | `FLOAT` | -100 ～ 100 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-258"></a>

### Sigmas QuantileNorm

工作流标识 `Sigmas QuantileNorm`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas QuantileNorm"]
    A["sigmas · SIGMAS<br/>target_distribution · COMBO<br/>num_quantiles · INT"] -->|必填| N
    B["reference_sigmas · SIGMAS"] -->|可选| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `target_distribution` | `COMBO` | 下拉选项 |
| 必填 | `num_quantiles` | `INT` | 10 ～ 1000 |
| 可选 | `reference_sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-259"></a>

### Sigmas Quotient

工作流标识 `Sigmas Quotient`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Quotient"]
    A["sigmas · SIGMAS<br/>divisor · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `divisor` | `FLOAT` | -1000 ～ 1000 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-260"></a>

### Sigmas ReactionDiffusion

工作流标识 `Sigmas ReactionDiffusion`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas ReactionDiffusion"]
    A["sigmas · SIGMAS<br/>system · COMBO<br/>iterations · INT<br/>dt · FLOAT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `system` | `COMBO` | 下拉选项 |
| 必填 | `iterations` | `INT` | 1 ～ 100 |
| 必填 | `dt` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `param_a` | `FLOAT` | 0.01 ～ 0.1 |
| 必填 | `param_b` | `FLOAT` | 0.01 ～ 0.1 |
| 必填 | `diffusion_a` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `diffusion_b` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `normalize_output` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-25.md)　·　[下一页](ports-27.md)
