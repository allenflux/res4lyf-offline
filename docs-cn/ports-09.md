# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Legacy2\_ClownsharKSampler](#node-81) | `ClownsharKSampler` | 16 / 7 | `LATENT` |
| [Legacy\_ClownSampler](#node-82) | `Legacy_ClownSampler` | 17 / 5 | `SAMPLER` |
| [Legacy\_ClownsharKSampler](#node-83) | `Legacy_ClownsharKSampler` | 18 / 6 | `LATENT` |
| [Legacy\_ClownsharKSamplerGuides](#node-84) | `Legacy_ClownsharKSamplerGuides` | 6 / 4 | `GUIDES` |
| [Legacy\_SharkSampler](#node-85) | `Legacy_SharkSampler` | 20 / 3 | `LATENT` |
| [Legacy2\_UltraSharkSampler](#node-86) | `UltraSharkSampler` | 15 / 2 | `LATENT` |
| [UltraSharkSampler Tiled](#node-87) | `UltraSharkSampler Tiled` | 22 / 4 | `LATENT` |
| [ClownModelLoader](#node-88) | `ClownModelLoader` | 8 / 0 | `MODEL` · `CLIP` · `VAE` |
| [FluxLoader](#node-89) | `FluxLoader` | 7 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [SD35Loader](#node-90) | `SD35Loader` | 6 / 0 | `MODEL` · `CLIP` · `VAE` |

<a name="node-81"></a>

### Legacy2\_ClownsharKSampler

工作流标识 `ClownsharKSampler`　·　菜单 `RES4LYF/legacy/samplers`

```mermaid
flowchart LR
    N["Legacy2_ClownsharKSampler"]
    A["model · MODEL<br/>noise_type_init · COMBO<br/>noise_type_sde · COMBO<br/>noise_mode_sde · COMBO<br/>另有 12 项"] -->|必填| N
    B["positive · CONDITIONING<br/>negative · CONDITIONING<br/>sigmas · SIGMAS<br/>latent_image · LATENT<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["output · LATENT<br/>denoised · LATENT<br/>sde_noise · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `noise_type_init` | `COMBO` | 下拉选项 |
| 必填 | `noise_type_sde` | `COMBO` | 下拉选项 |
| 必填 | `noise_mode_sde` | `COMBO` | 下拉选项 |
| 必填 | `eta` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `sampler_mode` | `COMBO` | 下拉选项 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `implicit_sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `implicit_steps` | `INT` | 0 ～ 10000 |
| 必填 | `denoise` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `denoise_alt` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `extra_options` | `STRING` | 文本 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `guides` | `GUIDES` | — |
| 可选 | `options` | `OPTIONS` | — |
| 可选 | `automation` | `AUTOMATION` | — |
| 输出 1 | `output` | `LATENT` | 潜空间样本 |
| 输出 2 | `denoised` | `LATENT` | 潜空间样本 |
| 输出 3 | `sde_noise` | `LATENT` | 潜空间样本 |

<a name="node-82"></a>

### Legacy\_ClownSampler

工作流标识 `Legacy_ClownSampler`　·　菜单 `RES4LYF/legacy/samplers`

```mermaid
flowchart LR
    N["Legacy_ClownSampler"]
    A["eta · FLOAT<br/>eta_var · FLOAT<br/>s_noise · FLOAT<br/>d_noise · FLOAT<br/>另有 13 项"] -->|必填| N
    B["latent_guide · LATENT<br/>latent_guide_inv · LATENT<br/>latent_guide_mask · MASK<br/>latent_guide_weights · SIGMAS<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["SAMPLER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `eta` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `eta_var` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `s_noise` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `d_noise` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `noise_mode` | `COMBO` | 下拉选项 |
| 必填 | `noise_sampler_type` | `COMBO` | 下拉选项 |
| 必填 | `alpha` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `k` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `rk_type` | `COMBO` | 下拉选项 |
| 必填 | `exp_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `multistep` | `BOOLEAN` | 布尔值 |
| 必填 | `implicit_steps` | `INT` | 0 ～ 100 |
| 必填 | `cfgpp` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `latent_guide_weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `guide_mode` | `COMBO` | 下拉选项 |
| 必填 | `rescale_floor` | `BOOLEAN` | 布尔值 |
| 可选 | `latent_guide` | `LATENT` | 潜空间样本 |
| 可选 | `latent_guide_inv` | `LATENT` | 潜空间样本 |
| 可选 | `latent_guide_mask` | `MASK` | 遮罩 |
| 可选 | `latent_guide_weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `sigmas_override` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `SAMPLER` | `SAMPLER` | 采样器 |

<a name="node-83"></a>

### Legacy\_ClownsharKSampler

工作流标识 `Legacy_ClownsharKSampler`　·　菜单 `RES4LYF/legacy/samplers`

```mermaid
flowchart LR
    N["Legacy_ClownsharKSampler"]
    A["model · MODEL<br/>noise_type_init · COMBO<br/>noise_type_sde · COMBO<br/>noise_mode_sde · COMBO<br/>另有 14 项"] -->|必填| N
    B["positive · CONDITIONING<br/>negative · CONDITIONING<br/>sigmas · SIGMAS<br/>latent_image · LATENT<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["output · LATENT<br/>denoised · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `noise_type_init` | `COMBO` | 下拉选项 |
| 必填 | `noise_type_sde` | `COMBO` | 下拉选项 |
| 必填 | `noise_mode_sde` | `COMBO` | 下拉选项 |
| 必填 | `eta` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `sampler_mode` | `COMBO` | 下拉选项 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `implicit_sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `implicit_steps` | `INT` | 0 ～ 10000 |
| 必填 | `denoise` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `denoise_alt` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `shift` | `FLOAT` | -1.0 ～ 100.0 |
| 必填 | `base_shift` | `FLOAT` | -1.0 ～ 100.0 |
| 必填 | `truncate_conditioning` | `COMBO` | 下拉选项 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `guides` | `GUIDES` | — |
| 可选 | `options` | `OPTIONS` | — |
| 输出 1 | `output` | `LATENT` | 潜空间样本 |
| 输出 2 | `denoised` | `LATENT` | 潜空间样本 |

<a name="node-84"></a>

### Legacy\_ClownsharKSamplerGuides

工作流标识 `Legacy_ClownsharKSamplerGuides`　·　菜单 `RES4LYF/legacy/samplers`

```mermaid
flowchart LR
    N["Legacy_ClownsharKSamplerGuides"]
    A["guide_mode · COMBO<br/>latent_guide_weight · FLOAT<br/>scheduler · COMBO<br/>steps · INT<br/>另有 2 项"] -->|必填| N
    B["latent_guide · LATENT<br/>latent_guide_inv · LATENT<br/>latent_guide_mask · MASK<br/>latent_guide_weights · SIGMAS"] -->|可选| N
    N -->|输出| Z["GUIDES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `guide_mode` | `COMBO` | 下拉选项 |
| 必填 | `latent_guide_weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `denoise` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `rescale_floor` | `BOOLEAN` | 布尔值 |
| 可选 | `latent_guide` | `LATENT` | 潜空间样本 |
| 可选 | `latent_guide_inv` | `LATENT` | 潜空间样本 |
| 可选 | `latent_guide_mask` | `MASK` | 遮罩 |
| 可选 | `latent_guide_weights` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `GUIDES` | `GUIDES` | — |

<a name="node-85"></a>

### Legacy\_SharkSampler

工作流标识 `Legacy_SharkSampler`　·　菜单 `RES4LYF/legacy/samplers`

```mermaid
flowchart LR
    N["Legacy_SharkSampler"]
    A["model · MODEL<br/>add_noise · BOOLEAN<br/>noise_normalize · BOOLEAN<br/>noise_stdev · FLOAT<br/>另有 16 项"] -->|必填| N
    B["sigmas · SIGMAS<br/>latent_noise · LATENT<br/>latent_noise_match · LATENT"] -->|可选| N
    N -->|输出| Z["output · LATENT<br/>denoised · LATENT<br/>output_fp64 · LATENT<br/>denoised_fp64 · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `add_noise` | `BOOLEAN` | 布尔值 |
| 必填 | `noise_normalize` | `BOOLEAN` | 布尔值 |
| 必填 | `noise_stdev` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `noise_mean` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `noise_is_latent` | `BOOLEAN` | 布尔值 |
| 必填 | `noise_type` | `COMBO` | 下拉选项 |
| 必填 | `alpha` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `k` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `sampler_mode` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `truncate_conditioning` | `COMBO` | 下拉选项 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `latent_noise` | `LATENT` | 潜空间样本 |
| 可选 | `latent_noise_match` | `LATENT` | 潜空间样本 |
| 输出 1 | `output` | `LATENT` | 潜空间样本 |
| 输出 2 | `denoised` | `LATENT` | 潜空间样本 |
| 输出 3 | `output_fp64` | `LATENT` | 潜空间样本 |
| 输出 4 | `denoised_fp64` | `LATENT` | 潜空间样本 |

<a name="node-86"></a>

### Legacy2\_UltraSharkSampler

工作流标识 `UltraSharkSampler`　·　菜单 `RES4LYF/legacy/samplers/UltraCascade`

```mermaid
flowchart LR
    N["Legacy2_UltraSharkSampler"]
    A["model · MODEL<br/>add_noise · BOOLEAN<br/>normalize_noise · BOOLEAN<br/>noise_type · COMBO<br/>另有 11 项"] -->|必填| N
    B["guide · LATENT<br/>guide_weights · SIGMAS"] -->|可选| N
    N -->|输出| Z["output · LATENT<br/>denoised_output · LATENT<br/>latent_batch · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `add_noise` | `BOOLEAN` | 布尔值 |
| 必填 | `normalize_noise` | `BOOLEAN` | 布尔值 |
| 必填 | `noise_type` | `COMBO` | 下拉选项 |
| 必填 | `alpha` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `k` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `guide_type` | `COMBO` | 下拉选项 |
| 必填 | `guide_weight` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `guide` | `LATENT` | 潜空间样本 |
| 可选 | `guide_weights` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `output` | `LATENT` | 潜空间样本 |
| 输出 2 | `denoised_output` | `LATENT` | 潜空间样本 |
| 输出 3 | `latent_batch` | `LATENT` | 潜空间样本 |

<a name="node-87"></a>

### UltraSharkSampler Tiled

工作流标识 `UltraSharkSampler Tiled`　·　菜单 `RES4LYF/legacy/samplers/ultracascade`

```mermaid
flowchart LR
    N["UltraSharkSampler Tiled"]
    A["add_noise · BOOLEAN<br/>noise_is_latent · BOOLEAN<br/>noise_type · COMBO<br/>alpha · FLOAT<br/>另有 18 项"] -->|必填| N
    B["latent_noise · LATENT<br/>guide · LATENT<br/>guide_weights · SIGMAS<br/>image_cv · IMAGE"] -->|可选| N
    N -->|输出| Z["LATENT"]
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
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `guide_type` | `COMBO` | 下拉选项 |
| 必填 | `guide_weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `tile_width` | `INT` | 2 ～ 16384 |
| 必填 | `tile_height` | `INT` | 2 ～ 16384 |
| 必填 | `tiling_strategy` | `COMBO` | 下拉选项 |
| 必填 | `max_tile_batch_size` | `INT` | 1 ～ 256 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `sampler` | `SAMPLER` | 采样器 |
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `clip_name` | `COMBO` | 下拉选项 |
| 必填 | `strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `noise_augment` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `latent_noise` | `LATENT` | 潜空间样本 |
| 可选 | `guide` | `LATENT` | 潜空间样本 |
| 可选 | `guide_weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `image_cv` | `IMAGE` | 图像批次 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-88"></a>

### ClownModelLoader

工作流标识 `ClownModelLoader`　·　菜单 `RES4LYF/loaders`

```mermaid
flowchart LR
    N["ClownModelLoader"]
    A["model_name · COMBO<br/>weight_dtype · COMBO<br/>clip_name1_opt · COMBO<br/>clip_name2_opt · COMBO<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>vae · VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `weight_dtype` | `COMBO` | 下拉选项 |
| 必填 | `clip_name1_opt` | `COMBO` | 下拉选项 |
| 必填 | `clip_name2_opt` | `COMBO` | 下拉选项 |
| 必填 | `clip_name3_opt` | `COMBO` | 下拉选项 |
| 必填 | `clip_name4_opt` | `COMBO` | 下拉选项 |
| 必填 | `clip_type` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |

<a name="node-89"></a>

### FluxLoader

工作流标识 `FluxLoader`　·　菜单 `RES4LYF/loaders`

```mermaid
flowchart LR
    N["FluxLoader"]
    A["model_name · COMBO<br/>weight_dtype · COMBO<br/>clip_name1 · COMBO<br/>clip_name2_opt · COMBO<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>clip_vision · CLIP_VISION<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `weight_dtype` | `COMBO` | 下拉选项 |
| 必填 | `clip_name1` | `COMBO` | 下拉选项 |
| 必填 | `clip_name2_opt` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 必填 | `clip_vision_name` | `COMBO` | 下拉选项 |
| 必填 | `style_model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |
| 输出 4 | `clip_vision` | `CLIP_VISION` | — |
| 输出 5 | `style_model` | `STYLE_MODEL` | — |

<a name="node-90"></a>

### SD35Loader

工作流标识 `SD35Loader`　·　菜单 `RES4LYF/loaders`

```mermaid
flowchart LR
    N["SD35Loader"]
    A["model_name · COMBO<br/>weight_dtype · COMBO<br/>clip_name1 · COMBO<br/>clip_name2_opt · COMBO<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>clip · CLIP<br/>vae · VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `weight_dtype` | `COMBO` | 下拉选项 |
| 必填 | `clip_name1` | `COMBO` | 下拉选项 |
| 必填 | `clip_name2_opt` | `COMBO` | 下拉选项 |
| 必填 | `clip_name3_opt` | `COMBO` | 下拉选项 |
| 必填 | `vae_name` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `clip` | `CLIP` | 文本编码器 |
| 输出 3 | `vae` | `VAE` | 图像编解码器 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)
