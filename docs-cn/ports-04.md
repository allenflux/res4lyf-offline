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

![Image Median Blur · 接线图](art/node-031.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `size` | `INT` | 整数 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-32"></a>

### Image Pair Split

工作流标识 `Image Pair Split`　·　菜单 `RES4LYF/images`

![Image Pair Split · 接线图](art/node-032.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `img_pair` | `IMAGE` | 图像批次 |
| 输出 1 | `img_0` | `IMAGE` | 图像批次 |
| 输出 2 | `img_1` | `IMAGE` | 图像批次 |

<a name="node-33"></a>

### Image Repeat Tile To Size

工作流标识 `Image Repeat Tile To Size`　·　菜单 `RES4LYF/images`

![Image Repeat Tile To Size · 接线图](art/node-033.svg)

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

![Image Sharpen FS · 接线图](art/node-034.svg)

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

![Masks From Color Swatches · 接线图](art/node-035.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_color_mask` | `IMAGE` | 图像批次 |
| 必填 | `color_swatches` | `COLOR_SWATCHES` | — |
| 输出 1 | `masks` | `MASK` | 遮罩 |

<a name="node-36"></a>

### Masks From Colors

工作流标识 `Masks From Colors`　·　菜单 `RES4LYF/images`

![Masks From Colors · 接线图](art/node-036.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_color_swatches` | `IMAGE` | 图像批次 |
| 必填 | `image_color_mask` | `IMAGE` | 图像批次 |
| 输出 1 | `masks` | `MASK` | 遮罩 |

<a name="node-37"></a>

### SetImageSize

工作流标识 `SetImageSize`　·　菜单 `RES4LYF/images`

![SetImageSize · 接线图](art/node-037.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 1 ～ 10000 |
| 必填 | `height` | `INT` | 1 ～ 10000 |
| 输出 1 | `width` | `INT` | 整数 |
| 输出 2 | `height` | `INT` | 整数 |

<a name="node-38"></a>

### SetImageSizeWithScale

工作流标识 `SetImageSizeWithScale`　·　菜单 `RES4LYF/images`

![SetImageSizeWithScale · 接线图](art/node-038.svg)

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

![EmptyLatentImage64 · 接线图](art/node-039.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 16 ～ 16384 |
| 必填 | `height` | `INT` | 16 ～ 16384 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-40"></a>

### EmptyLatentImageCustom

工作流标识 `EmptyLatentImageCustom`　·　菜单 `RES4LYF/latents`

![EmptyLatentImageCustom · 接线图](art/node-040.svg)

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
