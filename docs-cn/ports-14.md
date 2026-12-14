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

```mermaid
flowchart LR
    N["ModelTimestepPatcher"]
    A["model · MODEL<br/>scaling · COMBO<br/>shift · FLOAT"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `scaling` | `COMBO` | 下拉选项 |
| 必填 | `shift` | `FLOAT` | -100.0 ～ 100.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-132"></a>

### AdvancedNoise

工作流标识 `AdvancedNoise`　·　菜单 `RES4LYF/noise`

```mermaid
flowchart LR
    N["AdvancedNoise"]
    A["alpha · FLOAT<br/>k · FLOAT<br/>noise_seed · INT<br/>noise_type · COMBO"] -->|必填| N
    N -->|输出| Z["NOISE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["LatentNoiseBatch_fractal"]
    A["latent · LATENT<br/>alpha · FLOAT<br/>k_flip · BOOLEAN<br/>steps · INT<br/>另有 1 项"] -->|必填| N
    B["alphas · SIGMAS<br/>ks · SIGMAS<br/>steps_ · SIGMAS"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["LatentNoiseBatch_gaussian"]
    A["latent · LATENT<br/>mean · FLOAT<br/>std · FLOAT<br/>steps · INT<br/>另有 1 项"] -->|必填| N
    B["means · SIGMAS<br/>stds · SIGMAS<br/>steps_ · SIGMAS"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["LatentNoiseBatch_gaussian_channels"]
    A["latent · LATENT<br/>mean · FLOAT<br/>mean_luminosity · FLOAT<br/>mean_cyan_red · FLOAT<br/>另有 5 项"] -->|必填| N
    B["means · SIGMAS<br/>mean_luminositys · SIGMAS<br/>mean_cyan_reds · SIGMAS<br/>mean_lime_purples · SIGMAS<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["LatentNoiseBatch_perlin"]
    A["seed · INT<br/>width · INT<br/>height · INT<br/>batch_size · INT<br/>另有 1 项"] -->|必填| N
    B["details · SIGMAS"] -->|可选| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["LatentNoised"]
    A["add_noise · BOOLEAN<br/>noise_is_latent · BOOLEAN<br/>noise_type · COMBO<br/>alpha · FLOAT<br/>另有 5 项"] -->|必填| N
    B["latent_noise · LATENT<br/>mask · MASK"] -->|可选| N
    N -->|输出| Z["latent_noised · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["LatentNoiseList"]
    A["latent · LATENT<br/>alpha · FLOAT<br/>k_flip · BOOLEAN<br/>steps · INT<br/>另有 1 项"] -->|必填| N
    B["alphas · SIGMAS<br/>ks · SIGMAS"] -->|可选| N
    N -->|输出| Z["latent_list · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["LayerPatcher"]
    A["model · MODEL<br/>embedder · COMBO<br/>gates · COMBO<br/>last_layer · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Conditioning Recast FP64"]
    A["cond_0 · CONDITIONING"] -->|必填| N
    B["cond_1 · CONDITIONING"] -->|可选| N
    N -->|输出| Z["cond_0_recast · CONDITIONING<br/>cond_1_recast · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `cond_0` | `CONDITIONING` | 条件数据 |
| 可选 | `cond_1` | `CONDITIONING` | 条件数据 |
| 输出 1 | `cond_0_recast` | `CONDITIONING` | 条件数据 |
| 输出 2 | `cond_1_recast` | `CONDITIONING` | 条件数据 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)
