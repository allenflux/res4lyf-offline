# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `Frames Concat Masks`　·　菜单 `RES4LYF/masks`

![Frames Concat Masks · 接线图](art/node-091.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames_0` | `MASK` | 遮罩 |
| 必填 | `frames_1` | `MASK` | 遮罩 |
| 可选 | `frames_2` | `MASK` | 遮罩 |
| 可选 | `frames_3` | `MASK` | 遮罩 |
| 可选 | `frames_4` | `MASK` | 遮罩 |
| 可选 | `frames_5` | `MASK` | 遮罩 |
| 可选 | `frames_6` | `MASK` | 遮罩 |
| 可选 | `frames_7` | `MASK` | 遮罩 |
| 可选 | `frames_8` | `MASK` | 遮罩 |
| 可选 | `frames_9` | `MASK` | 遮罩 |
| 输出 1 | `temporal_mask` | `MASK` | 遮罩 |

<a name="node-92"></a>

### Frames Latent ReverseOrder

工作流标识 `Frames Latent ReverseOrder`　·　菜单 `RES4LYF/masks`

![Frames Latent ReverseOrder · 接线图](art/node-092.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `LATENT` | 潜空间样本 |
| 输出 1 | `frames_reversed` | `LATENT` | 潜空间样本 |

<a name="node-93"></a>

### Frames Masks Uninterpolate

工作流标识 `Frames Masks Uninterpolate`　·　菜单 `RES4LYF/masks`

![Frames Masks Uninterpolate · 接线图](art/node-093.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `raw_temporal_mask` | `MASK` | 遮罩 |
| 必填 | `frame_chunk_size` | `INT` | 1 ～ 10000 |
| 输出 1 | `temporal_mask` | `MASK` | 遮罩 |

<a name="node-94"></a>

### Frames Masks ZeroOut

工作流标识 `Frames Masks ZeroOut`　·　菜单 `RES4LYF/masks`

![Frames Masks ZeroOut · 接线图](art/node-094.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `temporal_mask` | `MASK` | 遮罩 |
| 必填 | `zero_out_frame` | `INT` | 0 ～ 10000 |
| 输出 1 | `temporal_mask` | `MASK` | 遮罩 |

<a name="node-95"></a>

### MaskEdge

工作流标识 `MaskEdge`　·　菜单 `RES4LYF/masks`

![MaskEdge · 接线图](art/node-095.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dilation` | `INT` | -10000 ～ 10000 |
| 必填 | `mode` | `COMBO` | `percent` / `absolute` |
| 必填 | `internal` | `FLOAT` | -1.0 ～ 10000.0 |
| 必填 | `external` | `FLOAT` | -1.0 ～ 10000.0 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `edge_mask` | `MASK` | 遮罩 |

<a name="node-96"></a>

### MaskFloatToBoolean

工作流标识 `MaskFloatToBoolean`　·　菜单 `RES4LYF/masks`

![MaskFloatToBoolean · 接线图](art/node-096.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `binary_mask` | `MASK` | 遮罩 |

<a name="node-97"></a>

### Masks Unpack 16

工作流标识 `Masks Unpack 16`　·　菜单 `RES4LYF/masks`

![Masks Unpack 16 · 接线图](art/node-097.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `masks` | `MASK` | 遮罩 |
| 输出 2 | `masks` | `MASK` | 遮罩 |
| 输出 3 | `masks` | `MASK` | 遮罩 |
| 输出 4 | `masks` | `MASK` | 遮罩 |
| 输出 5 | `masks` | `MASK` | 遮罩 |
| 输出 6 | `masks` | `MASK` | 遮罩 |
| 输出 7 | `masks` | `MASK` | 遮罩 |
| 输出 8 | `masks` | `MASK` | 遮罩 |
| 输出 9 | `masks` | `MASK` | 遮罩 |
| 输出 10 | `masks` | `MASK` | 遮罩 |
| 输出 11 | `masks` | `MASK` | 遮罩 |
| 输出 12 | `masks` | `MASK` | 遮罩 |
| 输出 13 | `masks` | `MASK` | 遮罩 |
| 输出 14 | `masks` | `MASK` | 遮罩 |
| 输出 15 | `masks` | `MASK` | 遮罩 |
| 输出 16 | `masks` | `MASK` | 遮罩 |

<a name="node-98"></a>

### Masks Unpack 4

工作流标识 `Masks Unpack 4`　·　菜单 `RES4LYF/masks`

![Masks Unpack 4 · 接线图](art/node-098.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `masks` | `MASK` | 遮罩 |
| 输出 2 | `masks` | `MASK` | 遮罩 |
| 输出 3 | `masks` | `MASK` | 遮罩 |
| 输出 4 | `masks` | `MASK` | 遮罩 |

<a name="node-99"></a>

### Masks Unpack 8

工作流标识 `Masks Unpack 8`　·　菜单 `RES4LYF/masks`

![Masks Unpack 8 · 接线图](art/node-099.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `masks` | `MASK` | 遮罩 |
| 输出 2 | `masks` | `MASK` | 遮罩 |
| 输出 3 | `masks` | `MASK` | 遮罩 |
| 输出 4 | `masks` | `MASK` | 遮罩 |
| 输出 5 | `masks` | `MASK` | 遮罩 |
| 输出 6 | `masks` | `MASK` | 遮罩 |
| 输出 7 | `masks` | `MASK` | 遮罩 |
| 输出 8 | `masks` | `MASK` | 遮罩 |

<a name="node-100"></a>

### MaskToggle

工作流标识 `MaskToggle`　·　菜单 `RES4LYF/masks`

![MaskToggle · 接线图](art/node-100.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)
