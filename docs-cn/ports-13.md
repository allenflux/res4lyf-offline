# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ReSD35PatcherAdvanced](#node-121) | `ReSD35PatcherAdvanced` | 4 / 0 | `MODEL` |
| [ReSDPatcher](#node-122) | `ReSDPatcher` | 3 / 0 | `MODEL` |
| [ReWanPatcher](#node-123) | `ReWanPatcher` | 2 / 0 | `MODEL` |
| [ReWanPatcherAdvanced](#node-124) | `ReWanPatcherAdvanced` | 6 / 0 | `MODEL` |
| [TorchCompileModelAura](#node-125) | `TorchCompileModelAura` | 6 / 0 | `MODEL` |
| [TorchCompileModelFluxAdv](#node-126) | `TorchCompileModelFluxAdv` | 7 / 0 | `MODEL` |
| [TorchCompileModels](#node-127) | `TorchCompileModels` | 7 / 0 | `MODEL` |
| [TorchCompileModelSD35](#node-128) | `TorchCompileModelSD35` | 6 / 0 | `MODEL` |
| [ModelSamplingAdvanced](#node-129) | `ModelSamplingAdvanced` | 3 / 0 | `MODEL` |
| [ModelSamplingAdvancedResolution](#node-130) | `ModelSamplingAdvancedResolution` | 5 / 0 | `MODEL` |

<a name="node-121"></a>

### ReSD35PatcherAdvanced

工作流标识 `ReSD35PatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

![ReSD35PatcherAdvanced · 接线图](art/node-121.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `joint_blocks` | `STRING` | 文本 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-122"></a>

### ReSDPatcher

工作流标识 `ReSDPatcher`　·　菜单 `RES4LYF/model_patches`

![ReSDPatcher · 接线图](art/node-122.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-123"></a>

### ReWanPatcher

工作流标识 `ReWanPatcher`　·　菜单 `RES4LYF/model_patches`

![ReWanPatcher · 接线图](art/node-123.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-124"></a>

### ReWanPatcherAdvanced

工作流标识 `ReWanPatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

![ReWanPatcherAdvanced · 接线图](art/node-124.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `self_attn_blocks` | `STRING` | 文本 |
| 必填 | `cross_attn_blocks` | `STRING` | 文本 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 必填 | `sliding_window_self_attn` | `COMBO` | 下拉选项 |
| 必填 | `sliding_window_frames` | `INT` | 整数 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-125"></a>

### TorchCompileModelAura

工作流标识 `TorchCompileModelAura`　·　菜单 `RES4LYF/model_patches`

![TorchCompileModelAura · 接线图](art/node-125.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `fullgraph` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `dynamic` | `BOOLEAN` | 布尔值 |
| 必填 | `dynamo_cache_size_limit` | `INT` | 0 ～ 1024 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-126"></a>

### TorchCompileModelFluxAdv

工作流标识 `TorchCompileModelFluxAdv`　·　菜单 `RES4LYF/model_patches`

![TorchCompileModelFluxAdv · 接线图](art/node-126.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `fullgraph` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `double_blocks` | `STRING` | 文本 |
| 必填 | `single_blocks` | `STRING` | 文本 |
| 必填 | `dynamic` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-127"></a>

### TorchCompileModels

工作流标识 `TorchCompileModels`　·　菜单 `RES4LYF/model_patches`

![TorchCompileModels · 接线图](art/node-127.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `fullgraph` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `dynamic` | `BOOLEAN` | 布尔值 |
| 必填 | `dynamo_cache_size_limit` | `INT` | 0 ～ 1024 |
| 必填 | `triton_max_block_x` | `INT` | 整数 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-128"></a>

### TorchCompileModelSD35

工作流标识 `TorchCompileModelSD35`　·　菜单 `RES4LYF/model_patches`

![TorchCompileModelSD35 · 接线图](art/node-128.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `backend` | `COMBO` | 下拉选项 |
| 必填 | `fullgraph` | `BOOLEAN` | 布尔值 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `dynamic` | `BOOLEAN` | 布尔值 |
| 必填 | `dynamo_cache_size_limit` | `INT` | 0 ～ 1024 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-129"></a>

### ModelSamplingAdvanced

工作流标识 `ModelSamplingAdvanced`　·　菜单 `RES4LYF/model_shift`

![ModelSamplingAdvanced · 接线图](art/node-129.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `scaling` | `COMBO` | 下拉选项 |
| 必填 | `shift` | `FLOAT` | -100.0 ～ 100.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-130"></a>

### ModelSamplingAdvancedResolution

工作流标识 `ModelSamplingAdvancedResolution`　·　菜单 `RES4LYF/model_shift`

![ModelSamplingAdvancedResolution · 接线图](art/node-130.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `scaling` | `COMBO` | 下拉选项 |
| 必填 | `max_shift` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `base_shift` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)
