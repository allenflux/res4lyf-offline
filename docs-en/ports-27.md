# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-26.md) · [Next](ports-28.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Sigmas Resample](#node-261) | `Sigmas Resample` | 5 / 0 | `SIGMAS` |
| [Sigmas Rescale](#node-262) | `Sigmas Rescale` | 3 / 0 | `SIGMAS` |
| [Sigmas RiemannianFlow](#node-263) | `Sigmas RiemannianFlow` | 5 / 0 | `SIGMAS` |
| [Sigmas SetFloor](#node-264) | `Sigmas SetFloor` | 3 / 0 | `SIGMAS` |
| [Sigmas Sigmoid](#node-265) | `Sigmas Sigmoid` | 5 / 0 | `SIGMAS` |
| [Sigmas SmoothStep](#node-266) | `Sigmas SmoothStep` | 4 / 0 | `SIGMAS` |
| [Sigmas Split](#node-267) | `Sigmas Split` | 3 / 0 | `SIGMAS` |
| [Sigmas Split Value](#node-268) | `Sigmas Split Value` | 3 / 0 | `SIGMAS` |
| [Sigmas SquareRoot](#node-269) | `Sigmas SquareRoot` | 2 / 0 | `SIGMAS` |
| [Sigmas Start](#node-270) | `Sigmas Start` | 2 / 0 | `SIGMAS` |

<a name="node-261"></a>

### Sigmas Resample

Workflow ID `Sigmas Resample` · Menu `RES4LYF/sigmas`

![Sigmas Resample · wiring diagram](../docs-cn/art/node-261.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas_in` | `SIGMAS` | Connected input |
| Required | `output_length` | `INT` | 0 to 10000 |
| Required | `mode` | `COMBO` | `linear` / `nearest` / `polynomial` / `exponential` / `power` / `model` |
| Required | `order` | `INT` | 1 to 64 |
| Required | `rescale_after` | `BOOLEAN` | Boolean |
| Output 1 | `sigmas` | `SIGMAS` | Sigma schedule |

<a name="node-262"></a>

### Sigmas Rescale

Workflow ID `Sigmas Rescale` · Menu `RES4LYF/sigmas`

![Sigmas Rescale · wiring diagram](../docs-cn/art/node-262.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `start` | `FLOAT` | -10000 to 10000 |
| Required | `end` | `FLOAT` | -10000 to 10000 |
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 1 | `sigmas_rescaled` | `SIGMAS` | Sigma schedule |

<a name="node-263"></a>

### Sigmas RiemannianFlow

Workflow ID `Sigmas RiemannianFlow` · Menu `RES4LYF/sigmas`

![Sigmas RiemannianFlow · wiring diagram](../docs-cn/art/node-263.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 5 to 100 |
| Required | `metric_type` | `COMBO` | Dropdown |
| Required | `curvature` | `FLOAT` | 0.1 to 10.0 |
| Required | `start_value` | `FLOAT` | 0.1 to 50.0 |
| Required | `end_value` | `FLOAT` | 0.0 to 10.0 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-264"></a>

### Sigmas SetFloor

Workflow ID `Sigmas SetFloor` · Menu `RES4LYF/sigmas`

![Sigmas SetFloor · wiring diagram](../docs-cn/art/node-264.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `floor` | `FLOAT` | -10000 to 10000 |
| Required | `new_floor` | `FLOAT` | -10000 to 10000 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-265"></a>

### Sigmas Sigmoid

Workflow ID `Sigmas Sigmoid` · Menu `RES4LYF/sigmas`

![Sigmas Sigmoid · wiring diagram](../docs-cn/art/node-265.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `variant` | `COMBO` | Dropdown |
| Required | `gain` | `FLOAT` | 0.01 to 10.0 |
| Required | `offset` | `FLOAT` | -10.0 to 10.0 |
| Required | `normalize_output` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-266"></a>

### Sigmas SmoothStep

Workflow ID `Sigmas SmoothStep` · Menu `RES4LYF/sigmas`

![Sigmas SmoothStep · wiring diagram](../docs-cn/art/node-266.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `edge0` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `edge1` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `mode` | `COMBO` | `smoothstep` / `smootherstep` |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-267"></a>

### Sigmas Split

Workflow ID `Sigmas Split` · Menu `RES4LYF/sigmas`

![Sigmas Split · wiring diagram](../docs-cn/art/node-267.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `sigmas_start` | `INT` | 0 to 1000 |
| Required | `sigmas_end` | `INT` | 0 to 1000 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-268"></a>

### Sigmas Split Value

Workflow ID `Sigmas Split Value` · Menu `RES4LYF/sigmas`

![Sigmas Split Value · wiring diagram](../docs-cn/art/node-268.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `split_value` | `FLOAT` | 0.0 to 80085.0 |
| Required | `bias_split_up` | `BOOLEAN` | Boolean |
| Output 1 | `high_sigmas` | `SIGMAS` | Sigma schedule |
| Output 2 | `low_sigmas` | `SIGMAS` | Sigma schedule |

<a name="node-269"></a>

### Sigmas SquareRoot

Workflow ID `Sigmas SquareRoot` · Menu `RES4LYF/sigmas`

![Sigmas SquareRoot · wiring diagram](../docs-cn/art/node-269.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `handle_negative` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-270"></a>

### Sigmas Start

Workflow ID `Sigmas Start` · Menu `RES4LYF/sigmas`

![Sigmas Start · wiring diagram](../docs-cn/art/node-270.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `sigmas_until` | `INT` | 0 to 1000 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

[Node index](nodes.md) · [Previous](ports-26.md) · [Next](ports-28.md)
