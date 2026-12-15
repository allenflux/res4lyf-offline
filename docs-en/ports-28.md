# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-27.md) · [Next](ports-29.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Sigmas StepwiseMultirate](#node-271) | `Sigmas StepwiseMultirate` | 6 / 0 | `SIGMAS` |
| [Sigmas TimeStep](#node-272) | `Sigmas TimeStep` | 4 / 0 | `SIGMAS` |
| [Sigmas Truncate](#node-273) | `Sigmas Truncate` | 2 / 0 | `SIGMAS` |
| [Sigmas Unpad](#node-274) | `Sigmas Unpad` | 1 / 0 | `SIGMAS` |
| [Sigmas Variance Floor](#node-275) | `Sigmas Variance Floor` | 1 / 0 | `SIGMAS` |
| [Sigmas ZetaEta](#node-276) | `Sigmas ZetaEta` | 6 / 0 | `SIGMAS` |
| [Sigmas2 Add](#node-277) | `Sigmas2 Add` | 2 / 0 | `SIGMAS` |
| [Sigmas2 Mult](#node-278) | `Sigmas2 Mult` | 2 / 0 | `SIGMAS` |
| [SigmasPreview](#node-279) | `SigmasPreview` | 3 / 0 | `IMAGE` |
| [SigmasSchedulePreview](#node-280) | `SigmasSchedulePreview` | 10 / 1 | Output node |

<a name="node-271"></a>

### Sigmas StepwiseMultirate

Workflow ID `Sigmas StepwiseMultirate` · Menu `RES4LYF/sigmas`

![Sigmas StepwiseMultirate · wiring diagram](../docs-cn/art/node-271.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 1 to 1000 |
| Required | `rates` | `STRING` | Text |
| Required | `boundaries` | `STRING` | Text |
| Required | `start_value` | `FLOAT` | 0.0 to 100.0 |
| Required | `end_value` | `FLOAT` | 0.0 to 100.0 |
| Required | `pad_end` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-272"></a>

### Sigmas TimeStep

Workflow ID `Sigmas TimeStep` · Menu `RES4LYF/sigmas`

![Sigmas TimeStep · wiring diagram](../docs-cn/art/node-272.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `dt` | `FLOAT` | 0.0001 to 10.0 |
| Required | `scaling` | `COMBO` | Dropdown |
| Required | `decay` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-273"></a>

### Sigmas Truncate

Workflow ID `Sigmas Truncate` · Menu `RES4LYF/sigmas`

![Sigmas Truncate · wiring diagram](../docs-cn/art/node-273.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `sigmas_until` | `INT` | 0 to 1000 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-274"></a>

### Sigmas Unpad

Workflow ID `Sigmas Unpad` · Menu `RES4LYF/sigmas`

![Sigmas Unpad · wiring diagram](../docs-cn/art/node-274.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-275"></a>

### Sigmas Variance Floor

Workflow ID `Sigmas Variance Floor` · Menu `RES4LYF/sigmas`

![Sigmas Variance Floor · wiring diagram](../docs-cn/art/node-275.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-276"></a>

### Sigmas ZetaEta

Workflow ID `Sigmas ZetaEta` · Menu `RES4LYF/sigmas`

![Sigmas ZetaEta · wiring diagram](../docs-cn/art/node-276.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `function` | `COMBO` | Dropdown |
| Required | `offset` | `FLOAT` | -10.0 to 10.0 |
| Required | `scale` | `FLOAT` | 0.01 to 10.0 |
| Required | `normalize_output` | `BOOLEAN` | Boolean |
| Required | `approx_terms` | `INT` | 10 to 1000 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-277"></a>

### Sigmas2 Add

Workflow ID `Sigmas2 Add` · Menu `RES4LYF/sigmas`

![Sigmas2 Add · wiring diagram](../docs-cn/art/node-277.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas_1` | `SIGMAS` | Connected input |
| Required | `sigmas_2` | `SIGMAS` | Connected input |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-278"></a>

### Sigmas2 Mult

Workflow ID `Sigmas2 Mult` · Menu `RES4LYF/sigmas`

![Sigmas2 Mult · wiring diagram](../docs-cn/art/node-278.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas_1` | `SIGMAS` | Connected input |
| Required | `sigmas_2` | `SIGMAS` | Connected input |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-279"></a>

### SigmasPreview

Workflow ID `SigmasPreview` · Menu `RES4LYF/sigmas`

![SigmasPreview · wiring diagram](../docs-cn/art/node-279.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `print_as_list` | `BOOLEAN` | Boolean |
| Required | `line_color` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-280"></a>

### SigmasSchedulePreview

Workflow ID `SigmasSchedulePreview` · Menu `RES4LYF/sigmas`

![SigmasSchedulePreview · wiring diagram](../docs-cn/art/node-280.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `noise_mode` | `COMBO` | Dropdown |
| Required | `eta` | `FLOAT` | -1000.0 to 1000.0 |
| Required | `s_noise` | `FLOAT` | -1000.0 to 1000.0 |
| Required | `denoise` | `FLOAT` | -10000 to 10000 |
| Required | `denoise_alt` | `FLOAT` | -10000 to 10000 |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `plot_max` | `FLOAT` | -10000 to 10000 |
| Required | `plot_min` | `FLOAT` | -10000 to 10000 |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-27.md) · [Next](ports-29.md)
