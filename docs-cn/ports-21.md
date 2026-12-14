# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-20.md)　·　[下一页](ports-22.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ClownScheduler](#node-201) | `ClownScheduler` | 9 / 1 | `SIGMAS` |
| [Constant Scheduler](#node-202) | `Constant Scheduler` | 4 / 0 | `SIGMAS` |
| [Linear Quadratic Advanced](#node-203) | `Linear Quadratic Advanced` | 5 / 0 | `SIGMAS` |
| [Sigmas Iteration Karras](#node-204) | `Sigmas Iteration Karras` | 7 / 2 | `SIGMAS` |
| [Sigmas Iteration Polyexp](#node-205) | `Sigmas Iteration Polyexp` | 7 / 2 | `SIGMAS` |
| [Tan Scheduler](#node-206) | `Tan Scheduler` | 7 / 0 | `SIGMAS` |
| [Tan Scheduler 2](#node-207) | `Tan Scheduler 2` | 10 / 0 | `SIGMAS` |
| [Tan Scheduler 2 Simple](#node-208) | `Tan Scheduler 2 Simple` | 9 / 0 | `SIGMAS` |
| [Sigmas Abs](#node-209) | `Sigmas Abs` | 1 / 0 | `SIGMAS` |
| [Sigmas AdaptiveNoiseFloor](#node-210) | `Sigmas AdaptiveNoiseFloor` | 4 / 0 | `SIGMAS` |

<a name="node-201"></a>

### ClownScheduler

工作流标识 `ClownScheduler`　·　菜单 `RES4LYF/schedulers`

```mermaid
flowchart LR
    N["ClownScheduler"]
    A["pad_start_value · FLOAT<br/>start_value · FLOAT<br/>end_value · FLOAT<br/>pad_end_value · FLOAT<br/>另有 5 项"] -->|必填| N
    B["model · MODEL"] -->|可选| N
    N -->|输出| Z["sigmas · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pad_start_value` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `start_value` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `end_value` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `pad_end_value` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `scheduler_start_step` | `INT` | 0 ～ 10000 |
| 必填 | `scheduler_end_step` | `INT` | -1 ～ 10000 |
| 必填 | `total_steps` | `INT` | -1 ～ 10000 |
| 必填 | `flip_schedule` | `BOOLEAN` | 布尔值 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `sigmas` | `SIGMAS` | 噪声强度序列 |

<a name="node-202"></a>

### Constant Scheduler

工作流标识 `Constant Scheduler`　·　菜单 `RES4LYF/schedulers`

```mermaid
flowchart LR
    N["Constant Scheduler"]
    A["steps · INT<br/>value_start · FLOAT<br/>value_end · FLOAT<br/>cutoff_percent · FLOAT"] -->|必填| N
    N -->|输出| Z["sigmas · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 0 ～ 100000 |
| 必填 | `value_start` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `value_end` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `cutoff_percent` | `FLOAT` | 0 ～ 1 |
| 输出 1 | `sigmas` | `SIGMAS` | 噪声强度序列 |

<a name="node-203"></a>

### Linear Quadratic Advanced

工作流标识 `Linear Quadratic Advanced`　·　菜单 `RES4LYF/schedulers`

```mermaid
flowchart LR
    N["Linear Quadratic Advanced"]
    A["model · MODEL<br/>steps · INT<br/>denoise · FLOAT<br/>inflection_percent · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["sigmas · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `steps` | `INT` | 0 ～ 100000 |
| 必填 | `denoise` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `inflection_percent` | `FLOAT` | 0 ～ 1 |
| 必填 | `threshold_noise` | `FLOAT` | 0.001 ～ 1.0 |
| 输出 1 | `sigmas` | `SIGMAS` | 噪声强度序列 |

<a name="node-204"></a>

### Sigmas Iteration Karras

工作流标识 `Sigmas Iteration Karras`　·　菜单 `RES4LYF/schedulers`

```mermaid
flowchart LR
    N["Sigmas Iteration Karras"]
    A["steps_up · INT<br/>steps_down · INT<br/>rho_up · FLOAT<br/>rho_down · FLOAT<br/>另有 3 项"] -->|必填| N
    B["momentums · SIGMAS<br/>sigmas · SIGMAS"] -->|可选| N
    N -->|输出| Z["momentums · SIGMAS<br/>sigmas · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps_up` | `INT` | 0 ～ 10000 |
| 必填 | `steps_down` | `INT` | 0 ～ 10000 |
| 必填 | `rho_up` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `rho_down` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `s_min_start` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `s_max` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `s_min_end` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `momentums` | `SIGMAS` | 噪声强度序列 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `momentums` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `sigmas` | `SIGMAS` | 噪声强度序列 |

<a name="node-205"></a>

### Sigmas Iteration Polyexp

工作流标识 `Sigmas Iteration Polyexp`　·　菜单 `RES4LYF/schedulers`

```mermaid
flowchart LR
    N["Sigmas Iteration Polyexp"]
    A["steps_up · INT<br/>steps_down · INT<br/>rho_up · FLOAT<br/>rho_down · FLOAT<br/>另有 3 项"] -->|必填| N
    B["momentums · SIGMAS<br/>sigmas · SIGMAS"] -->|可选| N
    N -->|输出| Z["momentums · SIGMAS<br/>sigmas · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps_up` | `INT` | 0 ～ 10000 |
| 必填 | `steps_down` | `INT` | 0 ～ 10000 |
| 必填 | `rho_up` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `rho_down` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `s_min_start` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `s_max` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `s_min_end` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `momentums` | `SIGMAS` | 噪声强度序列 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `momentums` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `sigmas` | `SIGMAS` | 噪声强度序列 |

<a name="node-206"></a>

### Tan Scheduler

工作流标识 `Tan Scheduler`　·　菜单 `RES4LYF/schedulers`

```mermaid
flowchart LR
    N["Tan Scheduler"]
    A["steps · INT<br/>offset · FLOAT<br/>slope · FLOAT<br/>start · FLOAT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 0 ～ 100000 |
| 必填 | `offset` | `FLOAT` | 0 ～ 100000 |
| 必填 | `slope` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `start` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `end` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `sgm` | `BOOLEAN` | 布尔值 |
| 必填 | `pad` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-207"></a>

### Tan Scheduler 2

工作流标识 `Tan Scheduler 2`　·　菜单 `RES4LYF/schedulers`

```mermaid
flowchart LR
    N["Tan Scheduler 2"]
    A["steps · INT<br/>midpoint · INT<br/>pivot_1 · INT<br/>pivot_2 · INT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["sigmas · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 0 ～ 100000 |
| 必填 | `midpoint` | `INT` | 0 ～ 100000 |
| 必填 | `pivot_1` | `INT` | 0 ～ 100000 |
| 必填 | `pivot_2` | `INT` | 0 ～ 100000 |
| 必填 | `slope_1` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `slope_2` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `start` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `middle` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `end` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `pad` | `BOOLEAN` | 布尔值 |
| 输出 1 | `sigmas` | `SIGMAS` | 噪声强度序列 |

<a name="node-208"></a>

### Tan Scheduler 2 Simple

工作流标识 `Tan Scheduler 2 Simple`　·　菜单 `RES4LYF/schedulers`

```mermaid
flowchart LR
    N["Tan Scheduler 2 Simple"]
    A["steps · INT<br/>pivot_1 · FLOAT<br/>pivot_2 · FLOAT<br/>slope_1 · FLOAT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["sigmas · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 0 ～ 100000 |
| 必填 | `pivot_1` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `pivot_2` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `slope_1` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `slope_2` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `start` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `middle` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `end` | `FLOAT` | -100000 ～ 100000 |
| 必填 | `pad` | `BOOLEAN` | 布尔值 |
| 输出 1 | `sigmas` | `SIGMAS` | 噪声强度序列 |

<a name="node-209"></a>

### Sigmas Abs

工作流标识 `Sigmas Abs`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Abs"]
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

<a name="node-210"></a>

### Sigmas AdaptiveNoiseFloor

工作流标识 `Sigmas AdaptiveNoiseFloor`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas AdaptiveNoiseFloor"]
    A["sigmas · SIGMAS<br/>min_noise_level · FLOAT<br/>adaptation_factor · FLOAT<br/>window_size · INT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `min_noise_level` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `adaptation_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `window_size` | `INT` | 1 ～ 10 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-20.md)　·　[下一页](ports-22.md)
