# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Frames Concat` · Menu `RES4LYF/images`

![Frames Concat · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames_0` | `IMAGE` | Image batch |
| Required | `frames_1` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-22"></a>

### Frames Slice

Workflow ID `Frames Slice` · Menu `RES4LYF/images`

![Frames Slice · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `IMAGE` | Image batch |
| Required | `start` | `INT` | 0 to 10000 |
| Required | `stop` | `INT` | 1 to 10000 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-23"></a>

### Frequency Separation Hard Light

Workflow ID `Frequency Separation Hard Light` · Menu `RES4LYF/images`

![Frequency Separation Hard Light · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `high_pass` | `IMAGE` | Image batch |
| Optional | `original` | `IMAGE` | Image batch |
| Optional | `low_pass` | `IMAGE` | Image batch |
| Output 1 | `high_pass` | `IMAGE` | Image batch |
| Output 2 | `original` | `IMAGE` | Image batch |
| Output 3 | `low_pass` | `IMAGE` | Image batch |

<a name="node-24"></a>

### Frequency Separation Hard Light LAB

Workflow ID `Frequency Separation Hard Light LAB` · Menu `RES4LYF/images`

![Frequency Separation Hard Light LAB · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `high_pass` | `IMAGE` | Image batch |
| Optional | `original` | `IMAGE` | Image batch |
| Optional | `low_pass` | `IMAGE` | Image batch |
| Output 1 | `high_pass` | `IMAGE` | Image batch |
| Output 2 | `original` | `IMAGE` | Image batch |
| Output 3 | `low_pass` | `IMAGE` | Image batch |

<a name="node-25"></a>

### Frequency Separation Linear Light

Workflow ID `Frequency Separation Linear Light` · Menu `RES4LYF/images`

![Frequency Separation Linear Light · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `high_pass` | `IMAGE` | Image batch |
| Optional | `original` | `IMAGE` | Image batch |
| Optional | `low_pass` | `IMAGE` | Image batch |
| Output 1 | `high_pass` | `IMAGE` | Image batch |
| Output 2 | `original` | `IMAGE` | Image batch |
| Output 3 | `low_pass` | `IMAGE` | Image batch |

<a name="node-26"></a>

### Image Channels LAB

Workflow ID `Image Channels LAB` · Menu `RES4LYF/images`

![Image Channels LAB · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `RGB` | `IMAGE` | Image batch |
| Optional | `L` | `IMAGE` | Image batch |
| Optional | `A` | `IMAGE` | Image batch |
| Optional | `B` | `IMAGE` | Image batch |
| Output 1 | `RGB` | `IMAGE` | Image batch |
| Output 2 | `L` | `IMAGE` | Image batch |
| Output 3 | `A` | `IMAGE` | Image batch |
| Output 4 | `B` | `IMAGE` | Image batch |

<a name="node-27"></a>

### Image Crop Location Exact

Workflow ID `Image Crop Location Exact` · Menu `RES4LYF/images`

![Image Crop Location Exact · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `x` | `INT` | 0 to 10000000 |
| Required | `y` | `INT` | 0 to 10000000 |
| Required | `width` | `INT` | 1 to 10000000 |
| Required | `height` | `INT` | 1 to 10000000 |
| Required | `edge` | `COMBO` | Dropdown |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `crop_data` | `CROP_DATA` | — |

<a name="node-28"></a>

### Image Gaussian Blur

Workflow ID `Image Gaussian Blur` · Menu `RES4LYF/images`

![Image Gaussian Blur · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `size` | `INT` | Integer |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-29"></a>

### Image Get Color Swatches

Workflow ID `Image Get Color Swatches` · Menu `RES4LYF/images`

![Image Get Color Swatches · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_color_swatches` | `IMAGE` | Image batch |
| Output 1 | `color_swatches` | `COLOR_SWATCHES` | — |

<a name="node-30"></a>

### Image Grain Add

Workflow ID `Image Grain Add` · Menu `RES4LYF/images`

![Image Grain Add · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `weight` | `FLOAT` | -10000.0 to 10000.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
