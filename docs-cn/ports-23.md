# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-22.md)　·　[下一页](ports-24.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Sigmas CNFInverse](#node-221) | `Sigmas CNFInverse` | 4 / 0 | `SIGMAS` |
| [Sigmas CollatzIteration](#node-222) | `Sigmas CollatzIteration` | 4 / 0 | `SIGMAS` |
| [Sigmas Concat](#node-223) | `Sigmas Concat` | 2 / 0 | `SIGMAS` |
| [Sigmas ConwaySequence](#node-224) | `Sigmas ConwaySequence` | 5 / 0 | `SIGMAS` |
| [Sigmas Count](#node-225) | `Sigmas Count` | 1 / 0 | `INT` |
| [Sigmas CrossProduct](#node-226) | `Sigmas CrossProduct` | 2 / 0 | `SIGMAS` |
| [Sigmas DeleteBelowFloor](#node-227) | `Sigmas DeleteBelowFloor` | 2 / 0 | `SIGMAS` |
| [Sigmas DeleteDuplicates](#node-228) | `Sigmas DeleteDuplicates` | 1 / 0 | `SIGMAS` |
| [Sigmas DotProduct](#node-229) | `Sigmas DotProduct` | 3 / 0 | `SIGMAS` |
| [Sigmas Easing](#node-230) | `Sigmas Easing` | 6 / 0 | `SIGMAS` |

<a name="node-221"></a>

### Sigmas CNFInverse

工作流标识 `Sigmas CNFInverse`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas CNFInverse"]
    A["sigmas · SIGMAS<br/>time_steps · INT<br/>flow_type · COMBO<br/>reverse · BOOLEAN"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `time_steps` | `INT` | 5 ～ 100 |
| 必填 | `flow_type` | `COMBO` | 下拉选项 |
| 必填 | `reverse` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-222"></a>

### Sigmas CollatzIteration

工作流标识 `Sigmas CollatzIteration`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas CollatzIteration"]
    A["sigmas · SIGMAS<br/>iterations · INT<br/>scaling_factor · FLOAT<br/>normalize_output · BOOLEAN"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `iterations` | `INT` | 1 ～ 20 |
| 必填 | `scaling_factor` | `FLOAT` | 0.0001 ～ 10.0 |
| 必填 | `normalize_output` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-223"></a>

### Sigmas Concat

工作流标识 `Sigmas Concat`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Concat"]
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

<a name="node-224"></a>

### Sigmas ConwaySequence

工作流标识 `Sigmas ConwaySequence`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas ConwaySequence"]
    A["steps · INT<br/>sequence_type · COMBO<br/>normalize_range · BOOLEAN<br/>min_value · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps` | `INT` | 1 ～ 50 |
| 必填 | `sequence_type` | `COMBO` | 下拉选项 |
| 必填 | `normalize_range` | `BOOLEAN` | 布尔值 |
| 必填 | `min_value` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `max_value` | `FLOAT` | 0.0 ～ 50.0 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-225"></a>

### Sigmas Count

工作流标识 `Sigmas Count`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Count"]
    A["sigmas · SIGMAS"] -->|必填| N
    N -->|输出| Z["count · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `count` | `INT` | 整数 |

<a name="node-226"></a>

### Sigmas CrossProduct

工作流标识 `Sigmas CrossProduct`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas CrossProduct"]
    A["sigmas_a · SIGMAS<br/>sigmas_b · SIGMAS"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas_a` | `SIGMAS` | 接线输入 |
| 必填 | `sigmas_b` | `SIGMAS` | 接线输入 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-227"></a>

### Sigmas DeleteBelowFloor

工作流标识 `Sigmas DeleteBelowFloor`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas DeleteBelowFloor"]
    A["sigmas · SIGMAS<br/>floor · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `floor` | `FLOAT` | -10000 ～ 10000 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-228"></a>

### Sigmas DeleteDuplicates

工作流标识 `Sigmas DeleteDuplicates`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas DeleteDuplicates"]
    A["sigmas_1 · SIGMAS"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas_1` | `SIGMAS` | 接线输入 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-229"></a>

### Sigmas DotProduct

工作流标识 `Sigmas DotProduct`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas DotProduct"]
    A["sigmas_a · SIGMAS<br/>sigmas_b · SIGMAS<br/>normalize · BOOLEAN"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas_a` | `SIGMAS` | 接线输入 |
| 必填 | `sigmas_b` | `SIGMAS` | 接线输入 |
| 必填 | `normalize` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-230"></a>

### Sigmas Easing

工作流标识 `Sigmas Easing`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Easing"]
    A["sigmas · SIGMAS<br/>easing_type · COMBO<br/>easing_mode · COMBO<br/>normalize_input · BOOLEAN<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `easing_type` | `COMBO` | 下拉选项 |
| 必填 | `easing_mode` | `COMBO` | 下拉选项 |
| 必填 | `normalize_input` | `BOOLEAN` | 布尔值 |
| 必填 | `normalize_output` | `BOOLEAN` | 布尔值 |
| 必填 | `strength` | `FLOAT` | 0.1 ～ 10.0 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-22.md)　·　[下一页](ports-24.md)
