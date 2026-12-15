# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `ModelTimestepPatcher` · Menu `RES4LYF/model_shift`

![ModelTimestepPatcher · wiring diagram](../docs-cn/art/node-131.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `scaling` | `COMBO` | Dropdown |
| Required | `shift` | `FLOAT` | -100.0 to 100.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-132"></a>

### AdvancedNoise

Workflow ID `AdvancedNoise` · Menu `RES4LYF/noise`

![AdvancedNoise · wiring diagram](../docs-cn/art/node-132.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `alpha` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `k` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `noise_seed` | `INT` | Integer |
| Required | `noise_type` | `COMBO` | Dropdown |
| Output 1 | `NOISE` | `NOISE` | — |

<a name="node-133"></a>

### LatentNoiseBatch\_fractal

Workflow ID `LatentNoiseBatch_fractal` · Menu `RES4LYF/noise`

![LatentNoiseBatch_fractal · wiring diagram](../docs-cn/art/node-133.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `alpha` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `k_flip` | `BOOLEAN` | Boolean |
| Required | `steps` | `INT` | -10000 to 10000 |
| Required | `seed` | `INT` | Integer |
| Optional | `alphas` | `SIGMAS` | Sigma schedule |
| Optional | `ks` | `SIGMAS` | Sigma schedule |
| Optional | `steps_` | `SIGMAS` | Sigma schedule |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-134"></a>

### LatentNoiseBatch\_gaussian

Workflow ID `LatentNoiseBatch_gaussian` · Menu `RES4LYF/noise`

![LatentNoiseBatch_gaussian · wiring diagram](../docs-cn/art/node-134.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `mean` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `std` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `steps` | `INT` | -10000 to 10000 |
| Required | `seed` | `INT` | Integer |
| Optional | `means` | `SIGMAS` | Sigma schedule |
| Optional | `stds` | `SIGMAS` | Sigma schedule |
| Optional | `steps_` | `SIGMAS` | Sigma schedule |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-135"></a>

### LatentNoiseBatch\_gaussian\_channels

Workflow ID `LatentNoiseBatch_gaussian_channels` · Menu `RES4LYF/noise`

![LatentNoiseBatch_gaussian_channels · wiring diagram](../docs-cn/art/node-135.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `mean` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `mean_luminosity` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `mean_cyan_red` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `mean_lime_purple` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `mean_pattern_structure` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `std` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `steps` | `INT` | -10000 to 10000 |
| Required | `seed` | `INT` | Integer |
| Optional | `means` | `SIGMAS` | Sigma schedule |
| Optional | `mean_luminositys` | `SIGMAS` | Sigma schedule |
| Optional | `mean_cyan_reds` | `SIGMAS` | Sigma schedule |
| Optional | `mean_lime_purples` | `SIGMAS` | Sigma schedule |
| Optional | `mean_pattern_structures` | `SIGMAS` | Sigma schedule |
| Optional | `stds` | `SIGMAS` | Sigma schedule |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-136"></a>

### LatentNoiseBatch\_perlin

Workflow ID `LatentNoiseBatch_perlin` · Menu `RES4LYF/noise`

![LatentNoiseBatch_perlin · wiring diagram](../docs-cn/art/node-136.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Required | `width` | `INT` | 8 to 16384 |
| Required | `height` | `INT` | 8 to 16384 |
| Required | `batch_size` | `INT` | 1 to 256 |
| Required | `detail_level` | `FLOAT` | -1 to 1.0 |
| Optional | `details` | `SIGMAS` | Sigma schedule |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-137"></a>

### LatentNoised

Workflow ID `LatentNoised` · Menu `RES4LYF/noise`

![LatentNoised · wiring diagram](../docs-cn/art/node-137.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `add_noise` | `BOOLEAN` | Boolean |
| Required | `noise_is_latent` | `BOOLEAN` | Boolean |
| Required | `noise_type` | `COMBO` | Dropdown |
| Required | `alpha` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `k` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `noise_seed` | `INT` | Integer |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `noise_strength` | `FLOAT` | -20.0 to 20.0 |
| Required | `normalize` | `COMBO` | Dropdown |
| Optional | `latent_noise` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `latent_noised` | `LATENT` | Latent samples |

<a name="node-138"></a>

### LatentNoiseList

Workflow ID `LatentNoiseList` · Menu `RES4LYF/noise`

![LatentNoiseList · wiring diagram](../docs-cn/art/node-138.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `alpha` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `k_flip` | `BOOLEAN` | Boolean |
| Required | `steps` | `INT` | -10000 to 10000 |
| Required | `seed` | `INT` | Integer |
| Optional | `alphas` | `SIGMAS` | Sigma schedule |
| Optional | `ks` | `SIGMAS` | Sigma schedule |
| Output 1 | `latent_list` | `LATENT` | List |

<a name="node-139"></a>

### LayerPatcher

Workflow ID `LayerPatcher` · Menu `RES4LYF/patchers`

![LayerPatcher · wiring diagram](../docs-cn/art/node-139.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `embedder` | `COMBO` | Dropdown |
| Required | `gates` | `COMBO` | Dropdown |
| Required | `last_layer` | `COMBO` | Dropdown |
| Required | `dtype` | `COMBO` | `bfloat16` / `float16` / `float32` / `float64` |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-140"></a>

### Conditioning Recast FP64

Workflow ID `Conditioning Recast FP64` · Menu `RES4LYF/precision`

![Conditioning Recast FP64 · wiring diagram](../docs-cn/art/node-140.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `cond_0` | `CONDITIONING` | Conditioning |
| Optional | `cond_1` | `CONDITIONING` | Conditioning |
| Output 1 | `cond_0_recast` | `CONDITIONING` | Conditioning |
| Output 2 | `cond_1_recast` | `CONDITIONING` | Conditioning |

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)
