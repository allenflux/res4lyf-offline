# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Legacy2\_ClownsharKSamplerAutomation\_Advanced](#node-71) | `ClownsharKSamplerAutomation_Advanced` | 0 / 7 | `AUTOMATION` |
| [Legacy2\_ClownsharKSamplerGuide](#node-72) | `ClownsharKSamplerGuide` | 5 / 3 | `GUIDES` |
| [Legacy2\_ClownsharKSamplerGuides](#node-73) | `ClownsharKSamplerGuides` | 9 / 6 | `GUIDES` |
| [Legacy2\_ClownsharKSamplerOptions](#node-74) | `ClownsharKSamplerOptions` | 18 / 1 | `OPTIONS` |
| [Legacy2\_SamplerOptions\_GarbageCollection](#node-75) | `SamplerOptions_GarbageCollection` | 2 / 0 | `SAMPLER` |
| [Legacy2\_SamplerOptions\_TimestepScaling](#node-76) | `SamplerOptions_TimestepScaling` | 3 / 0 | `SAMPLER` |
| [Legacy2\_ClownOptions\_FrameWeights](#node-77) | `ClownOptions_FrameWeights` | 1 / 1 | `OPTIONS` |
| [Legacy2\_ClownOptions\_SDE\_Noise](#node-78) | `ClownOptions_SDE_Noise` | 1 / 2 | `OPTIONS` |
| [Legacy2\_ClownSampler](#node-79) | `ClownSampler` | 9 / 4 | `SAMPLER` |
| [Legacy2\_ClownSamplerAdvanced](#node-80) | `ClownSamplerAdvanced` | 12 / 4 | `SAMPLER` |

<a name="node-71"></a>

### Legacy2\_ClownsharKSamplerAutomation\_Advanced

工作流标识 `ClownsharKSamplerAutomation_Advanced`　·　菜单 `RES4LYF/legacy/sampler_extensions`

![Legacy2_ClownsharKSamplerAutomation_Advanced · 接线图](art/node-071.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `automation` | `AUTOMATION` | — |
| 可选 | `etas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `etas_substep` | `SIGMAS` | 噪声强度序列 |
| 可选 | `s_noises` | `SIGMAS` | 噪声强度序列 |
| 可选 | `unsample_resample_scales` | `SIGMAS` | 噪声强度序列 |
| 可选 | `frame_weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `frame_weights_bkg` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `automation` | `AUTOMATION` | — |

<a name="node-72"></a>

### Legacy2\_ClownsharKSamplerGuide

工作流标识 `ClownsharKSamplerGuide`　·　菜单 `RES4LYF/legacy/sampler_extensions`

![Legacy2_ClownsharKSamplerGuide · 接线图](art/node-072.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `guide_mode` | `COMBO` | 下拉选项 |
| 必填 | `guide_weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `guide_weight_scale` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `guide_weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `guide_end_step` | `INT` | 1 ～ 10000 |
| 可选 | `guide` | `LATENT` | 潜空间样本 |
| 可选 | `guide_mask` | `MASK` | 遮罩 |
| 可选 | `guide_weights` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-73"></a>

### Legacy2\_ClownsharKSamplerGuides

工作流标识 `ClownsharKSamplerGuides`　·　菜单 `RES4LYF/legacy/sampler_extensions`

![Legacy2_ClownsharKSamplerGuides · 接线图](art/node-073.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `guide_mode` | `COMBO` | 下拉选项 |
| 必填 | `guide_weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `guide_weight_bkg` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `guide_weight_scale` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `guide_weight_bkg_scale` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `guide_weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `guide_weight_scheduler_bkg` | `COMBO` | 下拉选项 |
| 必填 | `guide_end_step` | `INT` | 1 ～ 10000 |
| 必填 | `guide_bkg_end_step` | `INT` | 1 ～ 10000 |
| 可选 | `guide` | `LATENT` | 潜空间样本 |
| 可选 | `guide_bkg` | `LATENT` | 潜空间样本 |
| 可选 | `guide_mask` | `MASK` | 遮罩 |
| 可选 | `guide_mask_bkg` | `MASK` | 遮罩 |
| 可选 | `guide_weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `guide_weights_bkg` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-74"></a>

### Legacy2\_ClownsharKSamplerOptions

工作流标识 `ClownsharKSamplerOptions`　·　菜单 `RES4LYF/legacy/sampler_extensions`

![Legacy2_ClownsharKSamplerOptions · 接线图](art/node-074.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `noise_init_stdev` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `noise_init_mean` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `noise_type_init` | `COMBO` | 下拉选项 |
| 必填 | `noise_type_sde` | `COMBO` | 下拉选项 |
| 必填 | `noise_mode_sde` | `COMBO` | 下拉选项 |
| 必填 | `eta` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `s_noise` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `d_noise` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `alpha_init` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `k_init` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `alpha_sde` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `k_sde` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `c1` | `FLOAT` | -1.0 ～ 10000.0 |
| 必填 | `c2` | `FLOAT` | -1.0 ～ 10000.0 |
| 必填 | `c3` | `FLOAT` | -1.0 ～ 10000.0 |
| 必填 | `t_fn_formula` | `STRING` | 文本 |
| 必填 | `sigma_fn_formula` | `STRING` | 文本 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-75"></a>

### Legacy2\_SamplerOptions\_GarbageCollection

工作流标识 `SamplerOptions_GarbageCollection`　·　菜单 `RES4LYF/legacy/sampler_extensions`

![Legacy2_SamplerOptions_GarbageCollection · 接线图](art/node-075.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 必填 | `garbage_collection` | `BOOLEAN` | 布尔值 |
| 输出 1 | `sampler` | `SAMPLER` | 采样器 |

<a name="node-76"></a>

### Legacy2\_SamplerOptions\_TimestepScaling

工作流标识 `SamplerOptions_TimestepScaling`　·　菜单 `RES4LYF/legacy/sampler_extensions`

![Legacy2_SamplerOptions_TimestepScaling · 接线图](art/node-076.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 必填 | `t_fn_formula` | `STRING` | 文本 |
| 必填 | `sigma_fn_formula` | `STRING` | 文本 |
| 输出 1 | `sampler` | `SAMPLER` | 采样器 |

<a name="node-77"></a>

### Legacy2\_ClownOptions\_FrameWeights

工作流标识 `ClownOptions_FrameWeights`　·　菜单 `RES4LYF/legacy/sampler_options`

![Legacy2_ClownOptions_FrameWeights · 接线图](art/node-077.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frame_weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-78"></a>

### Legacy2\_ClownOptions\_SDE\_Noise

工作流标识 `ClownOptions_SDE_Noise`　·　菜单 `RES4LYF/legacy/sampler_options`

![Legacy2_ClownOptions_SDE_Noise · 接线图](art/node-078.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sde_noise_steps` | `INT` | 1 ～ 10000 |
| 可选 | `sde_noise` | `LATENT` | 潜空间样本 |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `options` | `OPTIONS` | — |

<a name="node-79"></a>

### Legacy2\_ClownSampler

工作流标识 `ClownSampler`　·　菜单 `RES4LYF/legacy/samplers`

![Legacy2_ClownSampler · 接线图](art/node-079.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `noise_type_sde` | `COMBO` | 下拉选项 |
| 必填 | `noise_mode_sde` | `COMBO` | 下拉选项 |
| 必填 | `eta` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `s_noise` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `d_noise` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `noise_seed_sde` | `INT` | 整数 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `implicit_sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `implicit_steps` | `INT` | 0 ～ 10000 |
| 可选 | `guides` | `GUIDES` | — |
| 可选 | `options` | `OPTIONS` | — |
| 可选 | `automation` | `AUTOMATION` | — |
| 可选 | `extra_options` | `STRING` | 文本 |
| 输出 1 | `sampler` | `SAMPLER` | 采样器 |

<a name="node-80"></a>

### Legacy2\_ClownSamplerAdvanced

工作流标识 `ClownSamplerAdvanced`　·　菜单 `RES4LYF/legacy/samplers`

![Legacy2_ClownSamplerAdvanced · 接线图](art/node-080.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `noise_type_sde` | `COMBO` | 下拉选项 |
| 必填 | `noise_type_sde_substep` | `COMBO` | 下拉选项 |
| 必填 | `noise_mode_sde` | `COMBO` | 下拉选项 |
| 必填 | `noise_mode_sde_substep` | `COMBO` | 下拉选项 |
| 必填 | `eta` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `eta_substep` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `s_noise` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `d_noise` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `noise_seed_sde` | `INT` | 整数 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `implicit_sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `implicit_steps` | `INT` | 0 ～ 10000 |
| 可选 | `guides` | `GUIDES` | — |
| 可选 | `options` | `OPTIONS` | — |
| 可选 | `automation` | `AUTOMATION` | — |
| 可选 | `extra_options` | `STRING` | 文本 |
| 输出 1 | `sampler` | `SAMPLER` | 采样器 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
