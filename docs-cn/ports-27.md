# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-26.md)　·　[下一页](ports-28.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Sigmas Resample](#node-261) | `Sigmas Resample` | 5 / 0 | `SIGMAS` |
| [Sigmas Rescale](#node-262) | `Sigmas Rescale` | 3 / 0 | `SIGMAS` |
| [Sigmas RiemannianFlow](#node-263) | `Sigmas RiemannianFlow` | 5 / 0 | `SIGMAS` |
| [Sigmas SetFloor](#node-264) | `Sigmas SetFloor` | 3 / 0 | `SIGMAS` |
| [Sigmas Sigmoid](#node-265) | `Sigmas Sigmoid` | 5 / 0 | `SIGMAS` |
| [Sigmas SmoothStep](#node-266) | `Sigmas SmoothStep` | 4 / 0 | `SIGMAS` |
| [Sigmas Split](#node-267) | `Sigmas Split` | 3 / 0 | `SIGMAS` |
| [Sigmas Split Value](#node-268) | `Sigmas Split Value` | 3 / 0 | `SIGMAS` |
| [Sigmas SquareRoot](#node-269) | `Sigmas SquareRoot` | 2 / 0 | `SIGMAS` |
| [Sigmas Start](#node-270) | `Sigmas Start` | 2 / 0 | `SIGMAS` |

<a name="node-261"></a>

### Sigmas Resample

工作流标识 `Sigmas Resample`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Resample"]
    A["sigmas_in · SIGMAS<br/>output_length · INT<br/>mode · COMBO<br/>order · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["sigmas · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas_in` | `SIGMAS` | 接线输入 |
| 必填 | `output_length` | `INT` | 0 ～ 10000 |
| 必填 | `mode` | `COMBO` | `linear` / `nearest` / `polynomial` / `exponential` / `power` / `model` |
| 必填 | `order` | `INT` | 1 ～ 64 |
| 必填 | `rescale_after` | `BOOLEAN` | 布尔值 |
| 输出 1 | `sigmas` | `SIGMAS` | 噪声强度序列 |

<a name="node-262"></a>

### Sigmas Rescale

工作流标识 `Sigmas Rescale`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Rescale"]
    A["start · FLOAT<br/>end · FLOAT<br/>sigmas · SIGMAS"] -->|必填| N
    N -->|输出| Z["sigmas_rescaled · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `start` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `end` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `sigmas_rescaled` | `SIGMAS` | 噪声强度序列 |

<a name="node-263"></a>

### Sigmas RiemannianFlow

工作流标识 `Sigmas RiemannianFlow`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas RiemannianFlow"]
    A["steps · INT<br/>metric_type · COMBO<br/>curvature · FLOAT<br/>start_value · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 5 ～ 100 |
| 必填 | `metric_type` | `COMBO` | 下拉选项 |
| 必填 | `curvature` | `FLOAT` | 0.1 ～ 10.0 |
| 必填 | `start_value` | `FLOAT` | 0.1 ～ 50.0 |
| 必填 | `end_value` | `FLOAT` | 0.0 ～ 10.0 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-264"></a>

### Sigmas SetFloor

工作流标识 `Sigmas SetFloor`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas SetFloor"]
    A["sigmas · SIGMAS<br/>floor · FLOAT<br/>new_floor · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `floor` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `new_floor` | `FLOAT` | -10000 ～ 10000 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-265"></a>

### Sigmas Sigmoid

工作流标识 `Sigmas Sigmoid`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Sigmoid"]
    A["sigmas · SIGMAS<br/>variant · COMBO<br/>gain · FLOAT<br/>offset · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `variant` | `COMBO` | 下拉选项 |
| 必填 | `gain` | `FLOAT` | 0.01 ～ 10.0 |
| 必填 | `offset` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `normalize_output` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-266"></a>

### Sigmas SmoothStep

工作流标识 `Sigmas SmoothStep`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas SmoothStep"]
    A["sigmas · SIGMAS<br/>edge0 · FLOAT<br/>edge1 · FLOAT<br/>mode · COMBO"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `edge0` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `edge1` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `mode` | `COMBO` | `smoothstep` / `smootherstep` |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-267"></a>

### Sigmas Split

工作流标识 `Sigmas Split`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Split"]
    A["sigmas · SIGMAS<br/>sigmas_start · INT<br/>sigmas_end · INT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `sigmas_start` | `INT` | 0 ～ 1000 |
| 必填 | `sigmas_end` | `INT` | 0 ～ 1000 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-268"></a>

### Sigmas Split Value

工作流标识 `Sigmas Split Value`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Split Value"]
    A["sigmas · SIGMAS<br/>split_value · FLOAT<br/>bias_split_up · BOOLEAN"] -->|必填| N
    N -->|输出| Z["high_sigmas · SIGMAS<br/>low_sigmas · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `split_value` | `FLOAT` | 0.0 ～ 80085.0 |
| 必填 | `bias_split_up` | `BOOLEAN` | 布尔值 |
| 输出 1 | `high_sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `low_sigmas` | `SIGMAS` | 噪声强度序列 |

<a name="node-269"></a>

### Sigmas SquareRoot

工作流标识 `Sigmas SquareRoot`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas SquareRoot"]
    A["sigmas · SIGMAS<br/>handle_negative · BOOLEAN"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `handle_negative` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-270"></a>

### Sigmas Start

工作流标识 `Sigmas Start`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Start"]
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

[返回节点索引](../README.md#catalog)　·　[上一页](ports-26.md)　·　[下一页](ports-28.md)
