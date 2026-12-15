# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `ReSD35PatcherAdvanced` · Menu `RES4LYF/model_patches`

![ReSD35PatcherAdvanced · wiring diagram](../docs-cn/art/node-121.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `joint_blocks` | `STRING` | Text |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-122"></a>

### ReSDPatcher

Workflow ID `ReSDPatcher` · Menu `RES4LYF/model_patches`

![ReSDPatcher · wiring diagram](../docs-cn/art/node-122.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-123"></a>

### ReWanPatcher

Workflow ID `ReWanPatcher` · Menu `RES4LYF/model_patches`

![ReWanPatcher · wiring diagram](../docs-cn/art/node-123.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-124"></a>

### ReWanPatcherAdvanced

Workflow ID `ReWanPatcherAdvanced` · Menu `RES4LYF/model_patches`

![ReWanPatcherAdvanced · wiring diagram](../docs-cn/art/node-124.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `self_attn_blocks` | `STRING` | Text |
| Required | `cross_attn_blocks` | `STRING` | Text |
| Required | `enable` | `BOOLEAN` | Boolean |
| Required | `sliding_window_self_attn` | `COMBO` | Dropdown |
| Required | `sliding_window_frames` | `INT` | Integer |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-125"></a>

### TorchCompileModelAura

Workflow ID `TorchCompileModelAura` · Menu `RES4LYF/model_patches`

![TorchCompileModelAura · wiring diagram](../docs-cn/art/node-125.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `fullgraph` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `dynamic` | `BOOLEAN` | Boolean |
| Required | `dynamo_cache_size_limit` | `INT` | 0 to 1024 |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-126"></a>

### TorchCompileModelFluxAdv

Workflow ID `TorchCompileModelFluxAdv` · Menu `RES4LYF/model_patches`

![TorchCompileModelFluxAdv · wiring diagram](../docs-cn/art/node-126.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `fullgraph` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `double_blocks` | `STRING` | Text |
| Required | `single_blocks` | `STRING` | Text |
| Required | `dynamic` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-127"></a>

### TorchCompileModels

Workflow ID `TorchCompileModels` · Menu `RES4LYF/model_patches`

![TorchCompileModels · wiring diagram](../docs-cn/art/node-127.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `fullgraph` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `dynamic` | `BOOLEAN` | Boolean |
| Required | `dynamo_cache_size_limit` | `INT` | 0 to 1024 |
| Required | `triton_max_block_x` | `INT` | Integer |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-128"></a>

### TorchCompileModelSD35

Workflow ID `TorchCompileModelSD35` · Menu `RES4LYF/model_patches`

![TorchCompileModelSD35 · wiring diagram](../docs-cn/art/node-128.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `backend` | `COMBO` | Dropdown |
| Required | `fullgraph` | `BOOLEAN` | Boolean |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `dynamic` | `BOOLEAN` | Boolean |
| Required | `dynamo_cache_size_limit` | `INT` | 0 to 1024 |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-129"></a>

### ModelSamplingAdvanced

Workflow ID `ModelSamplingAdvanced` · Menu `RES4LYF/model_shift`

![ModelSamplingAdvanced · wiring diagram](../docs-cn/art/node-129.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `scaling` | `COMBO` | Dropdown |
| Required | `shift` | `FLOAT` | -100.0 to 100.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-130"></a>

### ModelSamplingAdvancedResolution

Workflow ID `ModelSamplingAdvancedResolution` · Menu `RES4LYF/model_shift`

![ModelSamplingAdvancedResolution · wiring diagram](../docs-cn/art/node-130.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `scaling` | `COMBO` | Dropdown |
| Required | `max_shift` | `FLOAT` | -100.0 to 100.0 |
| Required | `base_shift` | `FLOAT` | -100.0 to 100.0 |
| Required | `latent_image` | `LATENT` | Latent samples |
| Output 1 | `model` | `MODEL` | Diffusion model |

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)
