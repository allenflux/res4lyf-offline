# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-21.md)　·　[下一页](ports-23.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Sigmas AdaptiveStep](#node-211) | `Sigmas AdaptiveStep` | 6 / 0 | `SIGMAS` |
| [Sigmas Add](#node-212) | `Sigmas Add` | 2 / 0 | `SIGMAS` |
| [Sigmas Append](#node-213) | `Sigmas Append` | 3 / 1 | `SIGMAS` |
| [Sigmas ArcCosine](#node-214) | `Sigmas ArcCosine` | 5 / 0 | `SIGMAS` |
| [Sigmas ArcSine](#node-215) | `Sigmas ArcSine` | 5 / 0 | `SIGMAS` |
| [Sigmas ArcTangent](#node-216) | `Sigmas ArcTangent` | 4 / 0 | `SIGMAS` |
| [Sigmas Attractor](#node-217) | `Sigmas Attractor` | 6 / 0 | `SIGMAS` |
| [Sigmas CatmullRom](#node-218) | `Sigmas CatmullRom` | 4 / 0 | `SIGMAS` |
| [Sigmas Chaos](#node-219) | `Sigmas Chaos` | 6 / 0 | `SIGMAS` |
| [Sigmas Cleanup](#node-220) | `Sigmas Cleanup` | 2 / 0 | `SIGMAS` |

<a name="node-211"></a>

### Sigmas AdaptiveStep

工作流标识 `Sigmas AdaptiveStep`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas AdaptiveStep"]
    A["sigmas · SIGMAS<br/>adaptation_type · COMBO<br/>sensitivity · FLOAT<br/>min_step · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `adaptation_type` | `COMBO` | 下拉选项 |
| 必填 | `sensitivity` | `FLOAT` | 0.1 ～ 10.0 |
| 必填 | `min_step` | `FLOAT` | 0.0001 ～ 1.0 |
| 必填 | `max_step` | `FLOAT` | 0.01 ～ 10.0 |
| 必填 | `target_steps` | `INT` | 0 ～ 1000 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-212"></a>

### Sigmas Add

工作流标识 `Sigmas Add`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Add"]
    A["sigmas · SIGMAS<br/>addend · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `addend` | `FLOAT` | -1000 ～ 1000 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-213"></a>

### Sigmas Append

工作流标识 `Sigmas Append`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Append"]
    A["sigmas · SIGMAS<br/>value · FLOAT<br/>count · INT"] -->|必填| N
    B["additional_sigmas · SIGMAS"] -->|可选| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `value` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `count` | `INT` | 1 ～ 100 |
| 可选 | `additional_sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-214"></a>

### Sigmas ArcCosine

工作流标识 `Sigmas ArcCosine`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas ArcCosine"]
    A["sigmas · SIGMAS<br/>normalize_input · BOOLEAN<br/>scale_output · BOOLEAN<br/>out_min · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `normalize_input` | `BOOLEAN` | 布尔值 |
| 必填 | `scale_output` | `BOOLEAN` | 布尔值 |
| 必填 | `out_min` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `out_max` | `FLOAT` | -10000.0 ～ 10000.0 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-215"></a>

### Sigmas ArcSine

工作流标识 `Sigmas ArcSine`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas ArcSine"]
    A["sigmas · SIGMAS<br/>normalize_input · BOOLEAN<br/>scale_output · BOOLEAN<br/>out_min · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `normalize_input` | `BOOLEAN` | 布尔值 |
| 必填 | `scale_output` | `BOOLEAN` | 布尔值 |
| 必填 | `out_min` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `out_max` | `FLOAT` | -10000.0 ～ 10000.0 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-216"></a>

### Sigmas ArcTangent

工作流标识 `Sigmas ArcTangent`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas ArcTangent"]
    A["sigmas · SIGMAS<br/>scale_output · BOOLEAN<br/>out_min · FLOAT<br/>out_max · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `scale_output` | `BOOLEAN` | 布尔值 |
| 必填 | `out_min` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `out_max` | `FLOAT` | -10000.0 ～ 10000.0 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-217"></a>

### Sigmas Attractor

工作流标识 `Sigmas Attractor`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Attractor"]
    A["sigmas · SIGMAS<br/>attractor · COMBO<br/>iterations · INT<br/>dt · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `attractor` | `COMBO` | 下拉选项 |
| 必填 | `iterations` | `INT` | 1 ～ 50 |
| 必填 | `dt` | `FLOAT` | 0.001 ～ 0.1 |
| 必填 | `component` | `COMBO` | 下拉选项 |
| 必填 | `normalize_output` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-218"></a>

### Sigmas CatmullRom

工作流标识 `Sigmas CatmullRom`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas CatmullRom"]
    A["sigmas · SIGMAS<br/>tension · FLOAT<br/>points · INT<br/>boundary_condition · COMBO"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `tension` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `points` | `INT` | 5 ～ 1000 |
| 必填 | `boundary_condition` | `COMBO` | 下拉选项 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-219"></a>

### Sigmas Chaos

工作流标识 `Sigmas Chaos`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Chaos"]
    A["sigmas · SIGMAS<br/>system · COMBO<br/>parameter · FLOAT<br/>iterations · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `system` | `COMBO` | 下拉选项 |
| 必填 | `parameter` | `FLOAT` | 0.1 ～ 5.0 |
| 必填 | `iterations` | `INT` | 1 ～ 100 |
| 必填 | `normalize_output` | `BOOLEAN` | 布尔值 |
| 必填 | `use_as_seed` | `BOOLEAN` | 布尔值 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-220"></a>

### Sigmas Cleanup

工作流标识 `Sigmas Cleanup`　·　菜单 `RES4LYF/sigmas`

```mermaid
flowchart LR
    N["Sigmas Cleanup"]
    A["sigmas · SIGMAS<br/>sigmin · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 接线输入 |
| 必填 | `sigmin` | `FLOAT` | 0 ～ 1000 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-21.md)　·　[下一页](ports-23.md)
