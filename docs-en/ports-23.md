# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-22.md) · [Next](ports-24.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Sigmas CNFInverse](#node-221) | `Sigmas CNFInverse` | 4 / 0 | `SIGMAS` |
| [Sigmas CollatzIteration](#node-222) | `Sigmas CollatzIteration` | 4 / 0 | `SIGMAS` |
| [Sigmas Concat](#node-223) | `Sigmas Concat` | 2 / 0 | `SIGMAS` |
| [Sigmas ConwaySequence](#node-224) | `Sigmas ConwaySequence` | 5 / 0 | `SIGMAS` |
| [Sigmas Count](#node-225) | `Sigmas Count` | 1 / 0 | `INT` |
| [Sigmas CrossProduct](#node-226) | `Sigmas CrossProduct` | 2 / 0 | `SIGMAS` |
| [Sigmas DeleteBelowFloor](#node-227) | `Sigmas DeleteBelowFloor` | 2 / 0 | `SIGMAS` |
| [Sigmas DeleteDuplicates](#node-228) | `Sigmas DeleteDuplicates` | 1 / 0 | `SIGMAS` |
| [Sigmas DotProduct](#node-229) | `Sigmas DotProduct` | 3 / 0 | `SIGMAS` |
| [Sigmas Easing](#node-230) | `Sigmas Easing` | 6 / 0 | `SIGMAS` |

<a name="node-221"></a>

### Sigmas CNFInverse

Workflow ID `Sigmas CNFInverse` · Menu `RES4LYF/sigmas`

![Sigmas CNFInverse · wiring diagram](../docs-cn/art/node-221.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `time_steps` | `INT` | 5 to 100 |
| Required | `flow_type` | `COMBO` | Dropdown |
| Required | `reverse` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-222"></a>

### Sigmas CollatzIteration

Workflow ID `Sigmas CollatzIteration` · Menu `RES4LYF/sigmas`

![Sigmas CollatzIteration · wiring diagram](../docs-cn/art/node-222.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `iterations` | `INT` | 1 to 20 |
| Required | `scaling_factor` | `FLOAT` | 0.0001 to 10.0 |
| Required | `normalize_output` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-223"></a>

### Sigmas Concat

Workflow ID `Sigmas Concat` · Menu `RES4LYF/sigmas`

![Sigmas Concat · wiring diagram](../docs-cn/art/node-223.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas_1` | `SIGMAS` | Connected input |
| Required | `sigmas_2` | `SIGMAS` | Connected input |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-224"></a>

### Sigmas ConwaySequence

Workflow ID `Sigmas ConwaySequence` · Menu `RES4LYF/sigmas`

![Sigmas ConwaySequence · wiring diagram](../docs-cn/art/node-224.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 1 to 50 |
| Required | `sequence_type` | `COMBO` | Dropdown |
| Required | `normalize_range` | `BOOLEAN` | Boolean |
| Required | `min_value` | `FLOAT` | 0.0 to 10.0 |
| Required | `max_value` | `FLOAT` | 0.0 to 50.0 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-225"></a>

### Sigmas Count

Workflow ID `Sigmas Count` · Menu `RES4LYF/sigmas`

![Sigmas Count · wiring diagram](../docs-cn/art/node-225.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 1 | `count` | `INT` | Integer |

<a name="node-226"></a>

### Sigmas CrossProduct

Workflow ID `Sigmas CrossProduct` · Menu `RES4LYF/sigmas`

![Sigmas CrossProduct · wiring diagram](../docs-cn/art/node-226.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas_a` | `SIGMAS` | Connected input |
| Required | `sigmas_b` | `SIGMAS` | Connected input |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-227"></a>

### Sigmas DeleteBelowFloor

Workflow ID `Sigmas DeleteBelowFloor` · Menu `RES4LYF/sigmas`

![Sigmas DeleteBelowFloor · wiring diagram](../docs-cn/art/node-227.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `floor` | `FLOAT` | -10000 to 10000 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-228"></a>

### Sigmas DeleteDuplicates

Workflow ID `Sigmas DeleteDuplicates` · Menu `RES4LYF/sigmas`

![Sigmas DeleteDuplicates · wiring diagram](../docs-cn/art/node-228.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas_1` | `SIGMAS` | Connected input |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-229"></a>

### Sigmas DotProduct

Workflow ID `Sigmas DotProduct` · Menu `RES4LYF/sigmas`

![Sigmas DotProduct · wiring diagram](../docs-cn/art/node-229.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas_a` | `SIGMAS` | Connected input |
| Required | `sigmas_b` | `SIGMAS` | Connected input |
| Required | `normalize` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-230"></a>

### Sigmas Easing

Workflow ID `Sigmas Easing` · Menu `RES4LYF/sigmas`

![Sigmas Easing · wiring diagram](../docs-cn/art/node-230.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `easing_type` | `COMBO` | Dropdown |
| Required | `easing_mode` | `COMBO` | Dropdown |
| Required | `normalize_input` | `BOOLEAN` | Boolean |
| Required | `normalize_output` | `BOOLEAN` | Boolean |
| Required | `strength` | `FLOAT` | 0.1 to 10.0 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

[Node index](nodes.md) · [Previous](ports-22.md) · [Next](ports-24.md)
