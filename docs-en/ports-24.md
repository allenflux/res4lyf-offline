# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-23.md) · [Next](ports-25.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Sigmas Fmod](#node-231) | `Sigmas Fmod` | 2 / 0 | `SIGMAS` |
| [Sigmas Frac](#node-232) | `Sigmas Frac` | 1 / 0 | `SIGMAS` |
| [Sigmas From Text](#node-233) | `Sigmas From Text` | 1 / 0 | `SIGMAS` |
| [Sigmas GammaBeta](#node-234) | `Sigmas GammaBeta` | 7 / 0 | `SIGMAS` |
| [Sigmas Gaussian](#node-235) | `Sigmas Gaussian` | 5 / 0 | `SIGMAS` |
| [Sigmas GaussianCDF](#node-236) | `Sigmas GaussianCDF` | 4 / 0 | `SIGMAS` |
| [Sigmas GilbreathSequence](#node-237) | `Sigmas GilbreathSequence` | 5 / 0 | `SIGMAS` |
| [Sigmas HarmonicDecay](#node-238) | `Sigmas HarmonicDecay` | 6 / 0 | `SIGMAS` |
| [Sigmas Hyperbolic](#node-239) | `Sigmas Hyperbolic` | 4 / 0 | `SIGMAS` |
| [Sigmas If](#node-240) | `Sigmas If` | 5 / 0 | `SIGMAS` |

<a name="node-231"></a>

### Sigmas Fmod

Workflow ID `Sigmas Fmod` · Menu `RES4LYF/sigmas`

![Sigmas Fmod · wiring diagram](../docs-cn/art/node-231.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `divisor` | `FLOAT` | 0.0001 to 10000.0 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-232"></a>

### Sigmas Frac

Workflow ID `Sigmas Frac` · Menu `RES4LYF/sigmas`

![Sigmas Frac · wiring diagram](../docs-cn/art/node-232.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-233"></a>

### Sigmas From Text

Workflow ID `Sigmas From Text` · Menu `RES4LYF/sigmas`

![Sigmas From Text · wiring diagram](../docs-cn/art/node-233.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `text` | `STRING` | Text |
| Output 1 | `sigmas` | `SIGMAS` | Sigma schedule |

<a name="node-234"></a>

### Sigmas GammaBeta

Workflow ID `Sigmas GammaBeta` · Menu `RES4LYF/sigmas`

![Sigmas GammaBeta · wiring diagram](../docs-cn/art/node-234.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `function` | `COMBO` | Dropdown |
| Required | `offset` | `FLOAT` | -10.0 to 10.0 |
| Required | `scale` | `FLOAT` | 0.01 to 10.0 |
| Required | `parameter_a` | `FLOAT` | 0.1 to 10.0 |
| Required | `parameter_b` | `FLOAT` | 0.1 to 10.0 |
| Required | `normalize_output` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-235"></a>

### Sigmas Gaussian

Workflow ID `Sigmas Gaussian` · Menu `RES4LYF/sigmas`

![Sigmas Gaussian · wiring diagram](../docs-cn/art/node-235.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `mean` | `FLOAT` | -10.0 to 10.0 |
| Required | `std` | `FLOAT` | 0.01 to 10.0 |
| Required | `operation` | `COMBO` | `pdf` / `cdf` / `inverse_cdf` / `transform` / `modulate` |
| Required | `normalize_output` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-236"></a>

### Sigmas GaussianCDF

Workflow ID `Sigmas GaussianCDF` · Menu `RES4LYF/sigmas`

![Sigmas GaussianCDF · wiring diagram](../docs-cn/art/node-236.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `mu` | `FLOAT` | -10.0 to 10.0 |
| Required | `sigma` | `FLOAT` | 0.01 to 10.0 |
| Required | `normalize_output` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-237"></a>

### Sigmas GilbreathSequence

Workflow ID `Sigmas GilbreathSequence` · Menu `RES4LYF/sigmas`

![Sigmas GilbreathSequence · wiring diagram](../docs-cn/art/node-237.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 10 to 100 |
| Required | `levels` | `INT` | 1 to 10 |
| Required | `normalize_range` | `BOOLEAN` | Boolean |
| Required | `min_value` | `FLOAT` | 0.0 to 10.0 |
| Required | `max_value` | `FLOAT` | 0.0 to 50.0 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-238"></a>

### Sigmas HarmonicDecay

Workflow ID `Sigmas HarmonicDecay` · Menu `RES4LYF/sigmas`

![Sigmas HarmonicDecay · wiring diagram](../docs-cn/art/node-238.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 1 to 1000 |
| Required | `start_value` | `FLOAT` | 0.0 to 100.0 |
| Required | `end_value` | `FLOAT` | 0.0 to 100.0 |
| Required | `harmonic_offset` | `FLOAT` | 0.0 to 10.0 |
| Required | `decay_rate` | `FLOAT` | 0.1 to 10.0 |
| Required | `pad_end` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-239"></a>

### Sigmas Hyperbolic

Workflow ID `Sigmas Hyperbolic` · Menu `RES4LYF/sigmas`

![Sigmas Hyperbolic · wiring diagram](../docs-cn/art/node-239.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `function` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 0.01 to 10.0 |
| Required | `normalize_output` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-240"></a>

### Sigmas If

Workflow ID `Sigmas If` · Menu `RES4LYF/sigmas`

![Sigmas If · wiring diagram](../docs-cn/art/node-240.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `condition_sigmas` | `SIGMAS` | Connected input |
| Required | `true_sigmas` | `SIGMAS` | Connected input |
| Required | `false_sigmas` | `SIGMAS` | Connected input |
| Required | `threshold` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `comp_type` | `COMBO` | Dropdown |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

[Node index](nodes.md) · [Previous](ports-23.md) · [Next](ports-25.md)
