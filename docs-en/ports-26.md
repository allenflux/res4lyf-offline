# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-25.md) · [Next](ports-27.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Sigmas Mult](#node-251) | `Sigmas Mult` | 2 / 1 | `SIGMAS` |
| [Sigmas Noise Inversion](#node-252) | `Sigmas Noise Inversion` | 1 / 0 | `SIGMAS` |
| [Sigmas NormalizingFlows](#node-253) | `Sigmas NormalizingFlows` | 6 / 0 | `SIGMAS` |
| [Sigmas Pad](#node-254) | `Sigmas Pad` | 2 / 0 | `SIGMAS` |
| [Sigmas Percentile](#node-255) | `Sigmas Percentile` | 6 / 0 | `SIGMAS` |
| [Sigmas PersistentHomology](#node-256) | `Sigmas PersistentHomology` | 6 / 0 | `SIGMAS` |
| [Sigmas Power](#node-257) | `Sigmas Power` | 2 / 0 | `SIGMAS` |
| [Sigmas QuantileNorm](#node-258) | `Sigmas QuantileNorm` | 3 / 1 | `SIGMAS` |
| [Sigmas Quotient](#node-259) | `Sigmas Quotient` | 2 / 0 | `SIGMAS` |
| [Sigmas ReactionDiffusion](#node-260) | `Sigmas ReactionDiffusion` | 9 / 0 | `SIGMAS` |

<a name="node-251"></a>

### Sigmas Mult

Workflow ID `Sigmas Mult` · Menu `RES4LYF/sigmas`

![Sigmas Mult · wiring diagram](../docs-cn/art/node-251.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `multiplier` | `FLOAT` | -10000 to 10000 |
| Optional | `sigmas2` | `SIGMAS` | Sigma schedule |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-252"></a>

### Sigmas Noise Inversion

Workflow ID `Sigmas Noise Inversion` · Menu `RES4LYF/sigmas`

![Sigmas Noise Inversion · wiring diagram](../docs-cn/art/node-252.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Output 1 | `sigmas_fwd` | `SIGMAS` | Sigma schedule |
| Output 2 | `sigmas_rev` | `SIGMAS` | Sigma schedule |

<a name="node-253"></a>

### Sigmas NormalizingFlows

Workflow ID `Sigmas NormalizingFlows` · Menu `RES4LYF/sigmas`

![Sigmas NormalizingFlows · wiring diagram](../docs-cn/art/node-253.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 5 to 100 |
| Required | `start_value` | `FLOAT` | 0.1 to 50.0 |
| Required | `end_value` | `FLOAT` | 0.0 to 10.0 |
| Required | `flow_type` | `COMBO` | Dropdown |
| Required | `num_transforms` | `INT` | 1 to 10 |
| Required | `seed` | `INT` | 0 to 99999 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-254"></a>

### Sigmas Pad

Workflow ID `Sigmas Pad` · Menu `RES4LYF/sigmas`

![Sigmas Pad · wiring diagram](../docs-cn/art/node-254.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `value` | `FLOAT` | -10000 to 10000 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-255"></a>

### Sigmas Percentile

Workflow ID `Sigmas Percentile` · Menu `RES4LYF/sigmas`

![Sigmas Percentile · wiring diagram](../docs-cn/art/node-255.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `percentile_min` | `FLOAT` | 0.0 to 49.0 |
| Required | `percentile_max` | `FLOAT` | 51.0 to 100.0 |
| Required | `target_min` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `target_max` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `clip_outliers` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-256"></a>

### Sigmas PersistentHomology

Workflow ID `Sigmas PersistentHomology` · Menu `RES4LYF/sigmas`

![Sigmas PersistentHomology · wiring diagram](../docs-cn/art/node-256.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 5 to 100 |
| Required | `start_value` | `FLOAT` | 0.1 to 50.0 |
| Required | `end_value` | `FLOAT` | 0.0 to 10.0 |
| Required | `persistence_type` | `COMBO` | Dropdown |
| Required | `birth_density` | `FLOAT` | 0.0 to 1.0 |
| Required | `death_density` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-257"></a>

### Sigmas Power

Workflow ID `Sigmas Power` · Menu `RES4LYF/sigmas`

![Sigmas Power · wiring diagram](../docs-cn/art/node-257.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `power` | `FLOAT` | -100 to 100 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-258"></a>

### Sigmas QuantileNorm

Workflow ID `Sigmas QuantileNorm` · Menu `RES4LYF/sigmas`

![Sigmas QuantileNorm · wiring diagram](../docs-cn/art/node-258.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `target_distribution` | `COMBO` | Dropdown |
| Required | `num_quantiles` | `INT` | 10 to 1000 |
| Optional | `reference_sigmas` | `SIGMAS` | Sigma schedule |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-259"></a>

### Sigmas Quotient

Workflow ID `Sigmas Quotient` · Menu `RES4LYF/sigmas`

![Sigmas Quotient · wiring diagram](../docs-cn/art/node-259.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `divisor` | `FLOAT` | -1000 to 1000 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-260"></a>

### Sigmas ReactionDiffusion

Workflow ID `Sigmas ReactionDiffusion` · Menu `RES4LYF/sigmas`

![Sigmas ReactionDiffusion · wiring diagram](../docs-cn/art/node-260.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `system` | `COMBO` | Dropdown |
| Required | `iterations` | `INT` | 1 to 100 |
| Required | `dt` | `FLOAT` | 0.01 to 1.0 |
| Required | `param_a` | `FLOAT` | 0.01 to 0.1 |
| Required | `param_b` | `FLOAT` | 0.01 to 0.1 |
| Required | `diffusion_a` | `FLOAT` | 0.01 to 1.0 |
| Required | `diffusion_b` | `FLOAT` | 0.01 to 1.0 |
| Required | `normalize_output` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

[Node index](nodes.md) · [Previous](ports-25.md) · [Next](ports-27.md)
