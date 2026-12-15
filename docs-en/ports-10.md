# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Frames Concat Masks](#node-91) | `Frames Concat Masks` | 2 / 8 | `MASK` |
| [Frames Latent ReverseOrder](#node-92) | `Frames Latent ReverseOrder` | 1 / 0 | `LATENT` |
| [Frames Masks Uninterpolate](#node-93) | `Frames Masks Uninterpolate` | 2 / 0 | `MASK` |
| [Frames Masks ZeroOut](#node-94) | `Frames Masks ZeroOut` | 2 / 0 | `MASK` |
| [MaskEdge](#node-95) | `MaskEdge` | 5 / 0 | `MASK` |
| [MaskFloatToBoolean](#node-96) | `MaskFloatToBoolean` | 1 / 0 | `MASK` |
| [Masks Unpack 16](#node-97) | `Masks Unpack 16` | 1 / 0 | `MASK` |
| [Masks Unpack 4](#node-98) | `Masks Unpack 4` | 1 / 0 | `MASK` |
| [Masks Unpack 8](#node-99) | `Masks Unpack 8` | 1 / 0 | `MASK` |
| [MaskToggle](#node-100) | `MaskToggle` | 2 / 0 | `MASK` |

<a name="node-91"></a>

### Frames Concat Masks

Workflow ID `Frames Concat Masks` · Menu `RES4LYF/masks`

![Frames Concat Masks · wiring diagram](../docs-cn/art/node-091.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames_0` | `MASK` | Mask |
| Required | `frames_1` | `MASK` | Mask |
| Optional | `frames_2` | `MASK` | Mask |
| Optional | `frames_3` | `MASK` | Mask |
| Optional | `frames_4` | `MASK` | Mask |
| Optional | `frames_5` | `MASK` | Mask |
| Optional | `frames_6` | `MASK` | Mask |
| Optional | `frames_7` | `MASK` | Mask |
| Optional | `frames_8` | `MASK` | Mask |
| Optional | `frames_9` | `MASK` | Mask |
| Output 1 | `temporal_mask` | `MASK` | Mask |

<a name="node-92"></a>

### Frames Latent ReverseOrder

Workflow ID `Frames Latent ReverseOrder` · Menu `RES4LYF/masks`

![Frames Latent ReverseOrder · wiring diagram](../docs-cn/art/node-092.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `LATENT` | Latent samples |
| Output 1 | `frames_reversed` | `LATENT` | Latent samples |

<a name="node-93"></a>

### Frames Masks Uninterpolate

Workflow ID `Frames Masks Uninterpolate` · Menu `RES4LYF/masks`

![Frames Masks Uninterpolate · wiring diagram](../docs-cn/art/node-093.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `raw_temporal_mask` | `MASK` | Mask |
| Required | `frame_chunk_size` | `INT` | 1 to 10000 |
| Output 1 | `temporal_mask` | `MASK` | Mask |

<a name="node-94"></a>

### Frames Masks ZeroOut

Workflow ID `Frames Masks ZeroOut` · Menu `RES4LYF/masks`

![Frames Masks ZeroOut · wiring diagram](../docs-cn/art/node-094.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `temporal_mask` | `MASK` | Mask |
| Required | `zero_out_frame` | `INT` | 0 to 10000 |
| Output 1 | `temporal_mask` | `MASK` | Mask |

<a name="node-95"></a>

### MaskEdge

Workflow ID `MaskEdge` · Menu `RES4LYF/masks`

![MaskEdge · wiring diagram](../docs-cn/art/node-095.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dilation` | `INT` | -10000 to 10000 |
| Required | `mode` | `COMBO` | `percent` / `absolute` |
| Required | `internal` | `FLOAT` | -1.0 to 10000.0 |
| Required | `external` | `FLOAT` | -1.0 to 10000.0 |
| Required | `mask` | `MASK` | Mask |
| Output 1 | `edge_mask` | `MASK` | Mask |

<a name="node-96"></a>

### MaskFloatToBoolean

Workflow ID `MaskFloatToBoolean` · Menu `RES4LYF/masks`

![MaskFloatToBoolean · wiring diagram](../docs-cn/art/node-096.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Output 1 | `binary_mask` | `MASK` | Mask |

<a name="node-97"></a>

### Masks Unpack 16

Workflow ID `Masks Unpack 16` · Menu `RES4LYF/masks`

![Masks Unpack 16 · wiring diagram](../docs-cn/art/node-097.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Output 1 | `masks` | `MASK` | Mask |
| Output 2 | `masks` | `MASK` | Mask |
| Output 3 | `masks` | `MASK` | Mask |
| Output 4 | `masks` | `MASK` | Mask |
| Output 5 | `masks` | `MASK` | Mask |
| Output 6 | `masks` | `MASK` | Mask |
| Output 7 | `masks` | `MASK` | Mask |
| Output 8 | `masks` | `MASK` | Mask |
| Output 9 | `masks` | `MASK` | Mask |
| Output 10 | `masks` | `MASK` | Mask |
| Output 11 | `masks` | `MASK` | Mask |
| Output 12 | `masks` | `MASK` | Mask |
| Output 13 | `masks` | `MASK` | Mask |
| Output 14 | `masks` | `MASK` | Mask |
| Output 15 | `masks` | `MASK` | Mask |
| Output 16 | `masks` | `MASK` | Mask |

<a name="node-98"></a>

### Masks Unpack 4

Workflow ID `Masks Unpack 4` · Menu `RES4LYF/masks`

![Masks Unpack 4 · wiring diagram](../docs-cn/art/node-098.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Output 1 | `masks` | `MASK` | Mask |
| Output 2 | `masks` | `MASK` | Mask |
| Output 3 | `masks` | `MASK` | Mask |
| Output 4 | `masks` | `MASK` | Mask |

<a name="node-99"></a>

### Masks Unpack 8

Workflow ID `Masks Unpack 8` · Menu `RES4LYF/masks`

![Masks Unpack 8 · wiring diagram](../docs-cn/art/node-099.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Output 1 | `masks` | `MASK` | Mask |
| Output 2 | `masks` | `MASK` | Mask |
| Output 3 | `masks` | `MASK` | Mask |
| Output 4 | `masks` | `MASK` | Mask |
| Output 5 | `masks` | `MASK` | Mask |
| Output 6 | `masks` | `MASK` | Mask |
| Output 7 | `masks` | `MASK` | Mask |
| Output 8 | `masks` | `MASK` | Mask |

<a name="node-100"></a>

### MaskToggle

Workflow ID `MaskToggle` · Menu `RES4LYF/masks`

![MaskToggle · wiring diagram](../docs-cn/art/node-100.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enable` | `BOOLEAN` | Boolean |
| Required | `mask` | `MASK` | Mask |
| Output 1 | `mask` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)
