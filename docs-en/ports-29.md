# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-28.md) · [Next](ports-30.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [TextBox1](#node-281) | `TextBox1` | 1 / 0 | `STRING` |
| [TextBox2](#node-282) | `TextBox2` | 2 / 0 | `STRING` |
| [TextBox3](#node-283) | `TextBox3` | 3 / 0 | `STRING` |
| [TextBoxConcatenate](#node-284) | `TextBoxConcatenate` | 1 / 3 | `STRING` |
| [TextConcatenate](#node-285) | `TextConcatenate` | 0 / 3 | `STRING` |
| [TextLoadFile](#node-286) | `TextLoadFile` | 1 / 0 | `STRING` |
| [TextShuffle](#node-287) | `TextShuffle` | 3 / 0 | `STRING` |
| [TextShuffleAndTruncate](#node-288) | `TextShuffleAndTruncate` | 5 / 1 | `STRING` |
| [TextTruncateTokens](#node-289) | `TextTruncateTokens` | 5 / 1 | `STRING` |
| [Base64ToConditioning](#node-290) | `Base64ToConditioning` | 1 / 0 | `CONDITIONING` |

<a name="node-281"></a>

### TextBox1

Workflow ID `TextBox1` · Menu `RES4LYF/text`

![TextBox1 · wiring diagram](../docs-cn/art/node-281.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text1` | `STRING` | Text |
| Output 1 | `text1` | `STRING` | Text |

<a name="node-282"></a>

### TextBox2

Workflow ID `TextBox2` · Menu `RES4LYF/text`

![TextBox2 · wiring diagram](../docs-cn/art/node-282.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text1` | `STRING` | Text |
| Required | `text2` | `STRING` | Text |
| Output 1 | `text1` | `STRING` | Text |
| Output 2 | `text2` | `STRING` | Text |

<a name="node-283"></a>

### TextBox3

Workflow ID `TextBox3` · Menu `RES4LYF/text`

![TextBox3 · wiring diagram](../docs-cn/art/node-283.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text1` | `STRING` | Text |
| Required | `text2` | `STRING` | Text |
| Required | `text3` | `STRING` | Text |
| Output 1 | `text1` | `STRING` | Text |
| Output 2 | `text2` | `STRING` | Text |
| Output 3 | `text3` | `STRING` | Text |

<a name="node-284"></a>

### TextBoxConcatenate

Workflow ID `TextBoxConcatenate` · Menu `RES4LYF/text`

![TextBoxConcatenate · wiring diagram](../docs-cn/art/node-284.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Optional | `text_external` | `STRING` | Connected input |
| Optional | `separator` | `STRING` | Text |
| Optional | `mode` | `COMBO` | Dropdown |
| Output 1 | `text` | `STRING` | Text |

<a name="node-285"></a>

### TextConcatenate

Workflow ID `TextConcatenate` · Menu `RES4LYF/text`

![TextConcatenate · wiring diagram](../docs-cn/art/node-285.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `text_1` | `STRING` | Connected input |
| Optional | `text_2` | `STRING` | Connected input |
| Optional | `separator` | `STRING` | Text |
| Output 1 | `text` | `STRING` | Text |

<a name="node-286"></a>

### TextLoadFile

Workflow ID `TextLoadFile` · Menu `RES4LYF/text`

![TextLoadFile · wiring diagram](../docs-cn/art/node-286.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text_file` | `COMBO` | Dropdown |
| Output 1 | `text` | `STRING` | Text |

<a name="node-287"></a>

### TextShuffle

Workflow ID `TextShuffle` · Menu `RES4LYF/text`

![TextShuffle · wiring diagram](../docs-cn/art/node-287.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `separator` | `STRING` | Text |
| Required | `seed` | `INT` | Integer |
| Output 1 | `shuffled_text` | `STRING` | Text |

<a name="node-288"></a>

### TextShuffleAndTruncate

Workflow ID `TextShuffleAndTruncate` · Menu `RES4LYF/text`

![TextShuffleAndTruncate · wiring diagram](../docs-cn/art/node-288.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `separator` | `STRING` | Text |
| Required | `truncate_words_to` | `INT` | 1 to 10000 |
| Required | `truncate_tokens_to` | `INT` | 1 to 10000 |
| Required | `seed` | `INT` | Integer |
| Optional | `clip` | `CLIP` | Text encoder |
| Output 1 | `shuffled_text` | `STRING` | Text |
| Output 2 | `text_words` | `STRING` | Text |
| Output 3 | `text_clip_l` | `STRING` | Text |
| Output 4 | `text_clip_g` | `STRING` | Text |
| Output 5 | `text_t5` | `STRING` | Text |

<a name="node-289"></a>

### TextTruncateTokens

Workflow ID `TextTruncateTokens` · Menu `RES4LYF/text`

![TextTruncateTokens · wiring diagram](../docs-cn/art/node-289.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Connected input |
| Required | `truncate_words_to` | `INT` | 0 to 10000 |
| Required | `truncate_clip_l_to` | `INT` | 0 to 10000 |
| Required | `truncate_clip_g_to` | `INT` | 0 to 10000 |
| Required | `truncate_t5_to` | `INT` | 0 to 10000 |
| Optional | `clip` | `CLIP` | Text encoder |
| Output 1 | `text_words` | `STRING` | Text |
| Output 2 | `text_clip_l` | `STRING` | Text |
| Output 3 | `text_clip_g` | `STRING` | Text |
| Output 4 | `text_t5` | `STRING` | Text |

<a name="node-290"></a>

### Base64ToConditioning

Workflow ID `Base64ToConditioning` · Menu `RES4LYF/utilities`

![Base64ToConditioning · wiring diagram](../docs-cn/art/node-290.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `data` | `STRING` | Text |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |

[Node index](nodes.md) · [Previous](ports-28.md) · [Next](ports-30.md)
