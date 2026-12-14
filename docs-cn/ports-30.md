# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-29.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ConditioningToBase64](#node-291) | `ConditioningToBase64` | 1 / 0 | `STRING` |
| [SeedGenerator](#node-292) | `SeedGenerator` | 1 / 0 | `INT` |
| [PrepForUnsampling](#node-293) | `PrepForUnsampling` | 8 / 5 | `LATENT` · `MASK` · `INT` |
| [StableCascade\_StageC\_VAEEncode\_Exact](#node-294) | `StableCascade_StageC_VAEEncode_Exact` | 4 / 0 | `LATENT` |
| [VAEEncodeAdvanced](#node-295) | `VAEEncodeAdvanced` | 8 / 5 | `LATENT` · `MASK` · `INT` |
| [VAEStyleTransferLatent](#node-296) | `VAEStyleTransferLatent` | 4 / 0 | `LATENT` |
| [CrossAttn\_EraseReplace\_HiDream](#node-297) | `CrossAttn_EraseReplace_HiDream` | 9 / 0 | `CONDITIONING` |
| [Mask Bounding Box Aspect Ratio](#node-298) | `Mask Bounding Box Aspect Ratio` | 4 / 2 | `IMAGE` · `MASK` · `INT` |
| [Mask Sketch](#node-299) | `Mask Sketch` | 1 / 0 | `IMAGE` · `MASK` |
| [Latent Upscale State Info](#node-300) | `Latent Upscale State Info` | 3 / 0 | `LATENT` |

<a name="node-291"></a>

### ConditioningToBase64

工作流标识 `ConditioningToBase64`　·　菜单 `RES4LYF/utilities`

```mermaid
flowchart LR
    N["ConditioningToBase64"]
    A["conditioning · CONDITIONING"] -->|必填| N
    N -->|输出| Z["string · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 输出 1 | `string` | `STRING` | 列表 |

可作为工作流执行终点。

<a name="node-292"></a>

### SeedGenerator

工作流标识 `SeedGenerator`　·　菜单 `RES4LYF/utilities`

```mermaid
flowchart LR
    N["SeedGenerator"]
    A["seed · INT"] -->|必填| N
    N -->|输出| Z["seed · INT<br/>seed+1 · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `seed` | `INT` | 整数 |
| 输出 2 | `seed+1` | `INT` | 整数 |

<a name="node-293"></a>

### PrepForUnsampling

工作流标识 `PrepForUnsampling`　·　菜单 `RES4LYF/vae`

```mermaid
flowchart LR
    N["PrepForUnsampling"]
    A["resize_to_input · COMBO<br/>width · INT<br/>height · INT<br/>mask_channel · COMBO<br/>另有 4 项"] -->|必填| N
    B["image_1 · IMAGE<br/>image_2 · IMAGE<br/>mask · IMAGE<br/>latent · LATENT<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["latent_1 · LATENT<br/>latent_2 · LATENT<br/>mask · MASK<br/>empty_latent · LATENT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `resize_to_input` | `COMBO` | 下拉选项 |
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 必填 | `mask_channel` | `COMBO` | 下拉选项 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_type` | `COMBO` | 下拉选项 |
| 必填 | `interpolation` | `COMBO` | `nearest` / `bilinear` / `bicubic` / `area` / `nearest-exact` / `lanczos` |
| 必填 | `method` | `COMBO` | 下拉选项 |
| 可选 | `image_1` | `IMAGE` | 图像批次 |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 输出 1 | `latent_1` | `LATENT` | 潜空间样本 |
| 输出 2 | `latent_2` | `LATENT` | 潜空间样本 |
| 输出 3 | `mask` | `MASK` | 遮罩 |
| 输出 4 | `empty_latent` | `LATENT` | 潜空间样本 |
| 输出 5 | `width` | `INT` | 整数 |
| 输出 6 | `height` | `INT` | 整数 |

<a name="node-294"></a>

### StableCascade\_StageC\_VAEEncode\_Exact

工作流标识 `StableCascade_StageC_VAEEncode_Exact`　·　菜单 `RES4LYF/vae`

```mermaid
flowchart LR
    N["StableCascade_StageC_VAEEncode_Exact"]
    A["image · IMAGE<br/>vae · VAE<br/>width · INT<br/>height · INT"] -->|必填| N
    N -->|输出| Z["stage_c · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 1 ～ 1024 |
| 必填 | `height` | `INT` | 1 ～ 1024 |
| 输出 1 | `stage_c` | `LATENT` | 潜空间样本 |

<a name="node-295"></a>

### VAEEncodeAdvanced

工作流标识 `VAEEncodeAdvanced`　·　菜单 `RES4LYF/vae`

```mermaid
flowchart LR
    N["VAEEncodeAdvanced"]
    A["resize_to_input · COMBO<br/>width · INT<br/>height · INT<br/>mask_channel · COMBO<br/>另有 4 项"] -->|必填| N
    B["image_1 · IMAGE<br/>image_2 · IMAGE<br/>mask · IMAGE<br/>latent · LATENT<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["latent_1 · LATENT<br/>latent_2 · LATENT<br/>mask · MASK<br/>empty_latent · LATENT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `resize_to_input` | `COMBO` | 下拉选项 |
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 必填 | `mask_channel` | `COMBO` | 下拉选项 |
| 必填 | `invert_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `latent_type` | `COMBO` | 下拉选项 |
| 必填 | `interpolation` | `COMBO` | `nearest` / `bilinear` / `bicubic` / `area` / `nearest-exact` / `lanczos` |
| 必填 | `method` | `COMBO` | 下拉选项 |
| 可选 | `image_1` | `IMAGE` | 图像批次 |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `IMAGE` | 图像批次 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 输出 1 | `latent_1` | `LATENT` | 潜空间样本 |
| 输出 2 | `latent_2` | `LATENT` | 潜空间样本 |
| 输出 3 | `mask` | `MASK` | 遮罩 |
| 输出 4 | `empty_latent` | `LATENT` | 潜空间样本 |
| 输出 5 | `width` | `INT` | 整数 |
| 输出 6 | `height` | `INT` | 整数 |

<a name="node-296"></a>

### VAEStyleTransferLatent

工作流标识 `VAEStyleTransferLatent`　·　菜单 `RES4LYF/vae`

```mermaid
flowchart LR
    N["VAEStyleTransferLatent"]
    A["method · COMBO<br/>latent · LATENT<br/>style_ref · LATENT<br/>vae · VAE"] -->|必填| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `method` | `COMBO` | `AdaIN` / `WCT` |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `style_ref` | `LATENT` | 潜空间样本 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-297"></a>

### CrossAttn\_EraseReplace\_HiDream

工作流标识 `CrossAttn_EraseReplace_HiDream`　·　菜单 `advanced/conditioning`

```mermaid
flowchart LR
    N["CrossAttn_EraseReplace_HiDream"]
    A["clip · CLIP<br/>t5xxl_erase · STRING<br/>llama_erase · STRING<br/>t5xxl_replace · STRING<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["positive · CONDITIONING<br/>negative · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `t5xxl_erase` | `STRING` | 文本 |
| 必填 | `llama_erase` | `STRING` | 文本 |
| 必填 | `t5xxl_replace` | `STRING` | 文本 |
| 必填 | `llama_replace` | `STRING` | 文本 |
| 必填 | `t5xxl_erase_token` | `STRING` | 文本 |
| 必填 | `llama_erase_token` | `STRING` | 文本 |
| 必填 | `t5xxl_replace_token` | `STRING` | 文本 |
| 必填 | `llama_replace_token` | `STRING` | 文本 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `negative` | `CONDITIONING` | 条件数据 |

<a name="node-298"></a>

### Mask Bounding Box Aspect Ratio

工作流标识 `Mask Bounding Box Aspect Ratio`　·　菜单 `essentials/mask`

```mermaid
flowchart LR
    N["Mask Bounding Box Aspect Ratio"]
    A["padding · INT<br/>blur · INT<br/>aspect_ratio · FLOAT<br/>transpose · BOOLEAN"] -->|必填| N
    B["image · IMAGE<br/>mask · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>mask_blurred · MASK<br/>x · INT<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `padding` | `INT` | 0 ～ 4096 |
| 必填 | `blur` | `INT` | 0 ～ 256 |
| 必填 | `aspect_ratio` | `FLOAT` | 0.01 ～ 10.0 |
| 必填 | `transpose` | `BOOLEAN` | 布尔值 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `mask_blurred` | `MASK` | 遮罩 |
| 输出 4 | `x` | `INT` | 整数 |
| 输出 5 | `y` | `INT` | 整数 |
| 输出 6 | `width` | `INT` | 整数 |
| 输出 7 | `height` | `INT` | 整数 |

<a name="node-299"></a>

### Mask Sketch

工作流标识 `Mask Sketch`　·　菜单 `image`

```mermaid
flowchart LR
    N["Mask Sketch"]
    A["image · COMBO"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-300"></a>

### Latent Upscale State Info

工作流标识 `Latent Upscale State Info`　·　菜单 `latent`

```mermaid
flowchart LR
    N["Latent Upscale State Info"]
    A["samples · LATENT<br/>upscale_method · COMBO<br/>scale_by · FLOAT"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `upscale_method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `bislerp` |
| 必填 | `scale_by` | `FLOAT` | 0.01 ～ 8.0 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-29.md)
