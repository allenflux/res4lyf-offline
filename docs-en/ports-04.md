# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Image Median Blur` · Menu `RES4LYF/images`

![Image Median Blur · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `size` | `INT` | Integer |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-32"></a>

### Image Pair Split

Workflow ID `Image Pair Split` · Menu `RES4LYF/images`

![Image Pair Split · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `img_pair` | `IMAGE` | Image batch |
| Output 1 | `img_0` | `IMAGE` | Image batch |
| Output 2 | `img_1` | `IMAGE` | Image batch |

<a name="node-33"></a>

### Image Repeat Tile To Size

Workflow ID `Image Repeat Tile To Size` · Menu `RES4LYF/images`

![Image Repeat Tile To Size · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `width` | `INT` | 1 to 1048576 |
| Required | `height` | `INT` | 1 to 1048576 |
| Required | `crop` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-34"></a>

### Image Sharpen FS

Workflow ID `Image Sharpen FS` · Menu `RES4LYF/images`

![Image Sharpen FS · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `method` | `COMBO` | `hard` / `linear` |
| Required | `type` | `COMBO` | Dropdown |
| Required | `intensity` | `INT` | Integer |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-35"></a>

### Masks From Color Swatches

Workflow ID `Masks From Color Swatches` · Menu `RES4LYF/images`

![Masks From Color Swatches · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_color_mask` | `IMAGE` | Image batch |
| Required | `color_swatches` | `COLOR_SWATCHES` | — |
| Output 1 | `masks` | `MASK` | Mask |

<a name="node-36"></a>

### Masks From Colors

Workflow ID `Masks From Colors` · Menu `RES4LYF/images`

![Masks From Colors · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_color_swatches` | `IMAGE` | Image batch |
| Required | `image_color_mask` | `IMAGE` | Image batch |
| Output 1 | `masks` | `MASK` | Mask |

<a name="node-37"></a>

### SetImageSize

Workflow ID `SetImageSize` · Menu `RES4LYF/images`

![SetImageSize · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 1 to 10000 |
| Required | `height` | `INT` | 1 to 10000 |
| Output 1 | `width` | `INT` | Integer |
| Output 2 | `height` | `INT` | Integer |

<a name="node-38"></a>

### SetImageSizeWithScale

Workflow ID `SetImageSizeWithScale` · Menu `RES4LYF/images`

![SetImageSizeWithScale · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 1 to 10000 |
| Required | `height` | `INT` | 1 to 10000 |
| Required | `scale_by` | `FLOAT` | 0.0 to 10000 |
| Output 1 | `width` | `INT` | Integer |
| Output 2 | `height` | `INT` | Integer |
| Output 3 | `width_scaled` | `INT` | Integer |
| Output 4 | `height_scaled` | `INT` | Integer |

<a name="node-39"></a>

### EmptyLatentImage64

Workflow ID `EmptyLatentImage64` · Menu `RES4LYF/latents`

![EmptyLatentImage64 · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 16 to 16384 |
| Required | `height` | `INT` | 16 to 16384 |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-40"></a>

### EmptyLatentImageCustom

Workflow ID `EmptyLatentImageCustom` · Menu `RES4LYF/latents`

![EmptyLatentImageCustom · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 1 to 16384 |
| Required | `height` | `INT` | 1 to 16384 |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `channels` | `COMBO` | Dropdown |
| Required | `mode` | `COMBO` | `sdxl` / `cascade_b` / `cascade_c` / `exact` |
| Required | `compression` | `INT` | 4 to 128 |
| Required | `precision` | `COMBO` | `fp16` / `fp32` / `fp64` |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
