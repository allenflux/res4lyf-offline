# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Latent Display State Info](#node-51) | `Latent Display State Info` | 1 / 0 | `STRING` |
| [Latent Extract State Info](#node-52) | `Latent Extract State Info` | 1 / 0 | `SIGMAS` · `INT` · `STRING` … |
| [Latent Get Channel Means](#node-53) | `Latent Get Channel Means` | 1 / 0 | `SIGMAS` |
| [Latent Match Channelwise](#node-54) | `Latent Match Channelwise` | 3 / 3 | `LATENT` |
| [Latent Normalize Channels](#node-55) | `Latent Normalize Channels` | 3 / 0 | `LATENT` |
| [Latent Replace State Info](#node-56) | `Latent Replace State Info` | 5 / 4 | `LATENT` |
| [Latent to Cuda](#node-57) | `Latent to Cuda` | 2 / 1 | `LATENT` |
| [Latent to RawX](#node-58) | `Latent to RawX` | 1 / 0 | `LATENT` |
| [Latent Transfer State Info](#node-59) | `Latent Transfer State Info` | 2 / 0 | `LATENT` |
| [Latent TrimVideo State Info](#node-60) | `Latent TrimVideo State Info` | 2 / 0 | `LATENT` |

<a name="node-51"></a>

### Latent Display State Info

Workflow ID `Latent Display State Info` · Menu `RES4LYF/latents`

![Latent Display State Info · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-52"></a>

### Latent Extract State Info

Workflow ID `Latent Extract State Info` · Menu `RES4LYF/latents`

![Latent Extract State Info · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Output 1 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 2 | `sigmas_remaining` | `SIGMAS` | Sigma schedule |
| Output 3 | `sigma_next` | `SIGMAS` | Sigma schedule |
| Output 4 | `end_step` | `INT` | Integer |
| Output 5 | `sampler_mode` | `STRING` | Text |
| Output 6 | `completed` | `BOOLEAN` | Boolean |

<a name="node-53"></a>

### Latent Get Channel Means

Workflow ID `Latent Get Channel Means` · Menu `RES4LYF/latents`

![Latent Get Channel Means · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Output 1 | `channel_means` | `SIGMAS` | Sigma schedule |

<a name="node-54"></a>

### Latent Match Channelwise

Workflow ID `Latent Match Channelwise` · Menu `RES4LYF/latents`

![Latent Match Channelwise · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `latent_target` | `LATENT` | Latent samples |
| Required | `latent_source` | `LATENT` | Latent samples |
| Optional | `mask_target` | `MASK` | Mask |
| Optional | `mask_source` | `MASK` | Mask |
| Optional | `extra_options` | `STRING` | Text |
| Output 1 | `latent_matched` | `LATENT` | Latent samples |

<a name="node-55"></a>

### Latent Normalize Channels

Workflow ID `Latent Normalize Channels` · Menu `RES4LYF/latents`

![Latent Normalize Channels · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `mode` | `COMBO` | `full` / `channels` |
| Required | `operation` | `COMBO` | `normalize` / `center` / `standardize` |
| Output 1 | `passthrough` | `LATENT` | Latent samples |

<a name="node-56"></a>

### Latent Replace State Info

Workflow ID `Latent Replace State Info` · Menu `RES4LYF/latents`

![Latent Replace State Info · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `replace_start_step` | `BOOLEAN` | Boolean |
| Required | `replace_end_step` | `BOOLEAN` | Boolean |
| Required | `replace_raw_x` | `BOOLEAN` | Boolean |
| Required | `replace_sigmas` | `BOOLEAN` | Boolean |
| Optional | `start_step` | `INT` | -10000 to 10000 |
| Optional | `end_step` | `INT` | -10000 to 10000 |
| Optional | `raw_x` | `LATENT` | Latent samples |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-57"></a>

### Latent to Cuda

Workflow ID `Latent to Cuda` · Menu `RES4LYF/latents`

![Latent to Cuda · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `to_cuda` | `BOOLEAN` | Boolean |
| Optional | `full_latent` | `BOOLEAN` | Boolean |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-58"></a>

### Latent to RawX

Workflow ID `Latent to RawX` · Menu `RES4LYF/latents`

![Latent to RawX · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Output 1 | `latent_raw_x` | `LATENT` | Latent samples |

<a name="node-59"></a>

### Latent Transfer State Info

Workflow ID `Latent Transfer State Info` · Menu `RES4LYF/latents`

![Latent Transfer State Info · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_to` | `LATENT` | Latent samples |
| Required | `latent_from` | `LATENT` | Latent samples |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-60"></a>

### Latent TrimVideo State Info

Workflow ID `Latent TrimVideo State Info` · Menu `RES4LYF/latents`

![Latent TrimVideo State Info · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Required | `trim_amount` | `INT` | 0 to 99999 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
