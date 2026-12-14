# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-23.md)　·　[下一页](ports-25.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Sigmas Fmod](#node-231) | `Sigmas Fmod` | 2 / 0 | `SIGMAS` |
| [Sigmas Frac](#node-232) | `Sigmas Frac` | 1 / 0 | `SIGMAS` |
| [Sigmas From Text](#node-233) | `Sigmas From Text` | 1 / 0 | `SIGMAS` |
| [Sigmas GammaBeta](#node-234) | `Sigmas GammaBeta` | 7 / 0 | `SIGMAS` |
| [Sigmas Gaussian](#node-235) | `Sigmas Gaussian` | 5 / 0 | `SIGMAS` |
| [Sigmas GaussianCDF](#node-236) | `Sigmas GaussianCDF` | 4 / 0 | `SIGMAS` |
| [Sigmas GilbreathSequence](#node-237) | `Sigmas GilbreathSequence` | 5 / 0 | `SIGMAS` |
| [Sigmas HarmonicDecay](#node-238) | `Sigmas HarmonicDecay` | 6 / 0 | `SIGMAS` |
| [Sigmas Hyperbolic](#node-239) | `Sigmas Hyperbolic` | 4 / 0 | `SIGMAS` |
| [Sigmas If](#node-240) | `Sigmas If` | 5 / 0 | `SIGMAS` |

<a name="node-231"></a>

### Sigmas Fmod

工作流标识 `Sigmas Fmod`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Fmod"]
    A["sigmas · SIGMAS<br/>divisor · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `divisor` | `FLOAT` | 0.0001 ～ 10000.0 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-232"></a>

### Sigmas Frac

工作流标识 `Sigmas Frac`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Frac"]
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

<a name="node-233"></a>

### Sigmas From Text

工作流标识 `Sigmas From Text`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas From Text"]
    A["text · STRING"] -->|必填| N
    N -->|输出| Z["sigmas · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 输出 1 | `sigmas` | `SIGMAS` | 噪声强度序列 |

<a name="node-234"></a>

### Sigmas GammaBeta

工作流标识 `Sigmas GammaBeta`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas GammaBeta"]
    A["sigmas · SIGMAS<br/>function · COMBO<br/>offset · FLOAT<br/>scale · FLOAT<br/>另有 3 项"] -->|必填| N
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
| 必填 | `parameter_a` | `FLOAT` | 0.1 ～ 10.0 |
| 必填 | `parameter_b` | `FLOAT` | 0.1 ～ 10.0 |
| 必填 | `normalize_output` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-235"></a>

### Sigmas Gaussian

工作流标识 `Sigmas Gaussian`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Gaussian"]
    A["sigmas · SIGMAS<br/>mean · FLOAT<br/>std · FLOAT<br/>operation · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `mean` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `std` | `FLOAT` | 0.01 ～ 10.0 |
| 必填 | `operation` | `COMBO` | `pdf` / `cdf` / `inverse_cdf` / `transform` / `modulate` |
| 必填 | `normalize_output` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-236"></a>

### Sigmas GaussianCDF

工作流标识 `Sigmas GaussianCDF`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas GaussianCDF"]
    A["sigmas · SIGMAS<br/>mu · FLOAT<br/>sigma · FLOAT<br/>normalize_output · BOOLEAN"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `mu` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `sigma` | `FLOAT` | 0.01 ～ 10.0 |
| 必填 | `normalize_output` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-237"></a>

### Sigmas GilbreathSequence

工作流标识 `Sigmas GilbreathSequence`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas GilbreathSequence"]
    A["steps · INT<br/>levels · INT<br/>normalize_range · BOOLEAN<br/>min_value · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 10 ～ 100 |
| 必填 | `levels` | `INT` | 1 ～ 10 |
| 必填 | `normalize_range` | `BOOLEAN` | 布尔值 |
| 必填 | `min_value` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `max_value` | `FLOAT` | 0.0 ～ 50.0 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-238"></a>

### Sigmas HarmonicDecay

工作流标识 `Sigmas HarmonicDecay`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas HarmonicDecay"]
    A["steps · INT<br/>start_value · FLOAT<br/>end_value · FLOAT<br/>harmonic_offset · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 1 ～ 1000 |
| 必填 | `start_value` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `end_value` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `harmonic_offset` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `decay_rate` | `FLOAT` | 0.1 ～ 10.0 |
| 必填 | `pad_end` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-239"></a>

### Sigmas Hyperbolic

工作流标识 `Sigmas Hyperbolic`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Hyperbolic"]
    A["sigmas · SIGMAS<br/>function · COMBO<br/>scale · FLOAT<br/>normalize_output · BOOLEAN"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `function` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 0.01 ～ 10.0 |
| 必填 | `normalize_output` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-240"></a>

### Sigmas If

工作流标识 `Sigmas If`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas If"]
    A["condition_sigmas · SIGMAS<br/>true_sigmas · SIGMAS<br/>false_sigmas · SIGMAS<br/>threshold · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `condition_sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `true_sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `false_sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `threshold` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `comp_type` | `COMBO` | 下拉选项 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-23.md)　·　[下一页](ports-25.md)
