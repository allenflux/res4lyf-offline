# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Frame Select Latent` · Menu `RES4LYF/latents`

![Frame Select Latent · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `IMAGE` | Image batch |
| Required | `select` | `INT` | 0 to 10000 |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-42"></a>

### Frame Select Latent Raw

Workflow ID `Frame Select Latent Raw` · Menu `RES4LYF/latents`

![Frame Select Latent Raw · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `IMAGE` | Image batch |
| Required | `select` | `INT` | 0 to 10000 |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-43"></a>

### Frames Concat Latent

Workflow ID `Frames Concat Latent` · Menu `RES4LYF/latents`

![Frames Concat Latent · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames_0` | `LATENT` | Latent samples |
| Required | `frames_1` | `LATENT` | Latent samples |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-44"></a>

### Frames Concat Latent Raw

Workflow ID `Frames Concat Latent Raw` · Menu `RES4LYF/latents`

![Frames Concat Latent Raw · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames_0` | `LATENT` | Latent samples |
| Required | `frames_1` | `LATENT` | Latent samples |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-45"></a>

### Frames Slice Latent

Workflow ID `Frames Slice Latent` · Menu `RES4LYF/latents`

![Frames Slice Latent · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `LATENT` | Latent samples |
| Required | `start` | `INT` | 0 to 10000 |
| Required | `stop` | `INT` | 1 to 10000 |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-46"></a>

### Frames Slice Latent Raw

Workflow ID `Frames Slice Latent Raw` · Menu `RES4LYF/latents`

![Frames Slice Latent Raw · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `LATENT` | Latent samples |
| Required | `start` | `INT` | 0 to 10000 |
| Required | `stop` | `INT` | 1 to 10000 |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-47"></a>

### Latent Batcher

Workflow ID `Latent Batcher` · Menu `RES4LYF/latents`

![Latent Batcher · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `batch_size` | `INT` | -10000 to 10000 |
| Output 1 | `latent_batch` | `LATENT` | Latent samples |

<a name="node-48"></a>

### Latent Channels From To

Workflow ID `Latent Channels From To` · Menu `RES4LYF/latents`

![Latent Channels From To · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_to` | `LATENT` | Latent samples |
| Required | `latent_from` | `LATENT` | Latent samples |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-49"></a>

### Latent Clear State Info

Workflow ID `Latent Clear State Info` · Menu `RES4LYF/latents`

![Latent Clear State Info · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-50"></a>

### Latent CropGuides State Info

Workflow ID `Latent CropGuides State Info` · Menu `RES4LYF/latents`

![Latent CropGuides State Info · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Output 1 | `latent` | `LATENT` | Latent samples |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `negative` | `CONDITIONING` | Conditioning |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
