# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-24.md)　·　[下一页](ports-26.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Sigmas InvLerp](#node-241) | `Sigmas InvLerp` | 3 / 0 | `SIGMAS` |
| [Sigmas KernelSmooth](#node-242) | `Sigmas KernelSmooth` | 4 / 0 | `SIGMAS` |
| [Sigmas LambertW](#node-243) | `Sigmas LambertW` | 5 / 0 | `SIGMAS` |
| [Sigmas LangevinDynamics](#node-244) | `Sigmas LangevinDynamics` | 6 / 0 | `SIGMAS` |
| [Sigmas Lerp](#node-245) | `Sigmas Lerp` | 4 / 0 | `SIGMAS` |
| [Sigmas LinearSine](#node-246) | `Sigmas LinearSine` | 5 / 0 | `SIGMAS` |
| [Sigmas Logarithm2](#node-247) | `Sigmas Logarithm2` | 3 / 0 | `SIGMAS` |
| [Sigmas Math1](#node-248) | `Sigmas Math1` | 10 / 3 | `SIGMAS` |
| [Sigmas Math3](#node-249) | `Sigmas Math3` | 3 / 18 | `SIGMAS` |
| [Sigmas Modulus](#node-250) | `Sigmas Modulus` | 2 / 0 | `SIGMAS` |

<a name="node-241"></a>

### Sigmas InvLerp

工作流标识 `Sigmas InvLerp`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas InvLerp"]
    A["sigmas · SIGMAS<br/>min_value · FLOAT<br/>max_value · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `min_value` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `max_value` | `FLOAT` | -10000.0 ～ 10000.0 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-242"></a>

### Sigmas KernelSmooth

工作流标识 `Sigmas KernelSmooth`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas KernelSmooth"]
    A["sigmas · SIGMAS<br/>kernel · COMBO<br/>kernel_size · INT<br/>sigma · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `kernel` | `COMBO` | 下拉选项 |
| 必填 | `kernel_size` | `INT` | 3 ～ 51 |
| 必填 | `sigma` | `FLOAT` | 0.1 ～ 10.0 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-243"></a>

### Sigmas LambertW

工作流标识 `Sigmas LambertW`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas LambertW"]
    A["sigmas · SIGMAS<br/>branch · COMBO<br/>scale · FLOAT<br/>normalize_output · BOOLEAN<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `branch` | `COMBO` | 下拉选项 |
| 必填 | `scale` | `FLOAT` | 0.01 ～ 10.0 |
| 必填 | `normalize_output` | `BOOLEAN` | 布尔值 |
| 必填 | `max_iterations` | `INT` | 5 ～ 100 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-244"></a>

### Sigmas LangevinDynamics

工作流标识 `Sigmas LangevinDynamics`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas LangevinDynamics"]
    A["steps · INT<br/>start_value · FLOAT<br/>end_value · FLOAT<br/>temperature · FLOAT<br/>另有 2 项"] -->|必填| N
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
| 必填 | `temperature` | `FLOAT` | 0.01 ～ 10.0 |
| 必填 | `friction` | `FLOAT` | 0.1 ～ 10.0 |
| 必填 | `seed` | `INT` | 0 ～ 99999 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-245"></a>

### Sigmas Lerp

工作流标识 `Sigmas Lerp`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Lerp"]
    A["sigmas_a · SIGMAS<br/>sigmas_b · SIGMAS<br/>t · FLOAT<br/>ensure_length · BOOLEAN"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas_a` | `SIGMAS` | 接线输入 |
| 必填 | `sigmas_b` | `SIGMAS` | 接线输入 |
| 必填 | `t` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `ensure_length` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-246"></a>

### Sigmas LinearSine

工作流标识 `Sigmas LinearSine`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas LinearSine"]
    A["sigmas · SIGMAS<br/>amplitude · FLOAT<br/>frequency · FLOAT<br/>phase · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `amplitude` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `frequency` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `phase` | `FLOAT` | -6.28 ～ 6.28 |
| 必填 | `linear_weight` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-247"></a>

### Sigmas Logarithm2

工作流标识 `Sigmas Logarithm2`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Logarithm2"]
    A["sigmas · SIGMAS<br/>handle_negative · BOOLEAN<br/>epsilon · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `handle_negative` | `BOOLEAN` | 布尔值 |
| 必填 | `epsilon` | `FLOAT` | 1e-15 ～ 0.1 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-248"></a>

### Sigmas Math1

工作流标识 `Sigmas Math1`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Math1"]
    A["start · INT<br/>stop · INT<br/>trim · INT<br/>x · FLOAT<br/>另有 6 项"] -->|必填| N
    B["a · SIGMAS<br/>b · SIGMAS<br/>c · SIGMAS"] -->|可选| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `start` | `INT` | 0 ～ 10000 |
| 必填 | `stop` | `INT` | 0 ～ 10000 |
| 必填 | `trim` | `INT` | -10000 ～ 0 |
| 必填 | `x` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `y` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `z` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `f1` | `STRING` | 文本 |
| 必填 | `rescale` | `BOOLEAN` | 布尔值 |
| 必填 | `max1` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `min1` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `a` | `SIGMAS` | 噪声强度序列 |
| 可选 | `b` | `SIGMAS` | 噪声强度序列 |
| 可选 | `c` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-249"></a>

### Sigmas Math3

工作流标识 `Sigmas Math3`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Math3"]
    A["start · INT<br/>stop · INT<br/>trim · INT"] -->|必填| N
    B["a · SIGMAS<br/>b · SIGMAS<br/>c · SIGMAS<br/>x · FLOAT<br/>另有 14 项"] -->|可选| N
    N -->|输出| Z["SIGMAS<br/>SIGMAS<br/>SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `start` | `INT` | 0 ～ 10000 |
| 必填 | `stop` | `INT` | 0 ～ 10000 |
| 必填 | `trim` | `INT` | -10000 ～ 0 |
| 可选 | `a` | `SIGMAS` | 噪声强度序列 |
| 可选 | `b` | `SIGMAS` | 噪声强度序列 |
| 可选 | `c` | `SIGMAS` | 噪声强度序列 |
| 可选 | `x` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `y` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `z` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `f1` | `STRING` | 文本 |
| 可选 | `rescale1` | `BOOLEAN` | 布尔值 |
| 可选 | `max1` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `min1` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `f2` | `STRING` | 文本 |
| 可选 | `rescale2` | `BOOLEAN` | 布尔值 |
| 可选 | `max2` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `min2` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `f3` | `STRING` | 文本 |
| 可选 | `rescale3` | `BOOLEAN` | 布尔值 |
| 可选 | `max3` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `min3` | `FLOAT` | -10000 ～ 10000 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |
| 输出 3 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-250"></a>

### Sigmas Modulus

工作流标识 `Sigmas Modulus`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Modulus"]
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

[返回节点索引](../README.md#catalog)　·　[上一页](ports-24.md)　·　[下一页](ports-26.md)
