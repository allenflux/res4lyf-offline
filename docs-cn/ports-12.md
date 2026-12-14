# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `ReChromaPatcher`　·　菜单 `RES4LYF/model_patches`

![ReChromaPatcher · 接线图](art/node-111.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-112"></a>

### ReChromaPatcherAdvanced

工作流标识 `ReChromaPatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

![ReChromaPatcherAdvanced · 接线图](art/node-112.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `doublestream_blocks` | `STRING` | 文本 |
| 必填 | `singlestream_blocks` | `STRING` | 文本 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-113"></a>

### ReFluxPatcher

工作流标识 `ReFluxPatcher`　·　菜单 `RES4LYF/model_patches`

![ReFluxPatcher · 接线图](art/node-113.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-114"></a>

### ReFluxPatcherAdvanced

工作流标识 `ReFluxPatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

![ReFluxPatcherAdvanced · 接线图](art/node-114.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `doublestream_blocks` | `STRING` | 文本 |
| 必填 | `singlestream_blocks` | `STRING` | 文本 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-115"></a>

### ReHiDreamPatcher

工作流标识 `ReHiDreamPatcher`　·　菜单 `RES4LYF/model_patches`

![ReHiDreamPatcher · 接线图](art/node-115.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-116"></a>

### ReHiDreamPatcherAdvanced

工作流标识 `ReHiDreamPatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

![ReHiDreamPatcherAdvanced · 接线图](art/node-116.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `double_stream_blocks` | `STRING` | 文本 |
| 必填 | `single_stream_blocks` | `STRING` | 文本 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-117"></a>

### ReLTXVPatcher

工作流标识 `ReLTXVPatcher`　·　菜单 `RES4LYF/model_patches`

![ReLTXVPatcher · 接线图](art/node-117.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-118"></a>

### ReLTXVPatcherAdvanced

工作流标识 `ReLTXVPatcherAdvanced`　·　菜单 `RES4LYF/model_patches`

![ReLTXVPatcherAdvanced · 接线图](art/node-118.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `doublestream_blocks` | `STRING` | 文本 |
| 必填 | `singlestream_blocks` | `STRING` | 文本 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-119"></a>

### ReReduxPatcher

工作流标识 `ReReduxPatcher`　·　菜单 `RES4LYF/model_patches`

![ReReduxPatcher · 接线图](art/node-119.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `style_model` | `STYLE_MODEL` | — |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `style_model` | `STYLE_MODEL` | — |

<a name="node-120"></a>

### ReSD35Patcher

工作流标识 `ReSD35Patcher`　·　菜单 `RES4LYF/model_patches`

![ReSD35Patcher · 接线图](art/node-120.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `style_dtype` | `COMBO` | 下拉选项 |
| 必填 | `enable` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)
