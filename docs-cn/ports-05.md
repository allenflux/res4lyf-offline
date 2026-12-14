# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Frame Select Latent](#node-41) | `Frame Select Latent` | 2 / 0 | `LATENT` |
| [Frame Select Latent Raw](#node-42) | `Frame Select Latent Raw` | 2 / 0 | `LATENT` |
| [Frames Concat Latent](#node-43) | `Frames Concat Latent` | 2 / 0 | `LATENT` |
| [Frames Concat Latent Raw](#node-44) | `Frames Concat Latent Raw` | 2 / 0 | `LATENT` |
| [Frames Slice Latent](#node-45) | `Frames Slice Latent` | 3 / 0 | `LATENT` |
| [Frames Slice Latent Raw](#node-46) | `Frames Slice Latent Raw` | 3 / 0 | `LATENT` |
| [Latent Batcher](#node-47) | `Latent Batcher` | 2 / 0 | `LATENT` |
| [Latent Channels From To](#node-48) | `Latent Channels From To` | 2 / 0 | `LATENT` |
| [Latent Clear State Info](#node-49) | `Latent Clear State Info` | 1 / 0 | `LATENT` |
| [Latent CropGuides State Info](#node-50) | `Latent CropGuides State Info` | 1 / 2 | `LATENT` · `CONDITIONING` |

<a name="node-41"></a>

### Frame Select Latent

工作流标识 `Frame Select Latent`　·　菜单 `RES4LYF/latents`

![Frame Select Latent · 接线图](art/node-041.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `select` | `INT` | 0 ～ 10000 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-42"></a>

### Frame Select Latent Raw

工作流标识 `Frame Select Latent Raw`　·　菜单 `RES4LYF/latents`

![Frame Select Latent Raw · 接线图](art/node-042.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `select` | `INT` | 0 ～ 10000 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-43"></a>

### Frames Concat Latent

工作流标识 `Frames Concat Latent`　·　菜单 `RES4LYF/latents`

![Frames Concat Latent · 接线图](art/node-043.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames_0` | `LATENT` | 潜空间样本 |
| 必填 | `frames_1` | `LATENT` | 潜空间样本 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-44"></a>

### Frames Concat Latent Raw

工作流标识 `Frames Concat Latent Raw`　·　菜单 `RES4LYF/latents`

![Frames Concat Latent Raw · 接线图](art/node-044.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames_0` | `LATENT` | 潜空间样本 |
| 必填 | `frames_1` | `LATENT` | 潜空间样本 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-45"></a>

### Frames Slice Latent

工作流标识 `Frames Slice Latent`　·　菜单 `RES4LYF/latents`

![Frames Slice Latent · 接线图](art/node-045.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `LATENT` | 潜空间样本 |
| 必填 | `start` | `INT` | 0 ～ 10000 |
| 必填 | `stop` | `INT` | 1 ～ 10000 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-46"></a>

### Frames Slice Latent Raw

工作流标识 `Frames Slice Latent Raw`　·　菜单 `RES4LYF/latents`

![Frames Slice Latent Raw · 接线图](art/node-046.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `LATENT` | 潜空间样本 |
| 必填 | `start` | `INT` | 0 ～ 10000 |
| 必填 | `stop` | `INT` | 1 ～ 10000 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-47"></a>

### Latent Batcher

工作流标识 `Latent Batcher`　·　菜单 `RES4LYF/latents`

![Latent Batcher · 接线图](art/node-047.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `batch_size` | `INT` | -10000 ～ 10000 |
| 输出 1 | `latent_batch` | `LATENT` | 潜空间样本 |

<a name="node-48"></a>

### Latent Channels From To

工作流标识 `Latent Channels From To`　·　菜单 `RES4LYF/latents`

![Latent Channels From To · 接线图](art/node-048.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_to` | `LATENT` | 潜空间样本 |
| 必填 | `latent_from` | `LATENT` | 潜空间样本 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-49"></a>

### Latent Clear State Info

工作流标识 `Latent Clear State Info`　·　菜单 `RES4LYF/latents`

![Latent Clear State Info · 接线图](art/node-049.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-50"></a>

### Latent CropGuides State Info

工作流标识 `Latent CropGuides State Info`　·　菜单 `RES4LYF/latents`

![Latent CropGuides State Info · 接线图](art/node-050.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `negative` | `CONDITIONING` | 条件数据 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
