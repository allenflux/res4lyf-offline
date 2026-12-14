# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)　·　[下一页](ports-21.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [SharkOptions Guider Input](#node-191) | `SharkOptions_GuiderInput` | 1 / 1 | `OPTIONS` |
| [SharkOptions Start Step](#node-192) | `SharkOptions_StartStep_Beta` | 1 / 1 | `OPTIONS` |
| [SharkOptions UltraCascade Latent](#node-193) | `SharkOptions_UltraCascade_Latent_Beta` | 2 / 1 | `OPTIONS` |
| [BongSampler](#node-194) | `BongSampler` | 7 / 3 | `LATENT` |
| [ClownSampler](#node-195) | `ClownSampler_Beta` | 4 / 2 | `SAMPLER` |
| [ClownSamplerAdvanced](#node-196) | `ClownSamplerAdvanced_Beta` | 25 / 4 | `SAMPLER` |
| [ClownsharkChainsampler](#node-197) | `ClownsharkChainsampler_Beta` | 6 / 7 | `LATENT` · `OPTIONS` |
| [ClownsharKSampler](#node-198) | `ClownsharKSampler_Beta` | 10 / 7 | `LATENT` · `OPTIONS` |
| [SharkChainsampler](#node-199) | `SharkChainsampler_Beta` | 3 / 7 | `LATENT` · `OPTIONS` |
| [SharkSampler](#node-200) | `SharkSampler_Beta` | 7 / 7 | `LATENT` · `OPTIONS` |

<a name="node-191"></a>

### SharkOptions Guider Input

工作流标识 `SharkOptions_GuiderInput`　·　菜单 `RES4LYF/sampler_options`

![SharkOptions Guider Input · 接线图](art/node-191.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `guider` | `GUIDER` | — |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-192"></a>

### SharkOptions Start Step

工作流标识 `SharkOptions_StartStep_Beta`　·　菜单 `RES4LYF/sampler_options`

![SharkOptions Start Step · 接线图](art/node-192.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `start_at_step` | `INT` | -1 ～ 10000 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-193"></a>

### SharkOptions UltraCascade Latent

工作流标识 `SharkOptions_UltraCascade_Latent_Beta`　·　菜单 `RES4LYF/sampler_options`

![SharkOptions UltraCascade Latent · 接线图](art/node-193.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 1 ～ 16384 |
| 必填 | `height` | `INT` | 1 ～ 16384 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-194"></a>

### BongSampler

工作流标识 `BongSampler`　·　菜单 `RES4LYF/samplers`

![BongSampler · 接线图](art/node-194.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `denoise` | `FLOAT` | -10000 ～ 10000 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 输出 1 | `output` | `LATENT` | 潜空间样本 |

<a name="node-195"></a>

### ClownSampler

工作流标识 `ClownSampler_Beta`　·　菜单 `RES4LYF/samplers`

![ClownSampler · 接线图](art/node-195.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `eta` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `bongmath` | `BOOLEAN` | 布尔值 |
| 可选 | `guides` | `GUIDES` | — |
| 可选 | `options_group` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `sampler` | `SAMPLER` | 采样器 |

<a name="node-196"></a>

### ClownSamplerAdvanced

工作流标识 `ClownSamplerAdvanced_Beta`　·　菜单 `RES4LYF/samplers`

![ClownSamplerAdvanced · 接线图](art/node-196.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `noise_type_sde` | `COMBO` | 下拉选项 |
| 必填 | `noise_type_sde_substep` | `COMBO` | 下拉选项 |
| 必填 | `noise_mode_sde` | `COMBO` | 下拉选项 |
| 必填 | `noise_mode_sde_substep` | `COMBO` | 下拉选项 |
| 必填 | `overshoot_mode` | `COMBO` | 下拉选项 |
| 必填 | `overshoot_mode_substep` | `COMBO` | 下拉选项 |
| 必填 | `eta` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `eta_substep` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `overshoot` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `overshoot_substep` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `noise_scaling_weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `noise_boost_step` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `noise_boost_substep` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `noise_anchor` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `s_noise` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `s_noise_substep` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `d_noise` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `momentum` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `noise_seed_sde` | `INT` | 整数 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `implicit_type` | `COMBO` | 下拉选项 |
| 必填 | `implicit_type_substeps` | `COMBO` | 下拉选项 |
| 必填 | `implicit_steps` | `INT` | 0 ～ 10000 |
| 必填 | `implicit_substeps` | `INT` | 0 ～ 10000 |
| 必填 | `bongmath` | `BOOLEAN` | 布尔值 |
| 可选 | `guides` | `GUIDES` | — |
| 可选 | `automation` | `AUTOMATION` | — |
| 可选 | `extra_options` | `STRING` | 文本 |
| 可选 | `options_group` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `sampler` | `SAMPLER` | 采样器 |

<a name="node-197"></a>

### ClownsharkChainsampler

工作流标识 `ClownsharkChainsampler_Beta`　·　菜单 `RES4LYF/samplers`

![ClownsharkChainsampler · 接线图](art/node-197.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `eta` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `steps_to_run` | `INT` | -1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `sampler_mode` | `COMBO` | 下拉选项 |
| 必填 | `bongmath` | `BOOLEAN` | 布尔值 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `guides` | `GUIDES` | — |
| 可选 | `options_group` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `output` | `LATENT` | 潜空间样本 |
| 输出 2 | `denoised` | `LATENT` | 潜空间样本 |
| 输出 3 | `options` | `OPTIONS` | — |

<a name="node-198"></a>

### ClownsharKSampler

工作流标识 `ClownsharKSampler_Beta`　·　菜单 `RES4LYF/samplers`

![ClownsharKSampler · 接线图](art/node-198.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `eta` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `steps_to_run` | `INT` | -1 ～ 10000 |
| 必填 | `denoise` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `cfg` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `sampler_mode` | `COMBO` | 下拉选项 |
| 必填 | `bongmath` | `BOOLEAN` | 布尔值 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `guides` | `GUIDES` | — |
| 可选 | `options_group` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `output` | `LATENT` | 潜空间样本 |
| 输出 2 | `denoised` | `LATENT` | 潜空间样本 |
| 输出 3 | `options` | `OPTIONS` | — |

<a name="node-199"></a>

### SharkChainsampler

工作流标识 `SharkChainsampler_Beta`　·　菜单 `RES4LYF/samplers`

![SharkChainsampler · 接线图](art/node-199.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps_to_run` | `INT` | -1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `sampler_mode` | `COMBO` | 下拉选项 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `sampler` | `SAMPLER` | 采样器 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `options_group` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `output` | `LATENT` | 潜空间样本 |
| 输出 2 | `denoised` | `LATENT` | 潜空间样本 |
| 输出 3 | `options` | `OPTIONS` | — |

<a name="node-200"></a>

### SharkSampler

工作流标识 `SharkSampler_Beta`　·　菜单 `RES4LYF/samplers`

![SharkSampler · 接线图](art/node-200.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `steps_to_run` | `INT` | -1 ～ 10000 |
| 必填 | `denoise` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `cfg` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `sampler_mode` | `COMBO` | 下拉选项 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `sampler` | `SAMPLER` | 采样器 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `options_group` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `output` | `LATENT` | 潜空间样本 |
| 输出 2 | `denoised` | `LATENT` | 潜空间样本 |
| 输出 3 | `options` | `OPTIONS` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)　·　[下一页](ports-21.md)
