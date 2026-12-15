# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `ConditioningBatch4` · Menu `RES4LYF/conditioning`

![ConditioningBatch4 · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning_0` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_1` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_2` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_3` | `CONDITIONING` | Conditioning |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-12"></a>

### ConditioningBatch8

Workflow ID `ConditioningBatch8` · Menu `RES4LYF/conditioning`

![ConditioningBatch8 · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning_0` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_1` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_2` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_3` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_4` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_5` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_6` | `CONDITIONING` | Conditioning |
| Optional | `conditioning_7` | `CONDITIONING` | Conditioning |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-13"></a>

### ConditioningDownsample (T5)

Workflow ID `ConditioningDownsample (T5)` · Menu `RES4LYF/conditioning`

![ConditioningDownsample (T5) · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `token_limit` | `INT` | 1 to 16384 |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-14"></a>

### ConditioningOrthoCollin

Workflow ID `ConditioningOrthoCollin` · Menu `RES4LYF/conditioning`

![ConditioningOrthoCollin · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning_0` | `CONDITIONING` | Conditioning |
| Required | `conditioning_1` | `CONDITIONING` | Conditioning |
| Required | `t5_strength` | `FLOAT` | -10000 to 10000 |
| Required | `clip_strength` | `FLOAT` | -10000 to 10000 |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-15"></a>

### ConditioningTruncate

Workflow ID `ConditioningTruncate` · Menu `RES4LYF/conditioning`

![ConditioningTruncate · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-16"></a>

### ConditioningZeroAndTruncate

Workflow ID `ConditioningZeroAndTruncate` · Menu `RES4LYF/conditioning`

![ConditioningZeroAndTruncate · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Optional | `model` | `MODEL` | Diffusion model |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-17"></a>

### StableCascade\_StageB\_Conditioning64

Workflow ID `StableCascade_StageB_Conditioning64` · Menu `RES4LYF/conditioning`

![StableCascade_StageB_Conditioning64 · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `stage_c` | `LATENT` | Latent samples |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-18"></a>

### StyleModelApplyStyle

Workflow ID `StyleModelApplyStyle` · Menu `RES4LYF/conditioning`

![StyleModelApplyStyle · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `style_model` | `STYLE_MODEL` | — |
| Required | `clip_vision_output` | `CLIP_VISION_OUTPUT` | — |
| Required | `strength` | `FLOAT` | -10.0 to 10.0 |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-19"></a>

### Film Grain

Workflow ID `Film Grain` · Menu `RES4LYF/images`

![Film Grain · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `density` | `FLOAT` | 0.01 to 1.0 |
| Required | `intensity` | `FLOAT` | 0.01 to 1.0 |
| Required | `highlights` | `FLOAT` | 0.01 to 255.0 |
| Required | `supersample_factor` | `INT` | 1 to 8 |
| Required | `repeats` | `INT` | 1 to 1000 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-20"></a>

### Frame Select

Workflow ID `Frame Select` · Menu `RES4LYF/images`

![Frame Select · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `IMAGE` | Image batch |
| Required | `select` | `INT` | 0 to 10000 |
| Output 1 | `image` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
