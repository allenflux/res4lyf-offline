# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LatentBatch\_channels](#node-61) | `LatentBatch_channels` | 6 / 4 | `LATENT` |
| [LatentBatch\_channels\_16](#node-62) | `LatentBatch_channels_16` | 18 / 16 | `LATENT` |
| [LatentPhaseMagnitude](#node-63) | `LatentPhaseMagnitude` | 21 / 10 | `LATENT` |
| [LatentPhaseMagnitudeMultiply](#node-64) | `LatentPhaseMagnitudeMultiply` | 11 / 8 | `LATENT` |
| [LatentPhaseMagnitudeOffset](#node-65) | `LatentPhaseMagnitudeOffset` | 11 / 8 | `LATENT` |
| [LatentPhaseMagnitudePower](#node-66) | `LatentPhaseMagnitudePower` | 11 / 8 | `LATENT` |
| [LatentUpscaleWithVAE](#node-67) | `LatentUpscaleWithVAE` | 4 / 0 | `LATENT` |
| [Legacy2\_ClownInpaint](#node-68) | `ClownInpaint` | 6 / 8 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [Legacy2\_ClownInpaintSimple](#node-69) | `ClownInpaintSimple` | 3 / 5 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [Legacy2\_ClownsharKSamplerAutomation](#node-70) | `ClownsharKSamplerAutomation` | 0 / 3 | `AUTOMATION` |

<a name="node-61"></a>

### LatentBatch\_channels

工作流标识 `LatentBatch_channels`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["LatentBatch_channels"]
    A["latent · LATENT<br/>mode · COMBO<br/>luminosity · FLOAT<br/>cyan_red · FLOAT<br/>另有 2 项"] -->|必填| N
    B["luminositys · SIGMAS<br/>cyan_reds · SIGMAS<br/>lime_purples · SIGMAS<br/>pattern_structures · SIGMAS"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `mode` | `COMBO` | `offset` / `multiply` / `power` |
| 必填 | `luminosity` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `cyan_red` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `lime_purple` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `pattern_structure` | `FLOAT` | -10000.0 ～ 10000.0 |
| 可选 | `luminositys` | `SIGMAS` | 噪声强度序列 |
| 可选 | `cyan_reds` | `SIGMAS` | 噪声强度序列 |
| 可选 | `lime_purples` | `SIGMAS` | 噪声强度序列 |
| 可选 | `pattern_structures` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-62"></a>

### LatentBatch\_channels\_16

工作流标识 `LatentBatch_channels_16`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["LatentBatch_channels_16"]
    A["latent · LATENT<br/>mode · COMBO<br/>chan_1 · FLOAT<br/>chan_2 · FLOAT<br/>另有 14 项"] -->|必填| N
    B["chan_1s · SIGMAS<br/>chan_2s · SIGMAS<br/>chan_3s · SIGMAS<br/>chan_4s · SIGMAS<br/>另有 12 项"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `mode` | `COMBO` | `offset` / `multiply` / `power` |
| 必填 | `chan_1` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_2` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_3` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_4` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_5` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_6` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_7` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_8` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_9` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_10` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_11` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_12` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_13` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_14` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_15` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `chan_16` | `FLOAT` | -10000.0 ～ 10000.0 |
| 可选 | `chan_1s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_2s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_3s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_4s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_5s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_6s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_7s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_8s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_9s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_10s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_11s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_12s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_13s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_14s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_15s` | `SIGMAS` | 噪声强度序列 |
| 可选 | `chan_16s` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-63"></a>

### LatentPhaseMagnitude

工作流标识 `LatentPhaseMagnitude`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["LatentPhaseMagnitude"]
    A["latent_0_batch · LATENT<br/>latent_1_batch · LATENT<br/>phase_mix_power · FLOAT<br/>magnitude_mix_power · FLOAT<br/>另有 17 项"] -->|必填| N
    B["phase_mix_powers · SIGMAS<br/>magnitude_mix_powers · SIGMAS<br/>phase_luminositys · SIGMAS<br/>phase_cyan_reds · SIGMAS<br/>另有 6 项"] -->|可选| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_0_batch` | `LATENT` | 潜空间样本 |
| 必填 | `latent_1_batch` | `LATENT` | 潜空间样本 |
| 必填 | `phase_mix_power` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_mix_power` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `phase_luminosity` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `phase_cyan_red` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `phase_lime_purple` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `phase_pattern_structure` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_luminosity` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_cyan_red` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_lime_purple` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_pattern_structure` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `latent_0_normal` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_1_normal` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_out_normal` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_0_stdize` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_1_stdize` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_out_stdize` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_0_meancenter` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_1_meancenter` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_out_meancenter` | `BOOLEAN` | 布尔值 |
| 可选 | `phase_mix_powers` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_mix_powers` | `SIGMAS` | 噪声强度序列 |
| 可选 | `phase_luminositys` | `SIGMAS` | 噪声强度序列 |
| 可选 | `phase_cyan_reds` | `SIGMAS` | 噪声强度序列 |
| 可选 | `phase_lime_purples` | `SIGMAS` | 噪声强度序列 |
| 可选 | `phase_pattern_structures` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_luminositys` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_cyan_reds` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_lime_purples` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_pattern_structures` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-64"></a>

### LatentPhaseMagnitudeMultiply

工作流标识 `LatentPhaseMagnitudeMultiply`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["LatentPhaseMagnitudeMultiply"]
    A["latent_0_batch · LATENT<br/>phase_luminosity · FLOAT<br/>phase_cyan_red · FLOAT<br/>phase_lime_purple · FLOAT<br/>另有 7 项"] -->|必填| N
    B["phase_luminositys · SIGMAS<br/>phase_cyan_reds · SIGMAS<br/>phase_lime_purples · SIGMAS<br/>phase_pattern_structures · SIGMAS<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_0_batch` | `LATENT` | 潜空间样本 |
| 必填 | `phase_luminosity` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `phase_cyan_red` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `phase_lime_purple` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `phase_pattern_structure` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_luminosity` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_cyan_red` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_lime_purple` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_pattern_structure` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `latent_0_normal` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_out_normal` | `BOOLEAN` | 布尔值 |
| 可选 | `phase_luminositys` | `SIGMAS` | 噪声强度序列 |
| 可选 | `phase_cyan_reds` | `SIGMAS` | 噪声强度序列 |
| 可选 | `phase_lime_purples` | `SIGMAS` | 噪声强度序列 |
| 可选 | `phase_pattern_structures` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_luminositys` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_cyan_reds` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_lime_purples` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_pattern_structures` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-65"></a>

### LatentPhaseMagnitudeOffset

工作流标识 `LatentPhaseMagnitudeOffset`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["LatentPhaseMagnitudeOffset"]
    A["latent_0_batch · LATENT<br/>phase_luminosity · FLOAT<br/>phase_cyan_red · FLOAT<br/>phase_lime_purple · FLOAT<br/>另有 7 项"] -->|必填| N
    B["phase_luminositys · SIGMAS<br/>phase_cyan_reds · SIGMAS<br/>phase_lime_purples · SIGMAS<br/>phase_pattern_structures · SIGMAS<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_0_batch` | `LATENT` | 潜空间样本 |
| 必填 | `phase_luminosity` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `phase_cyan_red` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `phase_lime_purple` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `phase_pattern_structure` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_luminosity` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_cyan_red` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_lime_purple` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_pattern_structure` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `latent_0_normal` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_out_normal` | `BOOLEAN` | 布尔值 |
| 可选 | `phase_luminositys` | `SIGMAS` | 噪声强度序列 |
| 可选 | `phase_cyan_reds` | `SIGMAS` | 噪声强度序列 |
| 可选 | `phase_lime_purples` | `SIGMAS` | 噪声强度序列 |
| 可选 | `phase_pattern_structures` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_luminositys` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_cyan_reds` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_lime_purples` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_pattern_structures` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-66"></a>

### LatentPhaseMagnitudePower

工作流标识 `LatentPhaseMagnitudePower`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["LatentPhaseMagnitudePower"]
    A["latent_0_batch · LATENT<br/>phase_luminosity · FLOAT<br/>phase_cyan_red · FLOAT<br/>phase_lime_purple · FLOAT<br/>另有 7 项"] -->|必填| N
    B["phase_luminositys · SIGMAS<br/>phase_cyan_reds · SIGMAS<br/>phase_lime_purples · SIGMAS<br/>phase_pattern_structures · SIGMAS<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_0_batch` | `LATENT` | 潜空间样本 |
| 必填 | `phase_luminosity` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `phase_cyan_red` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `phase_lime_purple` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `phase_pattern_structure` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_luminosity` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_cyan_red` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_lime_purple` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `magnitude_pattern_structure` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `latent_0_normal` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_out_normal` | `BOOLEAN` | 布尔值 |
| 可选 | `phase_luminositys` | `SIGMAS` | 噪声强度序列 |
| 可选 | `phase_cyan_reds` | `SIGMAS` | 噪声强度序列 |
| 可选 | `phase_lime_purples` | `SIGMAS` | 噪声强度序列 |
| 可选 | `phase_pattern_structures` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_luminositys` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_cyan_reds` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_lime_purples` | `SIGMAS` | 噪声强度序列 |
| 可选 | `magnitude_pattern_structures` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-67"></a>

### LatentUpscaleWithVAE

工作流标识 `LatentUpscaleWithVAE`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["LatentUpscaleWithVAE"]
    A["latent · LATENT<br/>width · INT<br/>height · INT<br/>vae · VAE"] -->|必填| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `width` | `INT` | 8 ～ 1048576 |
| 必填 | `height` | `INT` | 8 ～ 1048576 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-68"></a>

### Legacy2\_ClownInpaint

工作流标识 `ClownInpaint`　·　菜单 `RES4LYF/legacy/sampler_extensions`

```mermaid
flowchart LR
    N["Legacy2_ClownInpaint"]
    A["guide_weight · FLOAT<br/>guide_weight_bkg · FLOAT<br/>guide_weight_scheduler · COMBO<br/>guide_weight_scheduler_bkg · COMBO<br/>另有 2 项"] -->|必填| N
    B["model · MODEL<br/>positive_inpaint · CONDITIONING<br/>positive_bkg · CONDITIONING<br/>negative · CONDITIONING<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>latent · LATENT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `guide_weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `guide_weight_bkg` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `guide_weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `guide_weight_scheduler_bkg` | `COMBO` | 下拉选项 |
| 必填 | `guide_end_step` | `INT` | 1 ～ 10000 |
| 必填 | `guide_bkg_end_step` | `INT` | 1 ～ 10000 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `positive_inpaint` | `CONDITIONING` | 条件数据 |
| 可选 | `positive_bkg` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `guide_weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `guide_weights_bkg` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 4 | `latent` | `LATENT` | 潜空间样本 |
| 输出 5 | `guides` | `GUIDES` | — |

<a name="node-69"></a>

### Legacy2\_ClownInpaintSimple

工作流标识 `ClownInpaintSimple`　·　菜单 `RES4LYF/legacy/sampler_extensions`

```mermaid
flowchart LR
    N["Legacy2_ClownInpaintSimple"]
    A["guide_weight · FLOAT<br/>guide_weight_scheduler · COMBO<br/>guide_end_step · INT"] -->|必填| N
    B["model · MODEL<br/>positive_inpaint · CONDITIONING<br/>negative · CONDITIONING<br/>latent_image · LATENT<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>latent · LATENT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `guide_weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `guide_weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `guide_end_step` | `INT` | 1 ～ 10000 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `positive_inpaint` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `latent_image` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 4 | `latent` | `LATENT` | 潜空间样本 |
| 输出 5 | `guides` | `GUIDES` | — |

<a name="node-70"></a>

### Legacy2\_ClownsharKSamplerAutomation

工作流标识 `ClownsharKSamplerAutomation`　·　菜单 `RES4LYF/legacy/sampler_extensions`

```mermaid
flowchart LR
    N["Legacy2_ClownsharKSamplerAutomation"]
    B["etas · SIGMAS<br/>s_noises · SIGMAS<br/>unsample_resample_scales · SIGMAS"] -->|可选| N
    N -->|输出| Z["automation · AUTOMATION"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `etas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `s_noises` | `SIGMAS` | 噪声强度序列 |
| 可选 | `unsample_resample_scales` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `automation` | `AUTOMATION` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
