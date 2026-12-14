# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [ConditioningBatch4](#node-11) | `ConditioningBatch4` | 1 / 3 | `CONDITIONING` |
| [ConditioningBatch8](#node-12) | `ConditioningBatch8` | 1 / 7 | `CONDITIONING` |
| [ConditioningDownsample (T5)](#node-13) | `ConditioningDownsample (T5)` | 2 / 0 | `CONDITIONING` |
| [ConditioningOrthoCollin](#node-14) | `ConditioningOrthoCollin` | 4 / 0 | `CONDITIONING` |
| [ConditioningTruncate](#node-15) | `ConditioningTruncate` | 1 / 0 | `CONDITIONING` |
| [ConditioningZeroAndTruncate](#node-16) | `ConditioningZeroAndTruncate` | 1 / 1 | `CONDITIONING` |
| [StableCascade\_StageB\_Conditioning64](#node-17) | `StableCascade_StageB_Conditioning64` | 2 / 0 | `CONDITIONING` |
| [StyleModelApplyStyle](#node-18) | `StyleModelApplyStyle` | 4 / 0 | `CONDITIONING` |
| [Film Grain](#node-19) | `Film Grain` | 6 / 0 | `IMAGE` |
| [Frame Select](#node-20) | `Frame Select` | 2 / 0 | `IMAGE` |

<a name="node-11"></a>

### ConditioningBatch4

工作流标识 `ConditioningBatch4`　·　菜单 `RES4LYF/conditioning`

![ConditioningBatch4 · 接线图](art/node-011.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_0` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_2` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_3` | `CONDITIONING` | 条件数据 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-12"></a>

### ConditioningBatch8

工作流标识 `ConditioningBatch8`　·　菜单 `RES4LYF/conditioning`

![ConditioningBatch8 · 接线图](art/node-012.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_0` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_2` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_3` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_4` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_5` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_6` | `CONDITIONING` | 条件数据 |
| 可选 | `conditioning_7` | `CONDITIONING` | 条件数据 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-13"></a>

### ConditioningDownsample (T5)

工作流标识 `ConditioningDownsample (T5)`　·　菜单 `RES4LYF/conditioning`

![ConditioningDownsample (T5) · 接线图](art/node-013.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `token_limit` | `INT` | 1 ～ 16384 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-14"></a>

### ConditioningOrthoCollin

工作流标识 `ConditioningOrthoCollin`　·　菜单 `RES4LYF/conditioning`

![ConditioningOrthoCollin · 接线图](art/node-014.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_0` | `CONDITIONING` | 条件数据 |
| 必填 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 必填 | `t5_strength` | `FLOAT` | -10000 ～ 10000 |
| 必填 | `clip_strength` | `FLOAT` | -10000 ～ 10000 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-15"></a>

### ConditioningTruncate

工作流标识 `ConditioningTruncate`　·　菜单 `RES4LYF/conditioning`

![ConditioningTruncate · 接线图](art/node-015.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-16"></a>

### ConditioningZeroAndTruncate

工作流标识 `ConditioningZeroAndTruncate`　·　菜单 `RES4LYF/conditioning`

![ConditioningZeroAndTruncate · 接线图](art/node-016.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-17"></a>

### StableCascade\_StageB\_Conditioning64

工作流标识 `StableCascade_StageB_Conditioning64`　·　菜单 `RES4LYF/conditioning`

![StableCascade_StageB_Conditioning64 · 接线图](art/node-017.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `stage_c` | `LATENT` | 潜空间样本 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-18"></a>

### StyleModelApplyStyle

工作流标识 `StyleModelApplyStyle`　·　菜单 `RES4LYF/conditioning`

![StyleModelApplyStyle · 接线图](art/node-018.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `style_model` | `STYLE_MODEL` | — |
| 必填 | `clip_vision_output` | `CLIP_VISION_OUTPUT` | — |
| 必填 | `strength` | `FLOAT` | -10.0 ～ 10.0 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-19"></a>

### Film Grain

工作流标识 `Film Grain`　·　菜单 `RES4LYF/images`

![Film Grain · 接线图](art/node-019.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `density` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `intensity` | `FLOAT` | 0.01 ～ 1.0 |
| 必填 | `highlights` | `FLOAT` | 0.01 ～ 255.0 |
| 必填 | `supersample_factor` | `INT` | 1 ～ 8 |
| 必填 | `repeats` | `INT` | 1 ～ 1000 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-20"></a>

### Frame Select

工作流标识 `Frame Select`　·　菜单 `RES4LYF/images`

![Frame Select · 接线图](art/node-020.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `select` | `INT` | 0 ～ 10000 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
