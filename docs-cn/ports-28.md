# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-27.md)　·　[下一页](ports-29.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Sigmas StepwiseMultirate](#node-271) | `Sigmas StepwiseMultirate` | 6 / 0 | `SIGMAS` |
| [Sigmas TimeStep](#node-272) | `Sigmas TimeStep` | 4 / 0 | `SIGMAS` |
| [Sigmas Truncate](#node-273) | `Sigmas Truncate` | 2 / 0 | `SIGMAS` |
| [Sigmas Unpad](#node-274) | `Sigmas Unpad` | 1 / 0 | `SIGMAS` |
| [Sigmas Variance Floor](#node-275) | `Sigmas Variance Floor` | 1 / 0 | `SIGMAS` |
| [Sigmas ZetaEta](#node-276) | `Sigmas ZetaEta` | 6 / 0 | `SIGMAS` |
| [Sigmas2 Add](#node-277) | `Sigmas2 Add` | 2 / 0 | `SIGMAS` |
| [Sigmas2 Mult](#node-278) | `Sigmas2 Mult` | 2 / 0 | `SIGMAS` |
| [SigmasPreview](#node-279) | `SigmasPreview` | 3 / 0 | `IMAGE` |
| [SigmasSchedulePreview](#node-280) | `SigmasSchedulePreview` | 10 / 1 | 执行终点 |

<a name="node-271"></a>

### Sigmas StepwiseMultirate

工作流标识 `Sigmas StepwiseMultirate`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas StepwiseMultirate"]
    A["steps · INT<br/>rates · STRING<br/>boundaries · STRING<br/>start_value · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 1 ～ 1000 |
| 必填 | `rates` | `STRING` | 文本 |
| 必填 | `boundaries` | `STRING` | 文本 |
| 必填 | `start_value` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `end_value` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `pad_end` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-272"></a>

### Sigmas TimeStep

工作流标识 `Sigmas TimeStep`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas TimeStep"]
    A["sigmas · SIGMAS<br/>dt · FLOAT<br/>scaling · COMBO<br/>decay · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `dt` | `FLOAT` | 0.0001 ～ 10.0 |
| 必填 | `scaling` | `COMBO` | 下拉选项 |
| 必填 | `decay` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-273"></a>

### Sigmas Truncate

工作流标识 `Sigmas Truncate`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Truncate"]
    A["sigmas · SIGMAS<br/>sigmas_until · INT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `sigmas_until` | `INT` | 0 ～ 1000 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-274"></a>

### Sigmas Unpad

工作流标识 `Sigmas Unpad`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Unpad"]
    A["sigmas · SIGMAS"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-275"></a>

### Sigmas Variance Floor

工作流标识 `Sigmas Variance Floor`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Variance Floor"]
    A["sigmas · SIGMAS"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-276"></a>

### Sigmas ZetaEta

工作流标识 `Sigmas ZetaEta`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas ZetaEta"]
    A["sigmas · SIGMAS<br/>function · COMBO<br/>offset · FLOAT<br/>scale · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `function` | `COMBO` | 下拉选项 |
| 必填 | `offset` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `scale` | `FLOAT` | 0.01 ～ 10.0 |
| 必填 | `normalize_output` | `BOOLEAN` | 布尔值 |
| 必填 | `approx_terms` | `INT` | 10 ～ 1000 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-277"></a>

### Sigmas2 Add

工作流标识 `Sigmas2 Add`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas2 Add"]
    A["sigmas_1 · SIGMAS<br/>sigmas_2 · SIGMAS"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas_1` | `SIGMAS` | 接线输入 |
| 必填 | `sigmas_2` | `SIGMAS` | 接线输入 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-278"></a>

### Sigmas2 Mult

工作流标识 `Sigmas2 Mult`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas2 Mult"]
    A["sigmas_1 · SIGMAS<br/>sigmas_2 · SIGMAS"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas_1` | `SIGMAS` | 接线输入 |
| 必填 | `sigmas_2` | `SIGMAS` | 接线输入 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-279"></a>

### SigmasPreview

工作流标识 `SigmasPreview`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["SigmasPreview"]
    A["sigmas · SIGMAS<br/>print_as_list · BOOLEAN<br/>line_color · STRING"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `print_as_list` | `BOOLEAN` | 布尔值 |
| 必填 | `line_color` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-280"></a>

### SigmasSchedulePreview

工作流标识 `SigmasSchedulePreview`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["SigmasSchedulePreview"]
    A["model · MODEL<br/>noise_mode · COMBO<br/>eta · FLOAT<br/>s_noise · FLOAT<br/>另有 6 项"] -->|必填| N
    B["sigmas · SIGMAS"] -->|可选| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `noise_mode` | `COMBO` | 下拉选项 |
| 必填 | `eta` | `FLOAT` | -1000.0 ～ 1000.0 |
| 必填 | `s_noise` | `FLOAT` | -1000.0 ～ 1000.0 |
| 必填 | `denoise` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `denoise_alt` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `plot_max` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `plot_min` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-27.md)　·　[下一页](ports-29.md)
