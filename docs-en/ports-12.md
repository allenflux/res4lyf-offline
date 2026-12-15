# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ReChromaPatcher](#node-111) | `ReChromaPatcher` | 3 / 0 | `MODEL` |
| [ReChromaPatcherAdvanced](#node-112) | `ReChromaPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReFluxPatcher](#node-113) | `ReFluxPatcher` | 3 / 0 | `MODEL` |
| [ReFluxPatcherAdvanced](#node-114) | `ReFluxPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReHiDreamPatcher](#node-115) | `ReHiDreamPatcher` | 3 / 0 | `MODEL` |
| [ReHiDreamPatcherAdvanced](#node-116) | `ReHiDreamPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReLTXVPatcher](#node-117) | `ReLTXVPatcher` | 3 / 0 | `MODEL` |
| [ReLTXVPatcherAdvanced](#node-118) | `ReLTXVPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReReduxPatcher](#node-119) | `ReReduxPatcher` | 3 / 0 | `STYLE_MODEL` |
| [ReSD35Patcher](#node-120) | `ReSD35Patcher` | 3 / 0 | `MODEL` |

<a name="node-111"></a>

### ReChromaPatcher

Workflow ID `ReChromaPatcher` · Menu `RES4LYF/model_patches`

![ReChromaPatcher · wiring diagram](../docs-cn/art/node-111.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-112"></a>

### ReChromaPatcherAdvanced

Workflow ID `ReChromaPatcherAdvanced` · Menu `RES4LYF/model_patches`

![ReChromaPatcherAdvanced · wiring diagram](../docs-cn/art/node-112.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `doublestream_blocks` | `STRING` | Text |
| Required | `singlestream_blocks` | `STRING` | Text |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-113"></a>

### ReFluxPatcher

Workflow ID `ReFluxPatcher` · Menu `RES4LYF/model_patches`

![ReFluxPatcher · wiring diagram](../docs-cn/art/node-113.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-114"></a>

### ReFluxPatcherAdvanced

Workflow ID `ReFluxPatcherAdvanced` · Menu `RES4LYF/model_patches`

![ReFluxPatcherAdvanced · wiring diagram](../docs-cn/art/node-114.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `doublestream_blocks` | `STRING` | Text |
| Required | `singlestream_blocks` | `STRING` | Text |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-115"></a>

### ReHiDreamPatcher

Workflow ID `ReHiDreamPatcher` · Menu `RES4LYF/model_patches`

![ReHiDreamPatcher · wiring diagram](../docs-cn/art/node-115.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-116"></a>

### ReHiDreamPatcherAdvanced

Workflow ID `ReHiDreamPatcherAdvanced` · Menu `RES4LYF/model_patches`

![ReHiDreamPatcherAdvanced · wiring diagram](../docs-cn/art/node-116.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `double_stream_blocks` | `STRING` | Text |
| Required | `single_stream_blocks` | `STRING` | Text |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-117"></a>

### ReLTXVPatcher

Workflow ID `ReLTXVPatcher` · Menu `RES4LYF/model_patches`

![ReLTXVPatcher · wiring diagram](../docs-cn/art/node-117.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-118"></a>

### ReLTXVPatcherAdvanced

Workflow ID `ReLTXVPatcherAdvanced` · Menu `RES4LYF/model_patches`

![ReLTXVPatcherAdvanced · wiring diagram](../docs-cn/art/node-118.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `doublestream_blocks` | `STRING` | Text |
| Required | `singlestream_blocks` | `STRING` | Text |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-119"></a>

### ReReduxPatcher

Workflow ID `ReReduxPatcher` · Menu `RES4LYF/model_patches`

![ReReduxPatcher · wiring diagram](../docs-cn/art/node-119.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `style_model` | `STYLE_MODEL` | — |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `style_model` | `STYLE_MODEL` | — |

<a name="node-120"></a>

### ReSD35Patcher

Workflow ID `ReSD35Patcher` · Menu `RES4LYF/model_patches`

![ReSD35Patcher · wiring diagram](../docs-cn/art/node-120.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `style_dtype` | `COMBO` | Dropdown |
| Required | `enable` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)
