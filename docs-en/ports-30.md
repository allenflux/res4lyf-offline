# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-29.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ConditioningToBase64](#node-291) | `ConditioningToBase64` | 1 / 0 | `STRING` |
| [SeedGenerator](#node-292) | `SeedGenerator` | 1 / 0 | `INT` |
| [PrepForUnsampling](#node-293) | `PrepForUnsampling` | 8 / 5 | `LATENT` · `MASK` · `INT` |
| [StableCascade\_StageC\_VAEEncode\_Exact](#node-294) | `StableCascade_StageC_VAEEncode_Exact` | 4 / 0 | `LATENT` |
| [VAEEncodeAdvanced](#node-295) | `VAEEncodeAdvanced` | 8 / 5 | `LATENT` · `MASK` · `INT` |
| [VAEStyleTransferLatent](#node-296) | `VAEStyleTransferLatent` | 4 / 0 | `LATENT` |
| [CrossAttn\_EraseReplace\_HiDream](#node-297) | `CrossAttn_EraseReplace_HiDream` | 9 / 0 | `CONDITIONING` |
| [Mask Bounding Box Aspect Ratio](#node-298) | `Mask Bounding Box Aspect Ratio` | 4 / 2 | `IMAGE` · `MASK` · `INT` |
| [Mask Sketch](#node-299) | `Mask Sketch` | 1 / 0 | `IMAGE` · `MASK` |
| [Latent Upscale State Info](#node-300) | `Latent Upscale State Info` | 3 / 0 | `LATENT` |

<a name="node-291"></a>

### ConditioningToBase64

Workflow ID `ConditioningToBase64` · Menu `RES4LYF/utilities`

![ConditioningToBase64 · wiring diagram](../docs-cn/art/node-291.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Output 1 | `string` | `STRING` | List |

This node can serve as a workflow output.

<a name="node-292"></a>

### SeedGenerator

Workflow ID `SeedGenerator` · Menu `RES4LYF/utilities`

![SeedGenerator · wiring diagram](../docs-cn/art/node-292.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Output 1 | `seed` | `INT` | Integer |
| Output 2 | `seed+1` | `INT` | Integer |

<a name="node-293"></a>

### PrepForUnsampling

Workflow ID `PrepForUnsampling` · Menu `RES4LYF/vae`

![PrepForUnsampling · wiring diagram](../docs-cn/art/node-293.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `resize_to_input` | `COMBO` | Dropdown |
| Required | `width` | `INT` | 0 to 16384 |
| Required | `height` | `INT` | 0 to 16384 |
| Required | `mask_channel` | `COMBO` | Dropdown |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `latent_type` | `COMBO` | Dropdown |
| Required | `interpolation` | `COMBO` | `nearest` / `bilinear` / `bicubic` / `area` / `nearest-exact` / `lanczos` |
| Required | `method` | `COMBO` | Dropdown |
| Optional | `image_1` | `IMAGE` | Image batch |
| Optional | `image_2` | `IMAGE` | Image batch |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `latent` | `LATENT` | Latent samples |
| Optional | `vae` | `VAE` | VAE |
| Output 1 | `latent_1` | `LATENT` | Latent samples |
| Output 2 | `latent_2` | `LATENT` | Latent samples |
| Output 3 | `mask` | `MASK` | Mask |
| Output 4 | `empty_latent` | `LATENT` | Latent samples |
| Output 5 | `width` | `INT` | Integer |
| Output 6 | `height` | `INT` | Integer |

<a name="node-294"></a>

### StableCascade\_StageC\_VAEEncode\_Exact

Workflow ID `StableCascade_StageC_VAEEncode_Exact` · Menu `RES4LYF/vae`

![StableCascade_StageC_VAEEncode_Exact · wiring diagram](../docs-cn/art/node-294.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `vae` | `VAE` | VAE |
| Required | `width` | `INT` | 1 to 1024 |
| Required | `height` | `INT` | 1 to 1024 |
| Output 1 | `stage_c` | `LATENT` | Latent samples |

<a name="node-295"></a>

### VAEEncodeAdvanced

Workflow ID `VAEEncodeAdvanced` · Menu `RES4LYF/vae`

![VAEEncodeAdvanced · wiring diagram](../docs-cn/art/node-295.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `resize_to_input` | `COMBO` | Dropdown |
| Required | `width` | `INT` | 0 to 16384 |
| Required | `height` | `INT` | 0 to 16384 |
| Required | `mask_channel` | `COMBO` | Dropdown |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `latent_type` | `COMBO` | Dropdown |
| Required | `interpolation` | `COMBO` | `nearest` / `bilinear` / `bicubic` / `area` / `nearest-exact` / `lanczos` |
| Required | `method` | `COMBO` | Dropdown |
| Optional | `image_1` | `IMAGE` | Image batch |
| Optional | `image_2` | `IMAGE` | Image batch |
| Optional | `mask` | `IMAGE` | Image batch |
| Optional | `latent` | `LATENT` | Latent samples |
| Optional | `vae` | `VAE` | VAE |
| Output 1 | `latent_1` | `LATENT` | Latent samples |
| Output 2 | `latent_2` | `LATENT` | Latent samples |
| Output 3 | `mask` | `MASK` | Mask |
| Output 4 | `empty_latent` | `LATENT` | Latent samples |
| Output 5 | `width` | `INT` | Integer |
| Output 6 | `height` | `INT` | Integer |

<a name="node-296"></a>

### VAEStyleTransferLatent

Workflow ID `VAEStyleTransferLatent` · Menu `RES4LYF/vae`

![VAEStyleTransferLatent · wiring diagram](../docs-cn/art/node-296.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `method` | `COMBO` | `AdaIN` / `WCT` |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `style_ref` | `LATENT` | Latent samples |
| Required | `vae` | `VAE` | VAE |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-297"></a>

### CrossAttn\_EraseReplace\_HiDream

Workflow ID `CrossAttn_EraseReplace_HiDream` · Menu `advanced/conditioning`

![CrossAttn_EraseReplace_HiDream · wiring diagram](../docs-cn/art/node-297.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `t5xxl_erase` | `STRING` | Text |
| Required | `llama_erase` | `STRING` | Text |
| Required | `t5xxl_replace` | `STRING` | Text |
| Required | `llama_replace` | `STRING` | Text |
| Required | `t5xxl_erase_token` | `STRING` | Text |
| Required | `llama_erase_token` | `STRING` | Text |
| Required | `t5xxl_replace_token` | `STRING` | Text |
| Required | `llama_replace_token` | `STRING` | Text |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `negative` | `CONDITIONING` | Conditioning |

<a name="node-298"></a>

### Mask Bounding Box Aspect Ratio

Workflow ID `Mask Bounding Box Aspect Ratio` · Menu `essentials/mask`

![Mask Bounding Box Aspect Ratio · wiring diagram](../docs-cn/art/node-298.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `padding` | `INT` | 0 to 4096 |
| Required | `blur` | `INT` | 0 to 256 |
| Required | `aspect_ratio` | `FLOAT` | 0.01 to 10.0 |
| Required | `transpose` | `BOOLEAN` | Boolean |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `mask_blurred` | `MASK` | Mask |
| Output 4 | `x` | `INT` | Integer |
| Output 5 | `y` | `INT` | Integer |
| Output 6 | `width` | `INT` | Integer |
| Output 7 | `height` | `INT` | Integer |

<a name="node-299"></a>

### Mask Sketch

Workflow ID `Mask Sketch` · Menu `image`

![Mask Sketch · wiring diagram](../docs-cn/art/node-299.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-300"></a>

### Latent Upscale State Info

Workflow ID `Latent Upscale State Info` · Menu `latent`

![Latent Upscale State Info · wiring diagram](../docs-cn/art/node-300.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Required | `upscale_method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `bislerp` |
| Required | `scale_by` | `FLOAT` | 0.01 to 8.0 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

[Node index](nodes.md) · [Previous](ports-29.md)
