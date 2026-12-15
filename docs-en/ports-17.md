# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ClownStyle\_Attn\_UNet](#node-161) | `ClownStyle_Attn_UNet` | 12 / 2 | `BLOCKS` |
| [ClownStyle\_Block\_MMDiT](#node-162) | `ClownStyle_Block_MMDiT` | 18 / 2 | `BLOCKS` |
| [ClownStyle\_Block\_UNet](#node-163) | `ClownStyle_Block_UNet` | 10 / 2 | `BLOCKS` |
| [ClownStyle\_Boost](#node-164) | `ClownStyle_Boost` | 8 / 1 | `GUIDES` |
| [ClownStyle\_MMDiT](#node-165) | `ClownStyle_MMDiT` | 6 / 6 | `GUIDES` |
| [ClownStyle\_ResBlock\_UNet](#node-166) | `ClownStyle_ResBlock_UNet` | 17 / 2 | `BLOCKS` |
| [ClownStyle\_SpatialBlock\_UNet](#node-167) | `ClownStyle_SpatialBlock_UNet` | 13 / 2 | `BLOCKS` |
| [ClownStyle\_TransformerBlock\_UNet](#node-168) | `ClownStyle_TransformerBlock_UNet` | 16 / 2 | `BLOCKS` |
| [ClownStyle\_UNet](#node-169) | `ClownStyle_UNet` | 6 / 6 | `GUIDES` |
| [ClownOptions Automation](#node-170) | `ClownOptions_Automation_Beta` | 0 / 7 | `OPTIONS` |

<a name="node-161"></a>

### ClownStyle\_Attn\_UNet

Workflow ID `ClownStyle_Attn_UNet` · Menu `RES4LYF/sampler_extensions`

![ClownStyle_Attn_UNet · wiring diagram](../docs-cn/art/node-161.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `apply_to` | `COMBO` | Dropdown |
| Required | `block_type` | `COMBO` | Dropdown |
| Required | `block_list` | `STRING` | Text |
| Required | `block_weights` | `STRING` | Text |
| Required | `q_proj` | `FLOAT` | -100.0 to 100.0 |
| Required | `k_proj` | `FLOAT` | -100.0 to 100.0 |
| Required | `v_proj` | `FLOAT` | -100.0 to 100.0 |
| Required | `out` | `FLOAT` | -100.0 to 100.0 |
| Required | `tile_h` | `INT` | 16 to 10000 |
| Required | `tile_w` | `INT` | 16 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `mask` | `MASK` | Mask |
| Optional | `blocks` | `BLOCKS` | — |
| Output 1 | `blocks` | `BLOCKS` | — |

<a name="node-162"></a>

### ClownStyle\_Block\_MMDiT

Workflow ID `ClownStyle_Block_MMDiT` · Menu `RES4LYF/sampler_extensions`

![ClownStyle_Block_MMDiT · wiring diagram](../docs-cn/art/node-162.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `apply_to` | `COMBO` | Dropdown |
| Required | `block_type` | `COMBO` | Dropdown |
| Required | `block_list` | `STRING` | Text |
| Required | `block_weights` | `STRING` | Text |
| Required | `attn_norm` | `FLOAT` | -100.0 to 100.0 |
| Required | `attn_norm_mod` | `FLOAT` | -100.0 to 100.0 |
| Required | `attn` | `FLOAT` | -100.0 to 100.0 |
| Required | `attn_gated` | `FLOAT` | -100.0 to 100.0 |
| Required | `attn_res` | `FLOAT` | -100.0 to 100.0 |
| Required | `ff_norm` | `FLOAT` | -100.0 to 100.0 |
| Required | `ff_norm_mod` | `FLOAT` | -100.0 to 100.0 |
| Required | `ff` | `FLOAT` | -100.0 to 100.0 |
| Required | `ff_gated` | `FLOAT` | -100.0 to 100.0 |
| Required | `ff_res` | `FLOAT` | -100.0 to 100.0 |
| Required | `tile_h` | `INT` | 16 to 10000 |
| Required | `tile_w` | `INT` | 16 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `mask` | `MASK` | Mask |
| Optional | `blocks` | `BLOCKS` | — |
| Output 1 | `blocks` | `BLOCKS` | — |

<a name="node-163"></a>

### ClownStyle\_Block\_UNet

Workflow ID `ClownStyle_Block_UNet` · Menu `RES4LYF/sampler_extensions`

![ClownStyle_Block_UNet · wiring diagram](../docs-cn/art/node-163.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `block_type` | `COMBO` | Dropdown |
| Required | `block_list` | `STRING` | Text |
| Required | `block_weights` | `STRING` | Text |
| Required | `resample` | `FLOAT` | -100.0 to 100.0 |
| Required | `res` | `FLOAT` | -100.0 to 100.0 |
| Required | `spatial` | `FLOAT` | -100.0 to 100.0 |
| Required | `tile_h` | `INT` | 16 to 10000 |
| Required | `tile_w` | `INT` | 16 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `mask` | `MASK` | Mask |
| Optional | `blocks` | `BLOCKS` | — |
| Output 1 | `blocks` | `BLOCKS` | — |

<a name="node-164"></a>

### ClownStyle\_Boost

Workflow ID `ClownStyle_Boost` · Menu `RES4LYF/sampler_extensions`

![ClownStyle_Boost · wiring diagram](../docs-cn/art/node-164.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `noise_mode` | `COMBO` | Dropdown |
| Required | `recon_lure` | `COMBO` | Dropdown |
| Required | `datashock` | `COMBO` | Dropdown |
| Required | `datashock_weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `datashock_start_step` | `INT` | 0 to 10000 |
| Required | `datashock_end_step` | `INT` | 1 to 10000 |
| Required | `tile_h` | `INT` | 16 to 10000 |
| Required | `tile_w` | `INT` | 16 to 10000 |
| Optional | `guides` | `GUIDES` | — |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-165"></a>

### ClownStyle\_MMDiT

Workflow ID `ClownStyle_MMDiT` · Menu `RES4LYF/sampler_extensions`

![ClownStyle_MMDiT · wiring diagram](../docs-cn/art/node-165.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `proj_in` | `FLOAT` | -100.0 to 100.0 |
| Required | `proj_out` | `FLOAT` | -100.0 to 100.0 |
| Required | `tile_h` | `INT` | 16 to 10000 |
| Required | `tile_w` | `INT` | 16 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `guide` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Optional | `blocks` | `BLOCKS` | — |
| Optional | `guides` | `GUIDES` | — |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-166"></a>

### ClownStyle\_ResBlock\_UNet

Workflow ID `ClownStyle_ResBlock_UNet` · Menu `RES4LYF/sampler_extensions`

![ClownStyle_ResBlock_UNet · wiring diagram](../docs-cn/art/node-166.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `block_type` | `COMBO` | Dropdown |
| Required | `block_list` | `STRING` | Text |
| Required | `block_weights` | `STRING` | Text |
| Required | `in_norm` | `FLOAT` | -100.0 to 100.0 |
| Required | `in_silu` | `FLOAT` | -100.0 to 100.0 |
| Required | `in_conv` | `FLOAT` | -100.0 to 100.0 |
| Required | `emb_silu` | `FLOAT` | -100.0 to 100.0 |
| Required | `emb_linear` | `FLOAT` | -100.0 to 100.0 |
| Required | `emb_res` | `FLOAT` | -100.0 to 100.0 |
| Required | `out_norm` | `FLOAT` | -100.0 to 100.0 |
| Required | `out_silu` | `FLOAT` | -100.0 to 100.0 |
| Required | `out_conv` | `FLOAT` | -100.0 to 100.0 |
| Required | `residual` | `FLOAT` | -100.0 to 100.0 |
| Required | `tile_h` | `INT` | 16 to 10000 |
| Required | `tile_w` | `INT` | 16 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `mask` | `MASK` | Mask |
| Optional | `blocks` | `BLOCKS` | — |
| Output 1 | `blocks` | `BLOCKS` | — |

<a name="node-167"></a>

### ClownStyle\_SpatialBlock\_UNet

Workflow ID `ClownStyle_SpatialBlock_UNet` · Menu `RES4LYF/sampler_extensions`

![ClownStyle_SpatialBlock_UNet · wiring diagram](../docs-cn/art/node-167.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `block_type` | `COMBO` | Dropdown |
| Required | `block_list` | `STRING` | Text |
| Required | `block_weights` | `STRING` | Text |
| Required | `norm_in` | `FLOAT` | -100.0 to 100.0 |
| Required | `proj_in` | `FLOAT` | -100.0 to 100.0 |
| Required | `transformer_block` | `FLOAT` | -100.0 to 100.0 |
| Required | `transformer` | `FLOAT` | -100.0 to 100.0 |
| Required | `proj_out` | `FLOAT` | -100.0 to 100.0 |
| Required | `res` | `FLOAT` | -100.0 to 100.0 |
| Required | `tile_h` | `INT` | 16 to 10000 |
| Required | `tile_w` | `INT` | 16 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `mask` | `MASK` | Mask |
| Optional | `blocks` | `BLOCKS` | — |
| Output 1 | `blocks` | `BLOCKS` | — |

<a name="node-168"></a>

### ClownStyle\_TransformerBlock\_UNet

Workflow ID `ClownStyle_TransformerBlock_UNet` · Menu `RES4LYF/sampler_extensions`

![ClownStyle_TransformerBlock_UNet · wiring diagram](../docs-cn/art/node-168.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `block_type` | `COMBO` | Dropdown |
| Required | `block_list` | `STRING` | Text |
| Required | `block_weights` | `STRING` | Text |
| Required | `norm1` | `FLOAT` | -100.0 to 100.0 |
| Required | `norm2` | `FLOAT` | -100.0 to 100.0 |
| Required | `norm3` | `FLOAT` | -100.0 to 100.0 |
| Required | `self_attn` | `FLOAT` | -100.0 to 100.0 |
| Required | `cross_attn` | `FLOAT` | -100.0 to 100.0 |
| Required | `ff` | `FLOAT` | -100.0 to 100.0 |
| Required | `self_attn_res` | `FLOAT` | -100.0 to 100.0 |
| Required | `cross_attn_res` | `FLOAT` | -100.0 to 100.0 |
| Required | `ff_res` | `FLOAT` | -100.0 to 100.0 |
| Required | `tile_h` | `INT` | 16 to 10000 |
| Required | `tile_w` | `INT` | 16 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `mask` | `MASK` | Mask |
| Optional | `blocks` | `BLOCKS` | — |
| Output 1 | `blocks` | `BLOCKS` | — |

<a name="node-169"></a>

### ClownStyle\_UNet

Workflow ID `ClownStyle_UNet` · Menu `RES4LYF/sampler_extensions`

![ClownStyle_UNet · wiring diagram](../docs-cn/art/node-169.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `proj_in` | `FLOAT` | -100.0 to 100.0 |
| Required | `proj_out` | `FLOAT` | -100.0 to 100.0 |
| Required | `tile_h` | `INT` | 16 to 10000 |
| Required | `tile_w` | `INT` | 16 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `guide` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Optional | `blocks` | `BLOCKS` | — |
| Optional | `guides` | `GUIDES` | — |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-170"></a>

### ClownOptions Automation

Workflow ID `ClownOptions_Automation_Beta` · Menu `RES4LYF/sampler_options`

![ClownOptions Automation · wiring diagram](../docs-cn/art/node-170.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `etas` | `SIGMAS` | Sigma schedule |
| Optional | `etas_substep` | `SIGMAS` | Sigma schedule |
| Optional | `s_noises` | `SIGMAS` | Sigma schedule |
| Optional | `s_noises_substep` | `SIGMAS` | Sigma schedule |
| Optional | `epsilon_scales` | `SIGMAS` | Sigma schedule |
| Optional | `frame_weights` | `SIGMAS` | Sigma schedule |
| Optional | `options` | `OPTIONS` | — |
| Output 1 | `options` | `OPTIONS` | — |

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)
