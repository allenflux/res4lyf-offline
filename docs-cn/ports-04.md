# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Median Blur](#node-31) | `Image Median Blur` | 2 / 0 | `IMAGE` |
| [Image Pair Split](#node-32) | `Image Pair Split` | 1 / 0 | `IMAGE` |
| [Image Repeat Tile To Size](#node-33) | `Image Repeat Tile To Size` | 4 / 0 | `IMAGE` |
| [Image Sharpen FS](#node-34) | `Image Sharpen FS` | 4 / 0 | `IMAGE` |
| [Masks From Color Swatches](#node-35) | `Masks From Color Swatches` | 2 / 0 | `MASK` |
| [Masks From Colors](#node-36) | `Masks From Colors` | 2 / 0 | `MASK` |
| [SetImageSize](#node-37) | `SetImageSize` | 2 / 0 | `INT` |
| [SetImageSizeWithScale](#node-38) | `SetImageSizeWithScale` | 3 / 0 | `INT` |
| [EmptyLatentImage64](#node-39) | `EmptyLatentImage64` | 3 / 0 | `LATENT` |
| [EmptyLatentImageCustom](#node-40) | `EmptyLatentImageCustom` | 7 / 0 | `LATENT` |

<a name="node-31"></a>

### Image Median Blur

工作流标识 `Image Median Blur`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Image Median Blur"]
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

<a name="node-32"></a>

### Image Pair Split

工作流标识 `Image Pair Split`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Image Pair Split"]
    A["img_pair · IMAGE"] -->|必填| N
    N -->|输出| Z["img_0 · IMAGE<br/>img_1 · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `img_pair` | `IMAGE` | 图像批次 |
| 输出 1 | `img_0` | `IMAGE` | 图像批次 |
| 输出 2 | `img_1` | `IMAGE` | 图像批次 |

<a name="node-33"></a>

### Image Repeat Tile To Size

工作流标识 `Image Repeat Tile To Size`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Image Repeat Tile To Size"]
    A["image · IMAGE<br/>width · INT<br/>height · INT<br/>crop · BOOLEAN"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `width` | `INT` | 1 ～ 1048576 |
| 必填 | `height` | `INT` | 1 ～ 1048576 |
| 必填 | `crop` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-34"></a>

### Image Sharpen FS

工作流标识 `Image Sharpen FS`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Image Sharpen FS"]
    A["images · IMAGE<br/>method · COMBO<br/>type · COMBO<br/>intensity · INT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `method` | `COMBO` | `hard` / `linear` |
| 必填 | `type` | `COMBO` | 下拉选项 |
| 必填 | `intensity` | `INT` | 整数 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-35"></a>

### Masks From Color Swatches

工作流标识 `Masks From Color Swatches`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Masks From Color Swatches"]
    A["image_color_mask · IMAGE<br/>color_swatches · COLOR_SWATCHES"] -->|必填| N
    N -->|输出| Z["masks · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_color_mask` | `IMAGE` | 图像批次 |
| 必填 | `color_swatches` | `COLOR_SWATCHES` | — |
| 输出 1 | `masks` | `MASK` | 遮罩 |

<a name="node-36"></a>

### Masks From Colors

工作流标识 `Masks From Colors`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["Masks From Colors"]
    A["image_color_swatches · IMAGE<br/>image_color_mask · IMAGE"] -->|必填| N
    N -->|输出| Z["masks · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_color_swatches` | `IMAGE` | 图像批次 |
| 必填 | `image_color_mask` | `IMAGE` | 图像批次 |
| 输出 1 | `masks` | `MASK` | 遮罩 |

<a name="node-37"></a>

### SetImageSize

工作流标识 `SetImageSize`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["SetImageSize"]
    A["width · INT<br/>height · INT"] -->|必填| N
    N -->|输出| Z["width · INT<br/>height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 1 ～ 10000 |
| 必填 | `height` | `INT` | 1 ～ 10000 |
| 输出 1 | `width` | `INT` | 整数 |
| 输出 2 | `height` | `INT` | 整数 |

<a name="node-38"></a>

### SetImageSizeWithScale

工作流标识 `SetImageSizeWithScale`　·　菜单 `RES4LYF/images`

```mermaid
flowchart LR
    N["SetImageSizeWithScale"]
    A["width · INT<br/>height · INT<br/>scale_by · FLOAT"] -->|必填| N
    N -->|输出| Z["width · INT<br/>height · INT<br/>width_scaled · INT<br/>height_scaled · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 1 ～ 10000 |
| 必填 | `height` | `INT` | 1 ～ 10000 |
| 必填 | `scale_by` | `FLOAT` | 0.0 ～ 10000 |
| 输出 1 | `width` | `INT` | 整数 |
| 输出 2 | `height` | `INT` | 整数 |
| 输出 3 | `width_scaled` | `INT` | 整数 |
| 输出 4 | `height_scaled` | `INT` | 整数 |

<a name="node-39"></a>

### EmptyLatentImage64

工作流标识 `EmptyLatentImage64`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["EmptyLatentImage64"]
    A["width · INT<br/>height · INT<br/>batch_size · INT"] -->|必填| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 16 ～ 16384 |
| 必填 | `height` | `INT` | 16 ～ 16384 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-40"></a>

### EmptyLatentImageCustom

工作流标识 `EmptyLatentImageCustom`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["EmptyLatentImageCustom"]
    A["width · INT<br/>height · INT<br/>batch_size · INT<br/>channels · COMBO<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 1 ～ 16384 |
| 必填 | `height` | `INT` | 1 ～ 16384 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `channels` | `COMBO` | 下拉选项 |
| 必填 | `mode` | `COMBO` | `sdxl` / `cascade_b` / `cascade_c` / `exact` |
| 必填 | `compression` | `INT` | 4 ～ 128 |
| 必填 | `precision` | `COMBO` | `fp16` / `fp32` / `fp64` |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
