# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ModelTimestepPatcher](#node-131) | `ModelTimestepPatcher` | 3 / 0 | `MODEL` |
| [AdvancedNoise](#node-132) | `AdvancedNoise` | 4 / 0 | `NOISE` |
| [LatentNoiseBatch\_fractal](#node-133) | `LatentNoiseBatch_fractal` | 5 / 3 | `LATENT` |
| [LatentNoiseBatch\_gaussian](#node-134) | `LatentNoiseBatch_gaussian` | 5 / 3 | `LATENT` |
| [LatentNoiseBatch\_gaussian\_channels](#node-135) | `LatentNoiseBatch_gaussian_channels` | 9 / 6 | `LATENT` |
| [LatentNoiseBatch\_perlin](#node-136) | `LatentNoiseBatch_perlin` | 5 / 1 | `LATENT` |
| [LatentNoised](#node-137) | `LatentNoised` | 9 / 2 | `LATENT` |
| [LatentNoiseList](#node-138) | `LatentNoiseList` | 5 / 2 | `LATENT` |
| [LayerPatcher](#node-139) | `LayerPatcher` | 5 / 0 | `MODEL` |
| [Conditioning Recast FP64](#node-140) | `Conditioning Recast FP64` | 1 / 1 | `CONDITIONING` |

<a name="node-131"></a>

### ModelTimestepPatcher

工作流标识 `ModelTimestepPatcher`　·　菜单 `RES4LYF/model_shift`

![ModelTimestepPatcher · 接线图](art/node-131.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `scaling` | `COMBO` | 下拉选项 |
| 必填 | `shift` | `FLOAT` | -100.0 ～ 100.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-132"></a>

### AdvancedNoise

工作流标识 `AdvancedNoise`　·　菜单 `RES4LYF/noise`

![AdvancedNoise · 接线图](art/node-132.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `alpha` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `k` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `noise_type` | `COMBO` | 下拉选项 |
| 输出 1 | `NOISE` | `NOISE` | — |

<a name="node-133"></a>

### LatentNoiseBatch\_fractal

工作流标识 `LatentNoiseBatch_fractal`　·　菜单 `RES4LYF/noise`

![LatentNoiseBatch_fractal · 接线图](art/node-133.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `alpha` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `k_flip` | `BOOLEAN` | 布尔值 |
| 必填 | `steps` | `INT` | -10000 ～ 10000 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `alphas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `ks` | `SIGMAS` | 噪声强度序列 |
| 可选 | `steps_` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-134"></a>

### LatentNoiseBatch\_gaussian

工作流标识 `LatentNoiseBatch_gaussian`　·　菜单 `RES4LYF/noise`

![LatentNoiseBatch_gaussian · 接线图](art/node-134.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `mean` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `std` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `steps` | `INT` | -10000 ～ 10000 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `means` | `SIGMAS` | 噪声强度序列 |
| 可选 | `stds` | `SIGMAS` | 噪声强度序列 |
| 可选 | `steps_` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-135"></a>

### LatentNoiseBatch\_gaussian\_channels

工作流标识 `LatentNoiseBatch_gaussian_channels`　·　菜单 `RES4LYF/noise`

![LatentNoiseBatch_gaussian_channels · 接线图](art/node-135.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `mean` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `mean_luminosity` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `mean_cyan_red` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `mean_lime_purple` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `mean_pattern_structure` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `std` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `steps` | `INT` | -10000 ～ 10000 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `means` | `SIGMAS` | 噪声强度序列 |
| 可选 | `mean_luminositys` | `SIGMAS` | 噪声强度序列 |
| 可选 | `mean_cyan_reds` | `SIGMAS` | 噪声强度序列 |
| 可选 | `mean_lime_purples` | `SIGMAS` | 噪声强度序列 |
| 可选 | `mean_pattern_structures` | `SIGMAS` | 噪声强度序列 |
| 可选 | `stds` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-136"></a>

### LatentNoiseBatch\_perlin

工作流标识 `LatentNoiseBatch_perlin`　·　菜单 `RES4LYF/noise`

![LatentNoiseBatch_perlin · 接线图](art/node-136.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `width` | `INT` | 8 ～ 16384 |
| 必填 | `height` | `INT` | 8 ～ 16384 |
| 必填 | `batch_size` | `INT` | 1 ～ 256 |
| 必填 | `detail_level` | `FLOAT` | -1 ～ 1.0 |
| 可选 | `details` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-137"></a>

### LatentNoised

工作流标识 `LatentNoised`　·　菜单 `RES4LYF/noise`

![LatentNoised · 接线图](art/node-137.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `add_noise` | `BOOLEAN` | 布尔值 |
| 必填 | `noise_is_latent` | `BOOLEAN` | 布尔值 |
| 必填 | `noise_type` | `COMBO` | 下拉选项 |
| 必填 | `alpha` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `k` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `noise_strength` | `FLOAT` | -20.0 ～ 20.0 |
| 必填 | `normalize` | `COMBO` | 下拉选项 |
| 可选 | `latent_noise` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `latent_noised` | `LATENT` | 潜空间样本 |

<a name="node-138"></a>

### LatentNoiseList

工作流标识 `LatentNoiseList`　·　菜单 `RES4LYF/noise`

![LatentNoiseList · 接线图](art/node-138.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `alpha` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `k_flip` | `BOOLEAN` | 布尔值 |
| 必填 | `steps` | `INT` | -10000 ～ 10000 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `alphas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `ks` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `latent_list` | `LATENT` | 列表 |

<a name="node-139"></a>

### LayerPatcher

工作流标识 `LayerPatcher`　·　菜单 `RES4LYF/patchers`

![LayerPatcher · 接线图](art/node-139.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `embedder` | `COMBO` | 下拉选项 |
| 必填 | `gates` | `COMBO` | 下拉选项 |
| 必填 | `last_layer` | `COMBO` | 下拉选项 |
| 必填 | `dtype` | `COMBO` | `bfloat16` / `float16` / `float32` / `float64` |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-140"></a>

### Conditioning Recast FP64

工作流标识 `Conditioning Recast FP64`　·　菜单 `RES4LYF/precision`

![Conditioning Recast FP64 · 接线图](art/node-140.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond_0` | `CONDITIONING` | 条件数据 |
| 可选 | `cond_1` | `CONDITIONING` | 条件数据 |
| 输出 1 | `cond_0_recast` | `CONDITIONING` | 条件数据 |
| 输出 2 | `cond_1_recast` | `CONDITIONING` | 条件数据 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)
