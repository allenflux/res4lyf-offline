# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `Set Precision`　·　菜单 `RES4LYF/precision`

![Set Precision · 接线图](art/node-141.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `precision` | `COMBO` | `16` / `32` / `64` |
| 必填 | `set_default` | `BOOLEAN` | 布尔值 |
| 输出 1 | `passthrough` | `LATENT` | 潜空间样本 |

<a name="node-142"></a>

### Set Precision Advanced

工作流标识 `Set Precision Advanced`　·　菜单 `RES4LYF/precision`

![Set Precision Advanced · 接线图](art/node-142.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `global_precision` | `COMBO` | 下拉选项 |
| 必填 | `shark_precision` | `COMBO` | 下拉选项 |
| 输出 1 | `passthrough` | `LATENT` | 潜空间样本 |
| 输出 2 | `latent_cast_to_global` | `LATENT` | 潜空间样本 |
| 输出 3 | `latent_16` | `LATENT` | 潜空间样本 |
| 输出 4 | `latent_32` | `LATENT` | 潜空间样本 |
| 输出 5 | `latent_64` | `LATENT` | 潜空间样本 |

<a name="node-143"></a>

### Set Precision Universal

工作流标识 `Set Precision Universal`　·　菜单 `RES4LYF/precision`

![Set Precision Universal · 接线图](art/node-143.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `precision` | `COMBO` | `bf16` / `fp16` / `fp32` / `fp64` / `passthrough` |
| 必填 | `set_default` | `BOOLEAN` | 布尔值 |
| 可选 | `cond_pos` | `CONDITIONING` | 条件数据 |
| 可选 | `cond_neg` | `CONDITIONING` | 条件数据 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 输出 1 | `cond_pos` | `CONDITIONING` | 条件数据 |
| 输出 2 | `cond_neg` | `CONDITIONING` | 条件数据 |
| 输出 3 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `latent_image` | `LATENT` | 潜空间样本 |

<a name="node-144"></a>

### Sigmas Recast

工作流标识 `Sigmas Recast`　·　菜单 `RES4LYF/precision`

![Sigmas Recast · 接线图](art/node-144.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `precision` | `COMBO` | `16` / `32` / `64` |
| 必填 | `set_default` | `BOOLEAN` | 布尔值 |
| 输出 1 | `passthrough` | `SIGMAS` | 噪声强度序列 |

<a name="node-145"></a>

### ClownGuide

工作流标识 `ClownGuide_Beta`　·　菜单 `RES4LYF/sampler_extensions`

![ClownGuide · 接线图](art/node-145.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `guide_mode` | `COMBO` | 下拉选项 |
| 必填 | `channelwise_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `projection_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `cutoff` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | -1 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `guide` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `weights` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-146"></a>

### ClownGuide AdaIN (HiDream)

工作流标识 `ClownGuide_AdaIN_MMDiT_Beta`　·　菜单 `RES4LYF/sampler_extensions`

![ClownGuide AdaIN (HiDream) · 接线图](art/node-146.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `double_blocks` | `STRING` | 文本 |
| 必填 | `double_weights` | `STRING` | 文本 |
| 必填 | `single_blocks` | `STRING` | 文本 |
| 必填 | `single_weights` | `STRING` | 文本 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | -1 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `guide` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `guides` | `GUIDES` | — |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-147"></a>

### ClownGuide AttnInj (HiDream)

工作流标识 `ClownGuide_AttnInj_MMDiT_Beta`　·　菜单 `RES4LYF/sampler_extensions`

![ClownGuide AttnInj (HiDream) · 接线图](art/node-147.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `double_blocks` | `STRING` | 文本 |
| 必填 | `double_weights` | `STRING` | 文本 |
| 必填 | `single_blocks` | `STRING` | 文本 |
| 必填 | `single_weights` | `STRING` | 文本 |
| 必填 | `img_q` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `img_k` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `img_v` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `txt_q` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `txt_k` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `txt_v` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `img_q_norm` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `img_k_norm` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `img_v_norm` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `txt_q_norm` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `txt_k_norm` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `txt_v_norm` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | -1 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `guide` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `guides` | `GUIDES` | — |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-148"></a>

### ClownGuide Mean

工作流标识 `ClownGuide_Mean_Beta`　·　菜单 `RES4LYF/sampler_extensions`

![ClownGuide Mean · 接线图](art/node-148.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `cutoff` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | -1 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `guide` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `guides` | `GUIDES` | — |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-149"></a>

### ClownGuide SelfRefine

工作流标识 `ClownGuide_SelfRefine`　·　菜单 `RES4LYF/sampler_extensions`

![ClownGuide SelfRefine · 接线图](art/node-149.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `guide_mode` | `COMBO` | 下拉选项 |
| 必填 | `channelwise_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `projection_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | -1 ～ 10000 |
| 必填 | `invert_masks` | `BOOLEAN` | 布尔值 |
| 必填 | `self_refine_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `self_refine_cutoff` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `self_refine_metric` | `COMBO` | 下拉选项 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `weights` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-150"></a>

### ClownGuide Style

工作流标识 `ClownGuide_Style_Beta`　·　菜单 `RES4LYF/sampler_extensions`

![ClownGuide Style · 接线图](art/node-150.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `apply_to` | `COMBO` | 下拉选项 |
| 必填 | `method` | `COMBO` | `AdaIN` / `WCT` / `WCT2` / `scattersort` / `none` |
| 必填 | `weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `synweight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | -1 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `guide` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `guides` | `GUIDES` | — |
| 输出 1 | `guides` | `GUIDES` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)
