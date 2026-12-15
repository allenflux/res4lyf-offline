# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-21.md) · [Next](ports-23.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Sigmas AdaptiveStep](#node-211) | `Sigmas AdaptiveStep` | 6 / 0 | `SIGMAS` |
| [Sigmas Add](#node-212) | `Sigmas Add` | 2 / 0 | `SIGMAS` |
| [Sigmas Append](#node-213) | `Sigmas Append` | 3 / 1 | `SIGMAS` |
| [Sigmas ArcCosine](#node-214) | `Sigmas ArcCosine` | 5 / 0 | `SIGMAS` |
| [Sigmas ArcSine](#node-215) | `Sigmas ArcSine` | 5 / 0 | `SIGMAS` |
| [Sigmas ArcTangent](#node-216) | `Sigmas ArcTangent` | 4 / 0 | `SIGMAS` |
| [Sigmas Attractor](#node-217) | `Sigmas Attractor` | 6 / 0 | `SIGMAS` |
| [Sigmas CatmullRom](#node-218) | `Sigmas CatmullRom` | 4 / 0 | `SIGMAS` |
| [Sigmas Chaos](#node-219) | `Sigmas Chaos` | 6 / 0 | `SIGMAS` |
| [Sigmas Cleanup](#node-220) | `Sigmas Cleanup` | 2 / 0 | `SIGMAS` |

<a name="node-211"></a>

### Sigmas AdaptiveStep

Workflow ID `Sigmas AdaptiveStep` · Menu `RES4LYF/sigmas`

![Sigmas AdaptiveStep · wiring diagram](../docs-cn/art/node-211.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `adaptation_type` | `COMBO` | Dropdown |
| Required | `sensitivity` | `FLOAT` | 0.1 to 10.0 |
| Required | `min_step` | `FLOAT` | 0.0001 to 1.0 |
| Required | `max_step` | `FLOAT` | 0.01 to 10.0 |
| Required | `target_steps` | `INT` | 0 to 1000 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-212"></a>

### Sigmas Add

Workflow ID `Sigmas Add` · Menu `RES4LYF/sigmas`

![Sigmas Add · wiring diagram](../docs-cn/art/node-212.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `addend` | `FLOAT` | -1000 to 1000 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-213"></a>

### Sigmas Append

Workflow ID `Sigmas Append` · Menu `RES4LYF/sigmas`

![Sigmas Append · wiring diagram](../docs-cn/art/node-213.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `value` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `count` | `INT` | 1 to 100 |
| Optional | `additional_sigmas` | `SIGMAS` | Sigma schedule |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-214"></a>

### Sigmas ArcCosine

Workflow ID `Sigmas ArcCosine` · Menu `RES4LYF/sigmas`

![Sigmas ArcCosine · wiring diagram](../docs-cn/art/node-214.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `normalize_input` | `BOOLEAN` | Boolean |
| Required | `scale_output` | `BOOLEAN` | Boolean |
| Required | `out_min` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `out_max` | `FLOAT` | -10000.0 to 10000.0 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-215"></a>

### Sigmas ArcSine

Workflow ID `Sigmas ArcSine` · Menu `RES4LYF/sigmas`

![Sigmas ArcSine · wiring diagram](../docs-cn/art/node-215.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `normalize_input` | `BOOLEAN` | Boolean |
| Required | `scale_output` | `BOOLEAN` | Boolean |
| Required | `out_min` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `out_max` | `FLOAT` | -10000.0 to 10000.0 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-216"></a>

### Sigmas ArcTangent

Workflow ID `Sigmas ArcTangent` · Menu `RES4LYF/sigmas`

![Sigmas ArcTangent · wiring diagram](../docs-cn/art/node-216.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `scale_output` | `BOOLEAN` | Boolean |
| Required | `out_min` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `out_max` | `FLOAT` | -10000.0 to 10000.0 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-217"></a>

### Sigmas Attractor

Workflow ID `Sigmas Attractor` · Menu `RES4LYF/sigmas`

![Sigmas Attractor · wiring diagram](../docs-cn/art/node-217.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `attractor` | `COMBO` | Dropdown |
| Required | `iterations` | `INT` | 1 to 50 |
| Required | `dt` | `FLOAT` | 0.001 to 0.1 |
| Required | `component` | `COMBO` | Dropdown |
| Required | `normalize_output` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-218"></a>

### Sigmas CatmullRom

Workflow ID `Sigmas CatmullRom` · Menu `RES4LYF/sigmas`

![Sigmas CatmullRom · wiring diagram](../docs-cn/art/node-218.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `tension` | `FLOAT` | 0.0 to 1.0 |
| Required | `points` | `INT` | 5 to 1000 |
| Required | `boundary_condition` | `COMBO` | Dropdown |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-219"></a>

### Sigmas Chaos

Workflow ID `Sigmas Chaos` · Menu `RES4LYF/sigmas`

![Sigmas Chaos · wiring diagram](../docs-cn/art/node-219.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `system` | `COMBO` | Dropdown |
| Required | `parameter` | `FLOAT` | 0.1 to 5.0 |
| Required | `iterations` | `INT` | 1 to 100 |
| Required | `normalize_output` | `BOOLEAN` | Boolean |
| Required | `use_as_seed` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-220"></a>

### Sigmas Cleanup

Workflow ID `Sigmas Cleanup` · Menu `RES4LYF/sigmas`

![Sigmas Cleanup · wiring diagram](../docs-cn/art/node-220.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `sigmin` | `FLOAT` | 0 to 1000 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

[Node index](nodes.md) · [Previous](ports-21.md) · [Next](ports-23.md)
