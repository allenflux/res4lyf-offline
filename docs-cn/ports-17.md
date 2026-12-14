# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `ClownStyle_Attn_UNet`　·　菜单 `RES4LYF/sampler_extensions`

![ClownStyle_Attn_UNet · 接线图](art/node-161.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `apply_to` | `COMBO` | 下拉选项 |
| 必填 | `block_type` | `COMBO` | 下拉选项 |
| 必填 | `block_list` | `STRING` | 文本 |
| 必填 | `block_weights` | `STRING` | 文本 |
| 必填 | `q_proj` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `k_proj` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `v_proj` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `out` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `tile_h` | `INT` | 16 ～ 10000 |
| 必填 | `tile_w` | `INT` | 16 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `blocks` | `BLOCKS` | — |
| 输出 1 | `blocks` | `BLOCKS` | — |

<a name="node-162"></a>

### ClownStyle\_Block\_MMDiT

工作流标识 `ClownStyle_Block_MMDiT`　·　菜单 `RES4LYF/sampler_extensions`

![ClownStyle_Block_MMDiT · 接线图](art/node-162.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `apply_to` | `COMBO` | 下拉选项 |
| 必填 | `block_type` | `COMBO` | 下拉选项 |
| 必填 | `block_list` | `STRING` | 文本 |
| 必填 | `block_weights` | `STRING` | 文本 |
| 必填 | `attn_norm` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `attn_norm_mod` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `attn` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `attn_gated` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `attn_res` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `ff_norm` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `ff_norm_mod` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `ff` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `ff_gated` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `ff_res` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `tile_h` | `INT` | 16 ～ 10000 |
| 必填 | `tile_w` | `INT` | 16 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `blocks` | `BLOCKS` | — |
| 输出 1 | `blocks` | `BLOCKS` | — |

<a name="node-163"></a>

### ClownStyle\_Block\_UNet

工作流标识 `ClownStyle_Block_UNet`　·　菜单 `RES4LYF/sampler_extensions`

![ClownStyle_Block_UNet · 接线图](art/node-163.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `block_type` | `COMBO` | 下拉选项 |
| 必填 | `block_list` | `STRING` | 文本 |
| 必填 | `block_weights` | `STRING` | 文本 |
| 必填 | `resample` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `res` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `spatial` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `tile_h` | `INT` | 16 ～ 10000 |
| 必填 | `tile_w` | `INT` | 16 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `blocks` | `BLOCKS` | — |
| 输出 1 | `blocks` | `BLOCKS` | — |

<a name="node-164"></a>

### ClownStyle\_Boost

工作流标识 `ClownStyle_Boost`　·　菜单 `RES4LYF/sampler_extensions`

![ClownStyle_Boost · 接线图](art/node-164.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `noise_mode` | `COMBO` | 下拉选项 |
| 必填 | `recon_lure` | `COMBO` | 下拉选项 |
| 必填 | `datashock` | `COMBO` | 下拉选项 |
| 必填 | `datashock_weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `datashock_start_step` | `INT` | 0 ～ 10000 |
| 必填 | `datashock_end_step` | `INT` | 1 ～ 10000 |
| 必填 | `tile_h` | `INT` | 16 ～ 10000 |
| 必填 | `tile_w` | `INT` | 16 ～ 10000 |
| 可选 | `guides` | `GUIDES` | — |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-165"></a>

### ClownStyle\_MMDiT

工作流标识 `ClownStyle_MMDiT`　·　菜单 `RES4LYF/sampler_extensions`

![ClownStyle_MMDiT · 接线图](art/node-165.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `proj_in` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `proj_out` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `tile_h` | `INT` | 16 ～ 10000 |
| 必填 | `tile_w` | `INT` | 16 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `guide` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `blocks` | `BLOCKS` | — |
| 可选 | `guides` | `GUIDES` | — |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-166"></a>

### ClownStyle\_ResBlock\_UNet

工作流标识 `ClownStyle_ResBlock_UNet`　·　菜单 `RES4LYF/sampler_extensions`

![ClownStyle_ResBlock_UNet · 接线图](art/node-166.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `block_type` | `COMBO` | 下拉选项 |
| 必填 | `block_list` | `STRING` | 文本 |
| 必填 | `block_weights` | `STRING` | 文本 |
| 必填 | `in_norm` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `in_silu` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `in_conv` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `emb_silu` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `emb_linear` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `emb_res` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `out_norm` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `out_silu` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `out_conv` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `residual` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `tile_h` | `INT` | 16 ～ 10000 |
| 必填 | `tile_w` | `INT` | 16 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `blocks` | `BLOCKS` | — |
| 输出 1 | `blocks` | `BLOCKS` | — |

<a name="node-167"></a>

### ClownStyle\_SpatialBlock\_UNet

工作流标识 `ClownStyle_SpatialBlock_UNet`　·　菜单 `RES4LYF/sampler_extensions`

![ClownStyle_SpatialBlock_UNet · 接线图](art/node-167.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `block_type` | `COMBO` | 下拉选项 |
| 必填 | `block_list` | `STRING` | 文本 |
| 必填 | `block_weights` | `STRING` | 文本 |
| 必填 | `norm_in` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `proj_in` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `transformer_block` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `transformer` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `proj_out` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `res` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `tile_h` | `INT` | 16 ～ 10000 |
| 必填 | `tile_w` | `INT` | 16 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `blocks` | `BLOCKS` | — |
| 输出 1 | `blocks` | `BLOCKS` | — |

<a name="node-168"></a>

### ClownStyle\_TransformerBlock\_UNet

工作流标识 `ClownStyle_TransformerBlock_UNet`　·　菜单 `RES4LYF/sampler_extensions`

![ClownStyle_TransformerBlock_UNet · 接线图](art/node-168.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `block_type` | `COMBO` | 下拉选项 |
| 必填 | `block_list` | `STRING` | 文本 |
| 必填 | `block_weights` | `STRING` | 文本 |
| 必填 | `norm1` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `norm2` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `norm3` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `self_attn` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `cross_attn` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `ff` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `self_attn_res` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `cross_attn_res` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `ff_res` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `tile_h` | `INT` | 16 ～ 10000 |
| 必填 | `tile_w` | `INT` | 16 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `blocks` | `BLOCKS` | — |
| 输出 1 | `blocks` | `BLOCKS` | — |

<a name="node-169"></a>

### ClownStyle\_UNet

工作流标识 `ClownStyle_UNet`　·　菜单 `RES4LYF/sampler_extensions`

![ClownStyle_UNet · 接线图](art/node-169.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `proj_in` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `proj_out` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `tile_h` | `INT` | 16 ～ 10000 |
| 必填 | `tile_w` | `INT` | 16 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `guide` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `blocks` | `BLOCKS` | — |
| 可选 | `guides` | `GUIDES` | — |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-170"></a>

### ClownOptions Automation

工作流标识 `ClownOptions_Automation_Beta`　·　菜单 `RES4LYF/sampler_options`

![ClownOptions Automation · 接线图](art/node-170.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `etas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `etas_substep` | `SIGMAS` | 噪声强度序列 |
| 可选 | `s_noises` | `SIGMAS` | 噪声强度序列 |
| 可选 | `s_noises_substep` | `SIGMAS` | 噪声强度序列 |
| 可选 | `epsilon_scales` | `SIGMAS` | 噪声强度序列 |
| 可选 | `frame_weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)
