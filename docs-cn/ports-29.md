# RES4LYF · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-28.md)　·　[下一页](ports-30.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `TextBox1`　·　菜单 `RES4LYF/text`

```mermaid
flowchart LR
    N["TextBox1"]
    A["text1 · STRING"] -->|必填| N
    N -->|输出| Z["text1 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text1` | `STRING` | 文本 |
| 输出 1 | `text1` | `STRING` | 文本 |

<a name="node-282"></a>

### TextBox2

工作流标识 `TextBox2`　·　菜单 `RES4LYF/text`

```mermaid
flowchart LR
    N["TextBox2"]
    A["text1 · STRING<br/>text2 · STRING"] -->|必填| N
    N -->|输出| Z["text1 · STRING<br/>text2 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text1` | `STRING` | 文本 |
| 必填 | `text2` | `STRING` | 文本 |
| 输出 1 | `text1` | `STRING` | 文本 |
| 输出 2 | `text2` | `STRING` | 文本 |

<a name="node-283"></a>

### TextBox3

工作流标识 `TextBox3`　·　菜单 `RES4LYF/text`

```mermaid
flowchart LR
    N["TextBox3"]
    A["text1 · STRING<br/>text2 · STRING<br/>text3 · STRING"] -->|必填| N
    N -->|输出| Z["text1 · STRING<br/>text2 · STRING<br/>text3 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text1` | `STRING` | 文本 |
| 必填 | `text2` | `STRING` | 文本 |
| 必填 | `text3` | `STRING` | 文本 |
| 输出 1 | `text1` | `STRING` | 文本 |
| 输出 2 | `text2` | `STRING` | 文本 |
| 输出 3 | `text3` | `STRING` | 文本 |

<a name="node-284"></a>

### TextBoxConcatenate

工作流标识 `TextBoxConcatenate`　·　菜单 `RES4LYF/text`

```mermaid
flowchart LR
    N["TextBoxConcatenate"]
    A["text · STRING"] -->|必填| N
    B["text_external · STRING<br/>separator · STRING<br/>mode · COMBO"] -->|可选| N
    N -->|输出| Z["text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 文本 |
| 可选 | `text_external` | `STRING` | 接线输入 |
| 可选 | `separator` | `STRING` | 文本 |
| 可选 | `mode` | `COMBO` | 下拉选项 |
| 输出 1 | `text` | `STRING` | 文本 |

<a name="node-285"></a>

### TextConcatenate

工作流标识 `TextConcatenate`　·　菜单 `RES4LYF/text`

```mermaid
flowchart LR
    N["TextConcatenate"]
    B["text_1 · STRING<br/>text_2 · STRING<br/>separator · STRING"] -->|可选| N
    N -->|输出| Z["text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `text_1` | `STRING` | 接线输入 |
| 可选 | `text_2` | `STRING` | 接线输入 |
| 可选 | `separator` | `STRING` | 文本 |
| 输出 1 | `text` | `STRING` | 文本 |

<a name="node-286"></a>

### TextLoadFile

工作流标识 `TextLoadFile`　·　菜单 `RES4LYF/text`

```mermaid
flowchart LR
    N["TextLoadFile"]
    A["text_file · COMBO"] -->|必填| N
    N -->|输出| Z["text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text_file` | `COMBO` | 下拉选项 |
| 输出 1 | `text` | `STRING` | 文本 |

<a name="node-287"></a>

### TextShuffle

工作流标识 `TextShuffle`　·　菜单 `RES4LYF/text`

```mermaid
flowchart LR
    N["TextShuffle"]
    A["text · STRING<br/>separator · STRING<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["shuffled_text · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `separator` | `STRING` | 文本 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `shuffled_text` | `STRING` | 文本 |

<a name="node-288"></a>

### TextShuffleAndTruncate

工作流标识 `TextShuffleAndTruncate`　·　菜单 `RES4LYF/text`

```mermaid
flowchart LR
    N["TextShuffleAndTruncate"]
    A["text · STRING<br/>separator · STRING<br/>truncate_words_to · INT<br/>truncate_tokens_to · INT<br/>另有 1 项"] -->|必填| N
    B["clip · CLIP"] -->|可选| N
    N -->|输出| Z["shuffled_text · STRING<br/>text_words · STRING<br/>text_clip_l · STRING<br/>text_clip_g · STRING<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `separator` | `STRING` | 文本 |
| 必填 | `truncate_words_to` | `INT` | 1 ～ 10000 |
| 必填 | `truncate_tokens_to` | `INT` | 1 ～ 10000 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 输出 1 | `shuffled_text` | `STRING` | 文本 |
| 输出 2 | `text_words` | `STRING` | 文本 |
| 输出 3 | `text_clip_l` | `STRING` | 文本 |
| 输出 4 | `text_clip_g` | `STRING` | 文本 |
| 输出 5 | `text_t5` | `STRING` | 文本 |

<a name="node-289"></a>

### TextTruncateTokens

工作流标识 `TextTruncateTokens`　·　菜单 `RES4LYF/text`

```mermaid
flowchart LR
    N["TextTruncateTokens"]
    A["text · STRING<br/>truncate_words_to · INT<br/>truncate_clip_l_to · INT<br/>truncate_clip_g_to · INT<br/>另有 1 项"] -->|必填| N
    B["clip · CLIP"] -->|可选| N
    N -->|输出| Z["text_words · STRING<br/>text_clip_l · STRING<br/>text_clip_g · STRING<br/>text_t5 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `text` | `STRING` | 接线输入 |
| 必填 | `truncate_words_to` | `INT` | 0 ～ 10000 |
| 必填 | `truncate_clip_l_to` | `INT` | 0 ～ 10000 |
| 必填 | `truncate_clip_g_to` | `INT` | 0 ～ 10000 |
| 必填 | `truncate_t5_to` | `INT` | 0 ～ 10000 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 输出 1 | `text_words` | `STRING` | 文本 |
| 输出 2 | `text_clip_l` | `STRING` | 文本 |
| 输出 3 | `text_clip_g` | `STRING` | 文本 |
| 输出 4 | `text_t5` | `STRING` | 文本 |

<a name="node-290"></a>

### Base64ToConditioning

工作流标识 `Base64ToConditioning`　·　菜单 `RES4LYF/utilities`

```mermaid
flowchart LR
    N["Base64ToConditioning"]
    A["data · STRING"] -->|必填| N
    N -->|输出| Z["conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `data` | `STRING` | 文本 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-28.md)　·　[下一页](ports-30.md)
