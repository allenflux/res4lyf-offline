# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `ClownGuide_FrequencySeparation` · Menu `RES4LYF/sampler_extensions`

![ClownGuide_FrequencySeparation · wiring diagram](../docs-cn/art/node-151.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `apply_to` | `COMBO` | Dropdown |
| Required | `method` | `COMBO` | `gaussian` / `gaussian_pw` / `median` / `median_pw` |
| Required | `sigma` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `kernel_size` | `INT` | 1 to 11111 |
| Required | `inner_kernel_size` | `INT` | 1 to 11111 |
| Required | `stride` | `INT` | 1 to 11111 |
| Required | `lowpass_weight` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `highpass_weight` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `guides` | `GUIDES` | — |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-152"></a>

### ClownGuide\_Style\_EdgeWidth

Workflow ID `ClownGuide_Style_EdgeWidth` · Menu `RES4LYF/sampler_extensions`

![ClownGuide_Style_EdgeWidth · wiring diagram](../docs-cn/art/node-152.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `edge_width` | `INT` | 1 to 10000 |
| Optional | `guides` | `GUIDES` | — |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-153"></a>

### ClownGuide\_Style\_TileSize

Workflow ID `ClownGuide_Style_TileSize` · Menu `RES4LYF/sampler_extensions`

![ClownGuide_Style_TileSize · wiring diagram](../docs-cn/art/node-153.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `height` | `INT` | 16 to 10000 |
| Required | `width` | `INT` | 16 to 10000 |
| Required | `padding` | `INT` | 0 to 10000 |
| Optional | `guides` | `GUIDES` | — |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-154"></a>

### ClownGuide\_StyleNorm\_Advanced\_HiDream

Workflow ID `ClownGuide_StyleNorm_Advanced_HiDream` · Menu `RES4LYF/sampler_extensions`

![ClownGuide_StyleNorm_Advanced_HiDream · wiring diagram](../docs-cn/art/node-154.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `weight` | `FLOAT` | -100.0 to 100.0 |
| Required | `weight_scheduler` | `COMBO` | Dropdown |
| Required | `double_blocks` | `STRING` | Text |
| Required | `double_weights` | `STRING` | Text |
| Required | `single_blocks` | `STRING` | Text |
| Required | `single_weights` | `STRING` | Text |
| Required | `mode` | `COMBO` | `scattersort` / `AdaIN` |
| Required | `noise_mode` | `COMBO` | Dropdown |
| Required | `ff_1` | `BOOLEAN` | Boolean |
| Required | `ff_1_silu` | `BOOLEAN` | Boolean |
| Required | `ff_3` | `BOOLEAN` | Boolean |
| Required | `ff_13` | `BOOLEAN` | Boolean |
| Required | `ff_2` | `BOOLEAN` | Boolean |
| Required | `moe_gate` | `BOOLEAN` | Boolean |
| Required | `topk_weight` | `BOOLEAN` | Boolean |
| Required | `moe_ff_1` | `BOOLEAN` | Boolean |
| Required | `moe_ff_1_silu` | `BOOLEAN` | Boolean |
| Required | `moe_ff_3` | `BOOLEAN` | Boolean |
| Required | `moe_ff_13` | `BOOLEAN` | Boolean |
| Required | `moe_ff_2` | `BOOLEAN` | Boolean |
| Required | `moe_sum` | `BOOLEAN` | Boolean |
| Required | `moe_out` | `BOOLEAN` | Boolean |
| Required | `double_img_io` | `BOOLEAN` | Boolean |
| Required | `double_img_norm0` | `BOOLEAN` | Boolean |
| Required | `double_img_attn` | `BOOLEAN` | Boolean |
| Required | `double_img_attn_gated` | `BOOLEAN` | Boolean |
| Required | `double_img` | `BOOLEAN` | Boolean |
| Required | `double_img_norm1` | `BOOLEAN` | Boolean |
| Required | `double_img_ff_i` | `BOOLEAN` | Boolean |
| Required | `double_txt_io` | `BOOLEAN` | Boolean |
| Required | `double_txt_norm0` | `BOOLEAN` | Boolean |
| Required | `double_txt_attn` | `BOOLEAN` | Boolean |
| Required | `double_txt_attn_gated` | `BOOLEAN` | Boolean |
| Required | `double_txt` | `BOOLEAN` | Boolean |
| Required | `double_txt_norm1` | `BOOLEAN` | Boolean |
| Required | `double_txt_ff_t` | `BOOLEAN` | Boolean |
| Required | `single_img_io` | `BOOLEAN` | Boolean |
| Required | `single_img_norm0` | `BOOLEAN` | Boolean |
| Required | `single_img_attn` | `BOOLEAN` | Boolean |
| Required | `single_img_attn_gated` | `BOOLEAN` | Boolean |
| Required | `single_img` | `BOOLEAN` | Boolean |
| Required | `single_img_norm1` | `BOOLEAN` | Boolean |
| Required | `single_img_ff_i` | `BOOLEAN` | Boolean |
| Required | `attn_img_q_norm` | `BOOLEAN` | Boolean |
| Required | `attn_img_k_norm` | `BOOLEAN` | Boolean |
| Required | `attn_img_v_norm` | `BOOLEAN` | Boolean |
| Required | `attn_txt_q_norm` | `BOOLEAN` | Boolean |
| Required | `attn_txt_k_norm` | `BOOLEAN` | Boolean |
| Required | `attn_txt_v_norm` | `BOOLEAN` | Boolean |
| Required | `attn_img_double` | `BOOLEAN` | Boolean |
| Required | `attn_txt_double` | `BOOLEAN` | Boolean |
| Required | `attn_img_single` | `BOOLEAN` | Boolean |
| Required | `proj_out` | `BOOLEAN` | Boolean |
| Required | `start_step` | `INT` | 0 to 10000 |
| Required | `end_step` | `INT` | -1 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `guide` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Optional | `weights` | `SIGMAS` | Sigma schedule |
| Optional | `guides` | `GUIDES` | — |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-155"></a>

### ClownGuides

Workflow ID `ClownGuides_Beta` · Menu `RES4LYF/sampler_extensions`

![ClownGuides · wiring diagram](../docs-cn/art/node-155.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `guide_mode` | `COMBO` | Dropdown |
| Required | `channelwise_mode` | `BOOLEAN` | Boolean |
| Required | `projection_mode` | `BOOLEAN` | Boolean |
| Required | `weight_masked` | `FLOAT` | -100.0 to 100.0 |
| Required | `weight_unmasked` | `FLOAT` | -100.0 to 100.0 |
| Required | `cutoff_masked` | `FLOAT` | 0.0 to 1.0 |
| Required | `cutoff_unmasked` | `FLOAT` | -100.0 to 100.0 |
| Required | `weight_scheduler_masked` | `COMBO` | Dropdown |
| Required | `weight_scheduler_unmasked` | `COMBO` | Dropdown |
| Required | `start_step_masked` | `INT` | 0 to 10000 |
| Required | `start_step_unmasked` | `INT` | 0 to 10000 |
| Required | `end_step_masked` | `INT` | -1 to 10000 |
| Required | `end_step_unmasked` | `INT` | -1 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `guide_masked` | `LATENT` | Latent samples |
| Optional | `guide_unmasked` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Optional | `weights_masked` | `SIGMAS` | Sigma schedule |
| Optional | `weights_unmasked` | `SIGMAS` | Sigma schedule |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-156"></a>

### ClownGuides Sync

Workflow ID `ClownGuides_Sync` · Menu `RES4LYF/sampler_extensions`

![ClownGuides Sync · wiring diagram](../docs-cn/art/node-156.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `weight_masked` | `FLOAT` | -100.0 to 100.0 |
| Required | `weight_unmasked` | `FLOAT` | -100.0 to 100.0 |
| Required | `weight_scheduler_masked` | `COMBO` | Dropdown |
| Required | `weight_scheduler_unmasked` | `COMBO` | Dropdown |
| Required | `weight_start_step_masked` | `INT` | 0 to 10000 |
| Required | `weight_start_step_unmasked` | `INT` | 0 to 10000 |
| Required | `weight_end_step_masked` | `INT` | -1 to 10000 |
| Required | `weight_end_step_unmasked` | `INT` | -1 to 10000 |
| Required | `sync_masked` | `FLOAT` | -100.0 to 100.0 |
| Required | `sync_unmasked` | `FLOAT` | -100.0 to 100.0 |
| Required | `sync_scheduler_masked` | `COMBO` | Dropdown |
| Required | `sync_scheduler_unmasked` | `COMBO` | Dropdown |
| Required | `sync_start_step_masked` | `INT` | 0 to 10000 |
| Required | `sync_start_step_unmasked` | `INT` | 0 to 10000 |
| Required | `sync_end_step_masked` | `INT` | -1 to 10000 |
| Required | `sync_end_step_unmasked` | `INT` | -1 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `guide_masked` | `LATENT` | Latent samples |
| Optional | `guide_unmasked` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Optional | `weights_masked` | `SIGMAS` | Sigma schedule |
| Optional | `weights_unmasked` | `SIGMAS` | Sigma schedule |
| Optional | `syncs_masked` | `SIGMAS` | Sigma schedule |
| Optional | `syncs_unmasked` | `SIGMAS` | Sigma schedule |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-157"></a>

### ClownGuides Sync\_Advanced

Workflow ID `ClownGuides_Sync_Advanced` · Menu `RES4LYF/sampler_extensions`

![ClownGuides Sync_Advanced · wiring diagram](../docs-cn/art/node-157.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `weight_masked` | `FLOAT` | -100.0 to 100.0 |
| Required | `weight_unmasked` | `FLOAT` | -100.0 to 100.0 |
| Required | `weight_scheduler_masked` | `COMBO` | Dropdown |
| Required | `weight_scheduler_unmasked` | `COMBO` | Dropdown |
| Required | `weight_start_step_masked` | `INT` | 0 to 10000 |
| Required | `weight_start_step_unmasked` | `INT` | 0 to 10000 |
| Required | `weight_end_step_masked` | `INT` | -1 to 10000 |
| Required | `weight_end_step_unmasked` | `INT` | -1 to 10000 |
| Required | `sync_masked` | `FLOAT` | -100.0 to 100.0 |
| Required | `sync_unmasked` | `FLOAT` | -100.0 to 100.0 |
| Required | `sync_scheduler_masked` | `COMBO` | Dropdown |
| Required | `sync_scheduler_unmasked` | `COMBO` | Dropdown |
| Required | `sync_start_step_masked` | `INT` | 0 to 10000 |
| Required | `sync_start_step_unmasked` | `INT` | 0 to 10000 |
| Required | `sync_end_step_masked` | `INT` | -1 to 10000 |
| Required | `sync_end_step_unmasked` | `INT` | -1 to 10000 |
| Required | `drift_x_data` | `FLOAT` | -100.0 to 100.0 |
| Required | `drift_x_sync` | `FLOAT` | -100.0 to 100.0 |
| Required | `drift_x_masked` | `FLOAT` | -100.0 to 100.0 |
| Required | `drift_x_unmasked` | `FLOAT` | -100.0 to 100.0 |
| Required | `drift_x_scheduler_masked` | `COMBO` | Dropdown |
| Required | `drift_x_scheduler_unmasked` | `COMBO` | Dropdown |
| Required | `drift_x_start_step_masked` | `INT` | 0 to 10000 |
| Required | `drift_x_start_step_unmasked` | `INT` | 0 to 10000 |
| Required | `drift_x_end_step_masked` | `INT` | -1 to 10000 |
| Required | `drift_x_end_step_unmasked` | `INT` | -1 to 10000 |
| Required | `drift_y_data` | `FLOAT` | -100.0 to 100.0 |
| Required | `drift_y_sync` | `FLOAT` | -100.0 to 100.0 |
| Required | `drift_y_guide` | `FLOAT` | -100.0 to 100.0 |
| Required | `drift_y_masked` | `FLOAT` | -100.0 to 100.0 |
| Required | `drift_y_unmasked` | `FLOAT` | -100.0 to 100.0 |
| Required | `drift_y_scheduler_masked` | `COMBO` | Dropdown |
| Required | `drift_y_scheduler_unmasked` | `COMBO` | Dropdown |
| Required | `drift_y_start_step_masked` | `INT` | 0 to 10000 |
| Required | `drift_y_start_step_unmasked` | `INT` | 0 to 10000 |
| Required | `drift_y_end_step_masked` | `INT` | -1 to 10000 |
| Required | `drift_y_end_step_unmasked` | `INT` | -1 to 10000 |
| Required | `lure_x_masked` | `FLOAT` | -100.0 to 100.0 |
| Required | `lure_x_unmasked` | `FLOAT` | -100.0 to 100.0 |
| Required | `lure_x_scheduler_masked` | `COMBO` | Dropdown |
| Required | `lure_x_scheduler_unmasked` | `COMBO` | Dropdown |
| Required | `lure_x_start_step_masked` | `INT` | 0 to 10000 |
| Required | `lure_x_start_step_unmasked` | `INT` | 0 to 10000 |
| Required | `lure_x_end_step_masked` | `INT` | -1 to 10000 |
| Required | `lure_x_end_step_unmasked` | `INT` | -1 to 10000 |
| Required | `lure_y_masked` | `FLOAT` | -100.0 to 100.0 |
| Required | `lure_y_unmasked` | `FLOAT` | -100.0 to 100.0 |
| Required | `lure_y_scheduler_masked` | `COMBO` | Dropdown |
| Required | `lure_y_scheduler_unmasked` | `COMBO` | Dropdown |
| Required | `lure_y_start_step_masked` | `INT` | 0 to 10000 |
| Required | `lure_y_start_step_unmasked` | `INT` | 0 to 10000 |
| Required | `lure_y_end_step_masked` | `INT` | -1 to 10000 |
| Required | `lure_y_end_step_unmasked` | `INT` | -1 to 10000 |
| Required | `lure_iter` | `INT` | 0 to 10000 |
| Required | `lure_sequence` | `COMBO` | Dropdown |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Required | `invert_mask_sync` | `BOOLEAN` | Boolean |
| Required | `invert_mask_drift_x` | `BOOLEAN` | Boolean |
| Required | `invert_mask_drift_y` | `BOOLEAN` | Boolean |
| Required | `invert_mask_lure_x` | `BOOLEAN` | Boolean |
| Required | `invert_mask_lure_y` | `BOOLEAN` | Boolean |
| Optional | `guide_masked` | `LATENT` | Latent samples |
| Optional | `guide_unmasked` | `LATENT` | Latent samples |
| Optional | `mask` | `MASK` | Mask |
| Optional | `mask_sync` | `MASK` | Mask |
| Optional | `mask_drift_x` | `MASK` | Mask |
| Optional | `mask_drift_y` | `MASK` | Mask |
| Optional | `mask_lure_x` | `MASK` | Mask |
| Optional | `mask_lure_y` | `MASK` | Mask |
| Optional | `weights_masked` | `SIGMAS` | Sigma schedule |
| Optional | `weights_unmasked` | `SIGMAS` | Sigma schedule |
| Optional | `syncs_masked` | `SIGMAS` | Sigma schedule |
| Optional | `syncs_unmasked` | `SIGMAS` | Sigma schedule |
| Optional | `drift_xs_masked` | `SIGMAS` | Sigma schedule |
| Optional | `drift_xs_unmasked` | `SIGMAS` | Sigma schedule |
| Optional | `drift_ys_masked` | `SIGMAS` | Sigma schedule |
| Optional | `drift_ys_unmasked` | `SIGMAS` | Sigma schedule |
| Optional | `lure_xs_masked` | `SIGMAS` | Sigma schedule |
| Optional | `lure_xs_unmasked` | `SIGMAS` | Sigma schedule |
| Optional | `lure_ys_masked` | `SIGMAS` | Sigma schedule |
| Optional | `lure_ys_unmasked` | `SIGMAS` | Sigma schedule |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-158"></a>

### ClownGuides VideoAudio Mask

Workflow ID `ClownGuides_VideoAudioMask` · Menu `RES4LYF/sampler_extensions`

![ClownGuides VideoAudio Mask · wiring diagram](../docs-cn/art/node-158.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Required | `model_type` | `COMBO` | Dropdown |
| Required | `start_time` | `FLOAT` | 0.0 to 10000.0 |
| Required | `end_time` | `FLOAT` | 0.0 to 10000.0 |
| Required | `video_fps` | `FLOAT` | 0.1 to 500.0 |
| Required | `mask_video` | `BOOLEAN` | Boolean |
| Required | `mask_audio` | `BOOLEAN` | Boolean |
| Required | `video_init_value` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio_init_value` | `FLOAT` | 0.0 to 1.0 |
| Optional | `spatial_mask` | `MASK` | Mask |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-159"></a>

### ClownGuidesAB

Workflow ID `ClownGuidesAB_Beta` · Menu `RES4LYF/sampler_extensions`

![ClownGuidesAB · wiring diagram](../docs-cn/art/node-159.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `guide_mode` | `COMBO` | Dropdown |
| Required | `channelwise_mode` | `BOOLEAN` | Boolean |
| Required | `projection_mode` | `BOOLEAN` | Boolean |
| Required | `weight_A` | `FLOAT` | -100.0 to 100.0 |
| Required | `weight_B` | `FLOAT` | -100.0 to 100.0 |
| Required | `cutoff_A` | `FLOAT` | 0.0 to 1.0 |
| Required | `cutoff_B` | `FLOAT` | -100.0 to 100.0 |
| Required | `weight_scheduler_A` | `COMBO` | Dropdown |
| Required | `weight_scheduler_B` | `COMBO` | Dropdown |
| Required | `start_step_A` | `INT` | 0 to 10000 |
| Required | `start_step_B` | `INT` | 0 to 10000 |
| Required | `end_step_A` | `INT` | -1 to 10000 |
| Required | `end_step_B` | `INT` | -1 to 10000 |
| Required | `invert_masks` | `BOOLEAN` | Boolean |
| Optional | `guide_A` | `LATENT` | Latent samples |
| Optional | `guide_B` | `LATENT` | Latent samples |
| Optional | `mask_A` | `MASK` | Mask |
| Optional | `mask_B` | `MASK` | Mask |
| Optional | `weights_A` | `SIGMAS` | Sigma schedule |
| Optional | `weights_B` | `SIGMAS` | Sigma schedule |
| Output 1 | `guides` | `GUIDES` | — |

<a name="node-160"></a>

### ClownStyle\_Attn\_MMDiT

Workflow ID `ClownStyle_Attn_MMDiT` · Menu `RES4LYF/sampler_extensions`

![ClownStyle_Attn_MMDiT · wiring diagram](../docs-cn/art/node-160.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMBO` | Dropdown |
| Required | `apply_to` | `COMBO` | Dropdown |
| Required | `block_type` | `COMBO` | Dropdown |
| Required | `block_list` | `STRING` | Text |
| Required | `block_weights` | `STRING` | Text |
| Required | `q_proj` | `FLOAT` | -100.0 to 100.0 |
| Required | `k_proj` | `FLOAT` | -100.0 to 100.0 |
| Required | `v_proj` | `FLOAT` | -100.0 to 100.0 |
| Required | `q_norm` | `FLOAT` | -100.0 to 100.0 |
| Required | `k_norm` | `FLOAT` | -100.0 to 100.0 |
| Required | `out` | `FLOAT` | -100.0 to 100.0 |
| Required | `tile_h` | `INT` | 16 to 10000 |
| Required | `tile_w` | `INT` | 16 to 10000 |
| Required | `invert_mask` | `BOOLEAN` | Boolean |
| Optional | `mask` | `MASK` | Mask |
| Optional | `blocks` | `BLOCKS` | — |
| Output 1 | `blocks` | `BLOCKS` | — |

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)
