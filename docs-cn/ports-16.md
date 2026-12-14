# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ClownGuide\_FrequencySeparation](#node-151) | `ClownGuide_FrequencySeparation` | 9 / 1 | `GUIDES` |
| [ClownGuide\_Style\_EdgeWidth](#node-152) | `ClownGuide_Style_EdgeWidth` | 1 / 1 | `GUIDES` |
| [ClownGuide\_Style\_TileSize](#node-153) | `ClownGuide_Style_TileSize` | 3 / 1 | `GUIDES` |
| [ClownGuide\_StyleNorm\_Advanced\_HiDream](#node-154) | `ClownGuide_StyleNorm_Advanced_HiDream` | 56 / 4 | `GUIDES` |
| [ClownGuides](#node-155) | `ClownGuides_Beta` | 14 / 5 | `GUIDES` |
| [ClownGuides Sync](#node-156) | `ClownGuides_Sync` | 17 / 7 | `GUIDES` |
| [ClownGuides Sync\_Advanced](#node-157) | `ClownGuides_Sync_Advanced` | 61 / 20 | `GUIDES` |
| [ClownGuides VideoAudio Mask](#node-158) | `ClownGuides_VideoAudioMask` | 9 / 1 | `MASK` |
| [ClownGuidesAB](#node-159) | `ClownGuidesAB_Beta` | 14 / 6 | `GUIDES` |
| [ClownStyle\_Attn\_MMDiT](#node-160) | `ClownStyle_Attn_MMDiT` | 14 / 2 | `BLOCKS` |

<a name="node-151"></a>

### ClownGuide\_FrequencySeparation

工作流标识 `ClownGuide_FrequencySeparation`　·　菜单 `RES4LYF/sampler_extensions`

```mermaid
flowchart LR
    N["ClownGuide_FrequencySeparation"]
    A["apply_to · COMBO<br/>method · COMBO<br/>sigma · FLOAT<br/>kernel_size · INT<br/>另有 5 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["guides · GUIDES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `apply_to` | `COMBO` | 下拉选项 |
| 必填 | `method` | `COMBO` | `gaussian` / `gaussian_pw` / `median` / `median_pw` |
| 必填 | `sigma` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `kernel_size` | `INT` | 1 ～ 11111 |
| 必填 | `inner_kernel_size` | `INT` | 1 ～ 11111 |
| 必填 | `stride` | `INT` | 1 ～ 11111 |
| 必填 | `lowpass_weight` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `highpass_weight` | `FLOAT` | -10000.0 ～ 10000.0 |
| 必填 | `guides` | `GUIDES` | — |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-152"></a>

### ClownGuide\_Style\_EdgeWidth

工作流标识 `ClownGuide_Style_EdgeWidth`　·　菜单 `RES4LYF/sampler_extensions`

```mermaid
flowchart LR
    N["ClownGuide_Style_EdgeWidth"]
    A["edge_width · INT"] -->|必填| N
    B["guides · GUIDES"] -->|可选| N
    N -->|输出| Z["guides · GUIDES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `edge_width` | `INT` | 1 ～ 10000 |
| 可选 | `guides` | `GUIDES` | — |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-153"></a>

### ClownGuide\_Style\_TileSize

工作流标识 `ClownGuide_Style_TileSize`　·　菜单 `RES4LYF/sampler_extensions`

```mermaid
flowchart LR
    N["ClownGuide_Style_TileSize"]
    A["height · INT<br/>width · INT<br/>padding · INT"] -->|必填| N
    B["guides · GUIDES"] -->|可选| N
    N -->|输出| Z["guides · GUIDES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `height` | `INT` | 16 ～ 10000 |
| 必填 | `width` | `INT` | 16 ～ 10000 |
| 必填 | `padding` | `INT` | 0 ～ 10000 |
| 可选 | `guides` | `GUIDES` | — |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-154"></a>

### ClownGuide\_StyleNorm\_Advanced\_HiDream

工作流标识 `ClownGuide_StyleNorm_Advanced_HiDream`　·　菜单 `RES4LYF/sampler_extensions`

```mermaid
flowchart LR
    N["ClownGuide_StyleNorm_Advanced_HiDream"]
    A["weight · FLOAT<br/>weight_scheduler · COMBO<br/>double_blocks · STRING<br/>double_weights · STRING<br/>另有 52 项"] -->|必填| N
    B["guide · LATENT<br/>mask · MASK<br/>weights · SIGMAS<br/>guides · GUIDES"] -->|可选| N
    N -->|输出| Z["guides · GUIDES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `weight` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `weight_scheduler` | `COMBO` | 下拉选项 |
| 必填 | `double_blocks` | `STRING` | 文本 |
| 必填 | `double_weights` | `STRING` | 文本 |
| 必填 | `single_blocks` | `STRING` | 文本 |
| 必填 | `single_weights` | `STRING` | 文本 |
| 必填 | `mode` | `COMBO` | `scattersort` / `AdaIN` |
| 必填 | `noise_mode` | `COMBO` | 下拉选项 |
| 必填 | `ff_1` | `BOOLEAN` | 布尔值 |
| 必填 | `ff_1_silu` | `BOOLEAN` | 布尔值 |
| 必填 | `ff_3` | `BOOLEAN` | 布尔值 |
| 必填 | `ff_13` | `BOOLEAN` | 布尔值 |
| 必填 | `ff_2` | `BOOLEAN` | 布尔值 |
| 必填 | `moe_gate` | `BOOLEAN` | 布尔值 |
| 必填 | `topk_weight` | `BOOLEAN` | 布尔值 |
| 必填 | `moe_ff_1` | `BOOLEAN` | 布尔值 |
| 必填 | `moe_ff_1_silu` | `BOOLEAN` | 布尔值 |
| 必填 | `moe_ff_3` | `BOOLEAN` | 布尔值 |
| 必填 | `moe_ff_13` | `BOOLEAN` | 布尔值 |
| 必填 | `moe_ff_2` | `BOOLEAN` | 布尔值 |
| 必填 | `moe_sum` | `BOOLEAN` | 布尔值 |
| 必填 | `moe_out` | `BOOLEAN` | 布尔值 |
| 必填 | `double_img_io` | `BOOLEAN` | 布尔值 |
| 必填 | `double_img_norm0` | `BOOLEAN` | 布尔值 |
| 必填 | `double_img_attn` | `BOOLEAN` | 布尔值 |
| 必填 | `double_img_attn_gated` | `BOOLEAN` | 布尔值 |
| 必填 | `double_img` | `BOOLEAN` | 布尔值 |
| 必填 | `double_img_norm1` | `BOOLEAN` | 布尔值 |
| 必填 | `double_img_ff_i` | `BOOLEAN` | 布尔值 |
| 必填 | `double_txt_io` | `BOOLEAN` | 布尔值 |
| 必填 | `double_txt_norm0` | `BOOLEAN` | 布尔值 |
| 必填 | `double_txt_attn` | `BOOLEAN` | 布尔值 |
| 必填 | `double_txt_attn_gated` | `BOOLEAN` | 布尔值 |
| 必填 | `double_txt` | `BOOLEAN` | 布尔值 |
| 必填 | `double_txt_norm1` | `BOOLEAN` | 布尔值 |
| 必填 | `double_txt_ff_t` | `BOOLEAN` | 布尔值 |
| 必填 | `single_img_io` | `BOOLEAN` | 布尔值 |
| 必填 | `single_img_norm0` | `BOOLEAN` | 布尔值 |
| 必填 | `single_img_attn` | `BOOLEAN` | 布尔值 |
| 必填 | `single_img_attn_gated` | `BOOLEAN` | 布尔值 |
| 必填 | `single_img` | `BOOLEAN` | 布尔值 |
| 必填 | `single_img_norm1` | `BOOLEAN` | 布尔值 |
| 必填 | `single_img_ff_i` | `BOOLEAN` | 布尔值 |
| 必填 | `attn_img_q_norm` | `BOOLEAN` | 布尔值 |
| 必填 | `attn_img_k_norm` | `BOOLEAN` | 布尔值 |
| 必填 | `attn_img_v_norm` | `BOOLEAN` | 布尔值 |
| 必填 | `attn_txt_q_norm` | `BOOLEAN` | 布尔值 |
| 必填 | `attn_txt_k_norm` | `BOOLEAN` | 布尔值 |
| 必填 | `attn_txt_v_norm` | `BOOLEAN` | 布尔值 |
| 必填 | `attn_img_double` | `BOOLEAN` | 布尔值 |
| 必填 | `attn_txt_double` | `BOOLEAN` | 布尔值 |
| 必填 | `attn_img_single` | `BOOLEAN` | 布尔值 |
| 必填 | `proj_out` | `BOOLEAN` | 布尔值 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | -1 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `guide` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `weights` | `SIGMAS` | 噪声强度序列 |
| 可选 | `guides` | `GUIDES` | — |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-155"></a>

### ClownGuides

工作流标识 `ClownGuides_Beta`　·　菜单 `RES4LYF/sampler_extensions`

```mermaid
flowchart LR
    N["ClownGuides"]
    A["guide_mode · COMBO<br/>channelwise_mode · BOOLEAN<br/>projection_mode · BOOLEAN<br/>weight_masked · FLOAT<br/>另有 10 项"] -->|必填| N
    B["guide_masked · LATENT<br/>guide_unmasked · LATENT<br/>mask · MASK<br/>weights_masked · SIGMAS<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["guides · GUIDES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `guide_mode` | `COMBO` | 下拉选项 |
| 必填 | `channelwise_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `projection_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `weight_masked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `weight_unmasked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `cutoff_masked` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `cutoff_unmasked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `weight_scheduler_masked` | `COMBO` | 下拉选项 |
| 必填 | `weight_scheduler_unmasked` | `COMBO` | 下拉选项 |
| 必填 | `start_step_masked` | `INT` | 0 ～ 10000 |
| 必填 | `start_step_unmasked` | `INT` | 0 ～ 10000 |
| 必填 | `end_step_masked` | `INT` | -1 ～ 10000 |
| 必填 | `end_step_unmasked` | `INT` | -1 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `guide_masked` | `LATENT` | 潜空间样本 |
| 可选 | `guide_unmasked` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `weights_masked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `weights_unmasked` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-156"></a>

### ClownGuides Sync

工作流标识 `ClownGuides_Sync`　·　菜单 `RES4LYF/sampler_extensions`

```mermaid
flowchart LR
    N["ClownGuides Sync"]
    A["weight_masked · FLOAT<br/>weight_unmasked · FLOAT<br/>weight_scheduler_masked · COMBO<br/>weight_scheduler_unmasked · COMBO<br/>另有 13 项"] -->|必填| N
    B["guide_masked · LATENT<br/>guide_unmasked · LATENT<br/>mask · MASK<br/>weights_masked · SIGMAS<br/>另有 3 项"] -->|可选| N
    N -->|输出| Z["guides · GUIDES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `weight_masked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `weight_unmasked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `weight_scheduler_masked` | `COMBO` | 下拉选项 |
| 必填 | `weight_scheduler_unmasked` | `COMBO` | 下拉选项 |
| 必填 | `weight_start_step_masked` | `INT` | 0 ～ 10000 |
| 必填 | `weight_start_step_unmasked` | `INT` | 0 ～ 10000 |
| 必填 | `weight_end_step_masked` | `INT` | -1 ～ 10000 |
| 必填 | `weight_end_step_unmasked` | `INT` | -1 ～ 10000 |
| 必填 | `sync_masked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `sync_unmasked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `sync_scheduler_masked` | `COMBO` | 下拉选项 |
| 必填 | `sync_scheduler_unmasked` | `COMBO` | 下拉选项 |
| 必填 | `sync_start_step_masked` | `INT` | 0 ～ 10000 |
| 必填 | `sync_start_step_unmasked` | `INT` | 0 ～ 10000 |
| 必填 | `sync_end_step_masked` | `INT` | -1 ～ 10000 |
| 必填 | `sync_end_step_unmasked` | `INT` | -1 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `guide_masked` | `LATENT` | 潜空间样本 |
| 可选 | `guide_unmasked` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `weights_masked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `weights_unmasked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `syncs_masked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `syncs_unmasked` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-157"></a>

### ClownGuides Sync\_Advanced

工作流标识 `ClownGuides_Sync_Advanced`　·　菜单 `RES4LYF/sampler_extensions`

```mermaid
flowchart LR
    N["ClownGuides Sync_Advanced"]
    A["weight_masked · FLOAT<br/>weight_unmasked · FLOAT<br/>weight_scheduler_masked · COMBO<br/>weight_scheduler_unmasked · COMBO<br/>另有 57 项"] -->|必填| N
    B["guide_masked · LATENT<br/>guide_unmasked · LATENT<br/>mask · MASK<br/>mask_sync · MASK<br/>另有 16 项"] -->|可选| N
    N -->|输出| Z["guides · GUIDES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `weight_masked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `weight_unmasked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `weight_scheduler_masked` | `COMBO` | 下拉选项 |
| 必填 | `weight_scheduler_unmasked` | `COMBO` | 下拉选项 |
| 必填 | `weight_start_step_masked` | `INT` | 0 ～ 10000 |
| 必填 | `weight_start_step_unmasked` | `INT` | 0 ～ 10000 |
| 必填 | `weight_end_step_masked` | `INT` | -1 ～ 10000 |
| 必填 | `weight_end_step_unmasked` | `INT` | -1 ～ 10000 |
| 必填 | `sync_masked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `sync_unmasked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `sync_scheduler_masked` | `COMBO` | 下拉选项 |
| 必填 | `sync_scheduler_unmasked` | `COMBO` | 下拉选项 |
| 必填 | `sync_start_step_masked` | `INT` | 0 ～ 10000 |
| 必填 | `sync_start_step_unmasked` | `INT` | 0 ～ 10000 |
| 必填 | `sync_end_step_masked` | `INT` | -1 ～ 10000 |
| 必填 | `sync_end_step_unmasked` | `INT` | -1 ～ 10000 |
| 必填 | `drift_x_data` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `drift_x_sync` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `drift_x_masked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `drift_x_unmasked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `drift_x_scheduler_masked` | `COMBO` | 下拉选项 |
| 必填 | `drift_x_scheduler_unmasked` | `COMBO` | 下拉选项 |
| 必填 | `drift_x_start_step_masked` | `INT` | 0 ～ 10000 |
| 必填 | `drift_x_start_step_unmasked` | `INT` | 0 ～ 10000 |
| 必填 | `drift_x_end_step_masked` | `INT` | -1 ～ 10000 |
| 必填 | `drift_x_end_step_unmasked` | `INT` | -1 ～ 10000 |
| 必填 | `drift_y_data` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `drift_y_sync` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `drift_y_guide` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `drift_y_masked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `drift_y_unmasked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `drift_y_scheduler_masked` | `COMBO` | 下拉选项 |
| 必填 | `drift_y_scheduler_unmasked` | `COMBO` | 下拉选项 |
| 必填 | `drift_y_start_step_masked` | `INT` | 0 ～ 10000 |
| 必填 | `drift_y_start_step_unmasked` | `INT` | 0 ～ 10000 |
| 必填 | `drift_y_end_step_masked` | `INT` | -1 ～ 10000 |
| 必填 | `drift_y_end_step_unmasked` | `INT` | -1 ～ 10000 |
| 必填 | `lure_x_masked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `lure_x_unmasked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `lure_x_scheduler_masked` | `COMBO` | 下拉选项 |
| 必填 | `lure_x_scheduler_unmasked` | `COMBO` | 下拉选项 |
| 必填 | `lure_x_start_step_masked` | `INT` | 0 ～ 10000 |
| 必填 | `lure_x_start_step_unmasked` | `INT` | 0 ～ 10000 |
| 必填 | `lure_x_end_step_masked` | `INT` | -1 ～ 10000 |
| 必填 | `lure_x_end_step_unmasked` | `INT` | -1 ～ 10000 |
| 必填 | `lure_y_masked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `lure_y_unmasked` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `lure_y_scheduler_masked` | `COMBO` | 下拉选项 |
| 必填 | `lure_y_scheduler_unmasked` | `COMBO` | 下拉选项 |
| 必填 | `lure_y_start_step_masked` | `INT` | 0 ～ 10000 |
| 必填 | `lure_y_start_step_unmasked` | `INT` | 0 ～ 10000 |
| 必填 | `lure_y_end_step_masked` | `INT` | -1 ～ 10000 |
| 必填 | `lure_y_end_step_unmasked` | `INT` | -1 ～ 10000 |
| 必填 | `lure_iter` | `INT` | 0 ～ 10000 |
| 必填 | `lure_sequence` | `COMBO` | 下拉选项 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `invert_mask_sync` | `BOOLEAN` | 布尔值 |
| 必填 | `invert_mask_drift_x` | `BOOLEAN` | 布尔值 |
| 必填 | `invert_mask_drift_y` | `BOOLEAN` | 布尔值 |
| 必填 | `invert_mask_lure_x` | `BOOLEAN` | 布尔值 |
| 必填 | `invert_mask_lure_y` | `BOOLEAN` | 布尔值 |
| 可选 | `guide_masked` | `LATENT` | 潜空间样本 |
| 可选 | `guide_unmasked` | `LATENT` | 潜空间样本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `mask_sync` | `MASK` | 遮罩 |
| 可选 | `mask_drift_x` | `MASK` | 遮罩 |
| 可选 | `mask_drift_y` | `MASK` | 遮罩 |
| 可选 | `mask_lure_x` | `MASK` | 遮罩 |
| 可选 | `mask_lure_y` | `MASK` | 遮罩 |
| 可选 | `weights_masked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `weights_unmasked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `syncs_masked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `syncs_unmasked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `drift_xs_masked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `drift_xs_unmasked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `drift_ys_masked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `drift_ys_unmasked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `lure_xs_masked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `lure_xs_unmasked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `lure_ys_masked` | `SIGMAS` | 噪声强度序列 |
| 可选 | `lure_ys_unmasked` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-158"></a>

### ClownGuides VideoAudio Mask

工作流标识 `ClownGuides_VideoAudioMask`　·　菜单 `RES4LYF/sampler_extensions`

```mermaid
flowchart LR
    N["ClownGuides VideoAudio Mask"]
    A["latent · LATENT<br/>model_type · COMBO<br/>start_time · FLOAT<br/>end_time · FLOAT<br/>另有 5 项"] -->|必填| N
    B["spatial_mask · MASK"] -->|可选| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `model_type` | `COMBO` | 下拉选项 |
| 必填 | `start_time` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `end_time` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `video_fps` | `FLOAT` | 0.1 ～ 500.0 |
| 必填 | `mask_video` | `BOOLEAN` | 布尔值 |
| 必填 | `mask_audio` | `BOOLEAN` | 布尔值 |
| 必填 | `video_init_value` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_init_value` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `spatial_mask` | `MASK` | 遮罩 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-159"></a>

### ClownGuidesAB

工作流标识 `ClownGuidesAB_Beta`　·　菜单 `RES4LYF/sampler_extensions`

```mermaid
flowchart LR
    N["ClownGuidesAB"]
    A["guide_mode · COMBO<br/>channelwise_mode · BOOLEAN<br/>projection_mode · BOOLEAN<br/>weight_A · FLOAT<br/>另有 10 项"] -->|必填| N
    B["guide_A · LATENT<br/>guide_B · LATENT<br/>mask_A · MASK<br/>mask_B · MASK<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["guides · GUIDES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `guide_mode` | `COMBO` | 下拉选项 |
| 必填 | `channelwise_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `projection_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `weight_A` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `weight_B` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `cutoff_A` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `cutoff_B` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `weight_scheduler_A` | `COMBO` | 下拉选项 |
| 必填 | `weight_scheduler_B` | `COMBO` | 下拉选项 |
| 必填 | `start_step_A` | `INT` | 0 ～ 10000 |
| 必填 | `start_step_B` | `INT` | 0 ～ 10000 |
| 必填 | `end_step_A` | `INT` | -1 ～ 10000 |
| 必填 | `end_step_B` | `INT` | -1 ～ 10000 |
| 必填 | `invert_masks` | `BOOLEAN` | 布尔值 |
| 可选 | `guide_A` | `LATENT` | 潜空间样本 |
| 可选 | `guide_B` | `LATENT` | 潜空间样本 |
| 可选 | `mask_A` | `MASK` | 遮罩 |
| 可选 | `mask_B` | `MASK` | 遮罩 |
| 可选 | `weights_A` | `SIGMAS` | 噪声强度序列 |
| 可选 | `weights_B` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `guides` | `GUIDES` | — |

<a name="node-160"></a>

### ClownStyle\_Attn\_MMDiT

工作流标识 `ClownStyle_Attn_MMDiT`　·　菜单 `RES4LYF/sampler_extensions`

```mermaid
flowchart LR
    N["ClownStyle_Attn_MMDiT"]
    A["mode · COMBO<br/>apply_to · COMBO<br/>block_type · COMBO<br/>block_list · STRING<br/>另有 10 项"] -->|必填| N
    B["mask · MASK<br/>blocks · BLOCKS"] -->|可选| N
    N -->|输出| Z["blocks · BLOCKS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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
| 必填 | `q_norm` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `k_norm` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `out` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `tile_h` | `INT` | 16 ～ 10000 |
| 必填 | `tile_w` | `INT` | 16 ～ 10000 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `blocks` | `BLOCKS` | — |
| 输出 1 | `blocks` | `BLOCKS` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)
