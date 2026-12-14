# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Frames Concat](#node-21) | `Frames Concat` | 2 / 0 | `IMAGE` |
| [Frames Slice](#node-22) | `Frames Slice` | 3 / 0 | `IMAGE` |
| [Frequency Separation Hard Light](#node-23) | `Frequency Separation Hard Light` | 0 / 3 | `IMAGE` |
| [Frequency Separation Hard Light LAB](#node-24) | `Frequency Separation Hard Light LAB` | 0 / 3 | `IMAGE` |
| [Frequency Separation Linear Light](#node-25) | `Frequency Separation Linear Light` | 0 / 3 | `IMAGE` |
| [Image Channels LAB](#node-26) | `Image Channels LAB` | 0 / 4 | `IMAGE` |
| [Image Crop Location Exact](#node-27) | `Image Crop Location Exact` | 6 / 0 | `IMAGE` · `CROP_DATA` |
| [Image Gaussian Blur](#node-28) | `Image Gaussian Blur` | 2 / 0 | `IMAGE` |
| [Image Get Color Swatches](#node-29) | `Image Get Color Swatches` | 1 / 0 | `COLOR_SWATCHES` |
| [Image Grain Add](#node-30) | `Image Grain Add` | 2 / 0 | `IMAGE` |

<a name="node-21"></a>

### Frames Concat

工作流标识 `Frames Concat`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Frames Concat"]
    A["frames_0 · IMAGE<br/>frames_1 · IMAGE"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames_0` | `IMAGE` | 图像批次 |
| 必填 | `frames_1` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-22"></a>

### Frames Slice

工作流标识 `Frames Slice`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Frames Slice"]
    A["frames · IMAGE<br/>start · INT<br/>stop · INT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `start` | `INT` | 0 ～ 10000 |
| 必填 | `stop` | `INT` | 1 ～ 10000 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-23"></a>

### Frequency Separation Hard Light

工作流标识 `Frequency Separation Hard Light`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Frequency Separation Hard Light"]
    B["high_pass · IMAGE<br/>original · IMAGE<br/>low_pass · IMAGE"] -->|可选| N
    N -->|输出| Z["high_pass · IMAGE<br/>original · IMAGE<br/>low_pass · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `high_pass` | `IMAGE` | 图像批次 |
| 可选 | `original` | `IMAGE` | 图像批次 |
| 可选 | `low_pass` | `IMAGE` | 图像批次 |
| 输出 1 | `high_pass` | `IMAGE` | 图像批次 |
| 输出 2 | `original` | `IMAGE` | 图像批次 |
| 输出 3 | `low_pass` | `IMAGE` | 图像批次 |

<a name="node-24"></a>

### Frequency Separation Hard Light LAB

工作流标识 `Frequency Separation Hard Light LAB`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Frequency Separation Hard Light LAB"]
    B["high_pass · IMAGE<br/>original · IMAGE<br/>low_pass · IMAGE"] -->|可选| N
    N -->|输出| Z["high_pass · IMAGE<br/>original · IMAGE<br/>low_pass · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `high_pass` | `IMAGE` | 图像批次 |
| 可选 | `original` | `IMAGE` | 图像批次 |
| 可选 | `low_pass` | `IMAGE` | 图像批次 |
| 输出 1 | `high_pass` | `IMAGE` | 图像批次 |
| 输出 2 | `original` | `IMAGE` | 图像批次 |
| 输出 3 | `low_pass` | `IMAGE` | 图像批次 |

<a name="node-25"></a>

### Frequency Separation Linear Light

工作流标识 `Frequency Separation Linear Light`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Frequency Separation Linear Light"]
    B["high_pass · IMAGE<br/>original · IMAGE<br/>low_pass · IMAGE"] -->|可选| N
    N -->|输出| Z["high_pass · IMAGE<br/>original · IMAGE<br/>low_pass · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `high_pass` | `IMAGE` | 图像批次 |
| 可选 | `original` | `IMAGE` | 图像批次 |
| 可选 | `low_pass` | `IMAGE` | 图像批次 |
| 输出 1 | `high_pass` | `IMAGE` | 图像批次 |
| 输出 2 | `original` | `IMAGE` | 图像批次 |
| 输出 3 | `low_pass` | `IMAGE` | 图像批次 |

<a name="node-26"></a>

### Image Channels LAB

工作流标识 `Image Channels LAB`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Image Channels LAB"]
    B["RGB · IMAGE<br/>L · IMAGE<br/>A · IMAGE<br/>B · IMAGE"] -->|可选| N
    N -->|输出| Z["RGB · IMAGE<br/>L · IMAGE<br/>A · IMAGE<br/>B · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `RGB` | `IMAGE` | 图像批次 |
| 可选 | `L` | `IMAGE` | 图像批次 |
| 可选 | `A` | `IMAGE` | 图像批次 |
| 可选 | `B` | `IMAGE` | 图像批次 |
| 输出 1 | `RGB` | `IMAGE` | 图像批次 |
| 输出 2 | `L` | `IMAGE` | 图像批次 |
| 输出 3 | `A` | `IMAGE` | 图像批次 |
| 输出 4 | `B` | `IMAGE` | 图像批次 |

<a name="node-27"></a>

### Image Crop Location Exact

工作流标识 `Image Crop Location Exact`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Image Crop Location Exact"]
    A["image · IMAGE<br/>x · INT<br/>y · INT<br/>width · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>crop_data · CROP_DATA"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `x` | `INT` | 0 ～ 10000000 |
| 必填 | `y` | `INT` | 0 ～ 10000000 |
| 必填 | `width` | `INT` | 1 ～ 10000000 |
| 必填 | `height` | `INT` | 1 ～ 10000000 |
| 必填 | `edge` | `COMBO` | 下拉选项 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `crop_data` | `CROP_DATA` | — |

<a name="node-28"></a>

### Image Gaussian Blur

工作流标识 `Image Gaussian Blur`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Image Gaussian Blur"]
    A["images · IMAGE<br/>size · INT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `size` | `INT` | 整数 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-29"></a>

### Image Get Color Swatches

工作流标识 `Image Get Color Swatches`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Image Get Color Swatches"]
    A["image_color_swatches · IMAGE"] -->|必填| N
    N -->|输出| Z["color_swatches · COLOR_SWATCHES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_color_swatches` | `IMAGE` | 图像批次 |
| 输出 1 | `color_swatches` | `COLOR_SWATCHES` | — |

<a name="node-30"></a>

### Image Grain Add

工作流标识 `Image Grain Add`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Image Grain Add"]
    A["image · IMAGE<br/>weight · FLOAT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `weight` | `FLOAT` | -10000.0 ～ 10000.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
