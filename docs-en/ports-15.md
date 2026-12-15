# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Set Precision](#node-141) | `Set Precision` | 3 / 0 | `LATENT` |
| [Set Precision Advanced](#node-142) | `Set Precision Advanced` | 3 / 0 | `LATENT` |
| [Set Precision Universal](#node-143) | `Set Precision Universal` | 2 / 4 | `CONDITIONING` · `SIGMAS` · `LATENT` |
| [Sigmas Recast](#node-144) | `Sigmas Recast` | 3 / 0 | `SIGMAS` |
| [ClownGuide](#node-145) | `ClownGuide_Beta` | 9 / 3 | `GUIDES` |
| [ClownGuide AdaIN (HiDream)](#node-146) | `ClownGuide_AdaIN_MMDiT_Beta` | 9 / 4 | `GUIDES` |
| [ClownGuide AttnInj (HiDream)](#node-147) | `ClownGuide_AttnInj_MMDiT_Beta` | 21 / 4 | `GUIDES` |
| [ClownGuide Mean](#node-148) | `ClownGuide_Mean_Beta` | 6 / 4 | `GUIDES` |
| [ClownGuide SelfRefine](#node-149) | `ClownGuide_SelfRefine` | 11 / 2 | `GUIDES` |
| [ClownGuide Style](#node-150) | `ClownGuide_Style_Beta` | 8 / 4 | `GUIDES` |

<a name="node-141"></a>

### Set Precision

Workflow ID `Set Precision` · Menu `RES4LYF/precision`

![Set Precision · wiring diagram](../docs-cn/art/node-141.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `precision` | `COMBO` | `16` / `32` / `64` |
| Required | `set_default` | `BOOLEAN` | Boolean |
| Output 1 | `passthrough` | `LATENT` | Latent samples |

<a name="node-142"></a>

### Set Precision Advanced

Workflow ID `Set Precision Advanced` · Menu `RES4LYF/precision`

![Set Precision Advanced · wiring diagram](../docs-cn/art/node-142.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `global_precision` | `COMBO` | Dropdown |
| Required | `shark_precision` | `COMBO` | Dropdown |
| Output 1 | `passthrough` | `LATENT` | Latent samples |
| Output 2 | `latent_cast_to_global` | `LATENT` | Latent samples |
| Output 3 | `latent_16` | `LATENT` | Latent samples |
| Output 4 | `latent_32` | `LATENT` | Latent samples |
| Output 5 | `latent_64` | `LATENT` | Latent samples |

<a name="node-143"></a>

### Set Precision Universal

Workflow ID `Set Precision Universal` · Menu `RES4LYF/precision`

![Set Precision Universal · wiring diagram](../docs-cn/art/node-143.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `precision` | `COMBO` | `bf16` / `fp16` / `fp32` / `fp64` / `passthrough` |
| Required | `set_default` | `BOOLEAN` | Boolean |
| Optional | `cond_pos` | `CONDITIONING` | Conditioning |
| Optional | `cond_neg` | `CONDITIONING` | Conditioning |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `latent_image` | `LATENT` | Latent samples |
| Output 1 | `cond_pos` | `CONDITIONING` | Conditioning |
| Output 2 | `cond_neg` | `CONDITIONING` | Conditioning |
| Output 3 | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 4 | `latent_image` | `LATENT` | Latent samples |

<a name="node-144"></a>

### Sigmas Recast

Workflow ID `Sigmas Recast` · Menu `RES4LYF/precision`

![Sigmas Recast · wiring diagram](../docs-cn/art/node-144.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `precision` | `COMBO` | `16` / `32` / `64` |
| Required | `set_default` | `BOOLEAN` | Boolean |
| Output 1 | `passthrough` | `SIGMAS` | Sigma schedule |

<a name="node-145"></a>

### ClownGuide

Workflow ID `ClownGuide_Beta` · Menu `RES4LYF/sampler_extensions`

![ClownGuide · wiring diagram](../docs-cn/art/node-145.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `guide_mode` | `COMBO` | Dropdown |
| Required | `channelwise_mode` | `BOOLEAN` | Boolean |
| Required | `projection_mode` | `BOOLEAN` | Boolean |
| Required | `weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `cutoff` | `FLOAT` | 0.0 to 1.0 |
| Required | `weight_scheduler` | `COMBO` | Dropdown |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | -1 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `guide` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Optional | `weights` | `SIGMAS` | Sigma schedule |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-146"></a>

### ClownGuide AdaIN (HiDream)

Workflow ID `ClownGuide_AdaIN_MMDiT_Beta` · Menu `RES4LYF/sampler_extensions`

![ClownGuide AdaIN (HiDream) · wiring diagram](../docs-cn/art/node-146.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `weight_scheduler` | `COMBO` | Dropdown |
| Required | `double_blocks` | `STRING` | Text |
| Required | `double_weights` | `STRING` | Text |
| Required | `single_blocks` | `STRING` | Text |
| Required | `single_weights` | `STRING` | Text |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | -1 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `guide` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Optional | `weights` | `SIGMAS` | Sigma schedule |
| Optional | `guides` | `GUIDES` | — |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-147"></a>

### ClownGuide AttnInj (HiDream)

Workflow ID `ClownGuide_AttnInj_MMDiT_Beta` · Menu `RES4LYF/sampler_extensions`

![ClownGuide AttnInj (HiDream) · wiring diagram](../docs-cn/art/node-147.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `weight_scheduler` | `COMBO` | Dropdown |
| Required | `double_blocks` | `STRING` | Text |
| Required | `double_weights` | `STRING` | Text |
| Required | `single_blocks` | `STRING` | Text |
| Required | `single_weights` | `STRING` | Text |
| Required | `img_q` | `FLOAT` | -100.0 to 100.0 |
| Required | `img_k` | `FLOAT` | -100.0 to 100.0 |
| Required | `img_v` | `FLOAT` | -100.0 to 100.0 |
| Required | `txt_q` | `FLOAT` | -100.0 to 100.0 |
| Required | `txt_k` | `FLOAT` | -100.0 to 100.0 |
| Required | `txt_v` | `FLOAT` | -100.0 to 100.0 |
| Required | `img_q_norm` | `FLOAT` | -100.0 to 100.0 |
| Required | `img_k_norm` | `FLOAT` | -100.0 to 100.0 |
| Required | `img_v_norm` | `FLOAT` | -100.0 to 100.0 |
| Required | `txt_q_norm` | `FLOAT` | -100.0 to 100.0 |
| Required | `txt_k_norm` | `FLOAT` | -100.0 to 100.0 |
| Required | `txt_v_norm` | `FLOAT` | -100.0 to 100.0 |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | -1 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `guide` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Optional | `weights` | `SIGMAS` | Sigma schedule |
| Optional | `guides` | `GUIDES` | — |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-148"></a>

### ClownGuide Mean

Workflow ID `ClownGuide_Mean_Beta` · Menu `RES4LYF/sampler_extensions`

![ClownGuide Mean · wiring diagram](../docs-cn/art/node-148.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `cutoff` | `FLOAT` | 0.0 to 1.0 |
| Required | `weight_scheduler` | `COMBO` | Dropdown |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | -1 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `guide` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Optional | `weights` | `SIGMAS` | Sigma schedule |
| Optional | `guides` | `GUIDES` | — |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-149"></a>

### ClownGuide SelfRefine

Workflow ID `ClownGuide_SelfRefine` · Menu `RES4LYF/sampler_extensions`

![ClownGuide SelfRefine · wiring diagram](../docs-cn/art/node-149.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `guide_mode` | `COMBO` | Dropdown |
| Required | `channelwise_mode` | `BOOLEAN` | Boolean |
| Required | `projection_mode` | `BOOLEAN` | Boolean |
| Required | `weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `weight_scheduler` | `COMBO` | Dropdown |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | -1 to 10000 |
| Required | `invert_masks` | `BOOLEAN` | Boolean |
| Required | `self_refine_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `self_refine_cutoff` | `FLOAT` | 0.0 to 1.0 |
| Required | `self_refine_metric` | `COMBO` | Dropdown |
| Optional | `mask` | `MASK` | Mask |
| Optional | `weights` | `SIGMAS` | Sigma schedule |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-150"></a>

### ClownGuide Style

Workflow ID `ClownGuide_Style_Beta` · Menu `RES4LYF/sampler_extensions`

![ClownGuide Style · wiring diagram](../docs-cn/art/node-150.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `apply_to` | `COMBO` | Dropdown |
| Required | `method` | `COMBO` | `AdaIN` / `WCT` / `WCT2` / `scattersort` / `none` |
| Required | `weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `synweight` | `FLOAT` | -100.0 to 100.0 |
| Required | `weight_scheduler` | `COMBO` | Dropdown |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | -1 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `guide` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Optional | `weights` | `SIGMAS` | Sigma schedule |
| Optional | `guides` | `GUIDES` | — |
| Output 1 | `guides` | `GUIDES` | — |

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)
