# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Latent Display State Info](#node-51) | `Latent Display State Info` | 1 / 0 | `STRING` |
| [Latent Extract State Info](#node-52) | `Latent Extract State Info` | 1 / 0 | `SIGMAS` · `INT` · `STRING` … |
| [Latent Get Channel Means](#node-53) | `Latent Get Channel Means` | 1 / 0 | `SIGMAS` |
| [Latent Match Channelwise](#node-54) | `Latent Match Channelwise` | 3 / 3 | `LATENT` |
| [Latent Normalize Channels](#node-55) | `Latent Normalize Channels` | 3 / 0 | `LATENT` |
| [Latent Replace State Info](#node-56) | `Latent Replace State Info` | 5 / 4 | `LATENT` |
| [Latent to Cuda](#node-57) | `Latent to Cuda` | 2 / 1 | `LATENT` |
| [Latent to RawX](#node-58) | `Latent to RawX` | 1 / 0 | `LATENT` |
| [Latent Transfer State Info](#node-59) | `Latent Transfer State Info` | 2 / 0 | `LATENT` |
| [Latent TrimVideo State Info](#node-60) | `Latent TrimVideo State Info` | 2 / 0 | `LATENT` |

<a name="node-51"></a>

### Latent Display State Info

工作流标识 `Latent Display State Info`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["Latent Display State Info"]
    A["latent · LATENT"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-52"></a>

### Latent Extract State Info

工作流标识 `Latent Extract State Info`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["Latent Extract State Info"]
    A["latent · LATENT"] -->|必填| N
    N -->|输出| Z["sigmas · SIGMAS<br/>sigmas_remaining · SIGMAS<br/>sigma_next · SIGMAS<br/>end_step · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `sigmas_remaining` | `SIGMAS` | 噪声强度序列 |
| 输出 3 | `sigma_next` | `SIGMAS` | 噪声强度序列 |
| 输出 4 | `end_step` | `INT` | 整数 |
| 输出 5 | `sampler_mode` | `STRING` | 文本 |
| 输出 6 | `completed` | `BOOLEAN` | 布尔值 |

<a name="node-53"></a>

### Latent Get Channel Means

工作流标识 `Latent Get Channel Means`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["Latent Get Channel Means"]
    A["latent · LATENT"] -->|必填| N
    N -->|输出| Z["channel_means · SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `channel_means` | `SIGMAS` | 噪声强度序列 |

<a name="node-54"></a>

### Latent Match Channelwise

工作流标识 `Latent Match Channelwise`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["Latent Match Channelwise"]
    A["model · MODEL<br/>latent_target · LATENT<br/>latent_source · LATENT"] -->|必填| N
    B["mask_target · MASK<br/>mask_source · MASK<br/>extra_options · STRING"] -->|可选| N
    N -->|输出| Z["latent_matched · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `latent_target` | `LATENT` | 潜空间样本 |
| 必填 | `latent_source` | `LATENT` | 潜空间样本 |
| 可选 | `mask_target` | `MASK` | 遮罩 |
| 可选 | `mask_source` | `MASK` | 遮罩 |
| 可选 | `extra_options` | `STRING` | 文本 |
| 输出 1 | `latent_matched` | `LATENT` | 潜空间样本 |

<a name="node-55"></a>

### Latent Normalize Channels

工作流标识 `Latent Normalize Channels`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["Latent Normalize Channels"]
    A["latent · LATENT<br/>mode · COMBO<br/>operation · COMBO"] -->|必填| N
    N -->|输出| Z["passthrough · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `mode` | `COMBO` | `full` / `channels` |
| 必填 | `operation` | `COMBO` | `normalize` / `center` / `standardize` |
| 输出 1 | `passthrough` | `LATENT` | 潜空间样本 |

<a name="node-56"></a>

### Latent Replace State Info

工作流标识 `Latent Replace State Info`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["Latent Replace State Info"]
    A["latent · LATENT<br/>replace_start_step · BOOLEAN<br/>replace_end_step · BOOLEAN<br/>replace_raw_x · BOOLEAN<br/>另有 1 项"] -->|必填| N
    B["start_step · INT<br/>end_step · INT<br/>raw_x · LATENT<br/>sigmas · SIGMAS"] -->|可选| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `replace_start_step` | `BOOLEAN` | 布尔值 |
| 必填 | `replace_end_step` | `BOOLEAN` | 布尔值 |
| 必填 | `replace_raw_x` | `BOOLEAN` | 布尔值 |
| 必填 | `replace_sigmas` | `BOOLEAN` | 布尔值 |
| 可选 | `start_step` | `INT` | -10000 ～ 10000 |
| 可选 | `end_step` | `INT` | -10000 ～ 10000 |
| 可选 | `raw_x` | `LATENT` | 潜空间样本 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-57"></a>

### Latent to Cuda

工作流标识 `Latent to Cuda`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["Latent to Cuda"]
    A["latent · LATENT<br/>to_cuda · BOOLEAN"] -->|必填| N
    B["full_latent · BOOLEAN"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `to_cuda` | `BOOLEAN` | 布尔值 |
| 可选 | `full_latent` | `BOOLEAN` | 布尔值 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-58"></a>

### Latent to RawX

工作流标识 `Latent to RawX`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["Latent to RawX"]
    A["latent · LATENT"] -->|必填| N
    N -->|输出| Z["latent_raw_x · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `latent_raw_x` | `LATENT` | 潜空间样本 |

<a name="node-59"></a>

### Latent Transfer State Info

工作流标识 `Latent Transfer State Info`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["Latent Transfer State Info"]
    A["latent_to · LATENT<br/>latent_from · LATENT"] -->|必填| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent_to` | `LATENT` | 潜空间样本 |
| 必填 | `latent_from` | `LATENT` | 潜空间样本 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-60"></a>

### Latent TrimVideo State Info

工作流标识 `Latent TrimVideo State Info`　·　菜单 `RES4LYF/latents`

```mermaid
flowchart LR
    N["Latent TrimVideo State Info"]
    A["samples · LATENT<br/>trim_amount · INT"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `trim_amount` | `INT` | 0 ～ 99999 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
