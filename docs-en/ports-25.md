# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-24.md) · [Next](ports-26.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Sigmas InvLerp](#node-241) | `Sigmas InvLerp` | 3 / 0 | `SIGMAS` |
| [Sigmas KernelSmooth](#node-242) | `Sigmas KernelSmooth` | 4 / 0 | `SIGMAS` |
| [Sigmas LambertW](#node-243) | `Sigmas LambertW` | 5 / 0 | `SIGMAS` |
| [Sigmas LangevinDynamics](#node-244) | `Sigmas LangevinDynamics` | 6 / 0 | `SIGMAS` |
| [Sigmas Lerp](#node-245) | `Sigmas Lerp` | 4 / 0 | `SIGMAS` |
| [Sigmas LinearSine](#node-246) | `Sigmas LinearSine` | 5 / 0 | `SIGMAS` |
| [Sigmas Logarithm2](#node-247) | `Sigmas Logarithm2` | 3 / 0 | `SIGMAS` |
| [Sigmas Math1](#node-248) | `Sigmas Math1` | 10 / 3 | `SIGMAS` |
| [Sigmas Math3](#node-249) | `Sigmas Math3` | 3 / 18 | `SIGMAS` |
| [Sigmas Modulus](#node-250) | `Sigmas Modulus` | 2 / 0 | `SIGMAS` |

<a name="node-241"></a>

### Sigmas InvLerp

Workflow ID `Sigmas InvLerp` · Menu `RES4LYF/sigmas`

![Sigmas InvLerp · wiring diagram](../docs-cn/art/node-241.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `min_value` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `max_value` | `FLOAT` | -10000.0 to 10000.0 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-242"></a>

### Sigmas KernelSmooth

Workflow ID `Sigmas KernelSmooth` · Menu `RES4LYF/sigmas`

![Sigmas KernelSmooth · wiring diagram](../docs-cn/art/node-242.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `kernel` | `COMBO` | Dropdown |
| Required | `kernel_size` | `INT` | 3 to 51 |
| Required | `sigma` | `FLOAT` | 0.1 to 10.0 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-243"></a>

### Sigmas LambertW

Workflow ID `Sigmas LambertW` · Menu `RES4LYF/sigmas`

![Sigmas LambertW · wiring diagram](../docs-cn/art/node-243.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `branch` | `COMBO` | Dropdown |
| Required | `scale` | `FLOAT` | 0.01 to 10.0 |
| Required | `normalize_output` | `BOOLEAN` | Boolean |
| Required | `max_iterations` | `INT` | 5 to 100 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-244"></a>

### Sigmas LangevinDynamics

Workflow ID `Sigmas LangevinDynamics` · Menu `RES4LYF/sigmas`

![Sigmas LangevinDynamics · wiring diagram](../docs-cn/art/node-244.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 5 to 100 |
| Required | `start_value` | `FLOAT` | 0.1 to 50.0 |
| Required | `end_value` | `FLOAT` | 0.0 to 10.0 |
| Required | `temperature` | `FLOAT` | 0.01 to 10.0 |
| Required | `friction` | `FLOAT` | 0.1 to 10.0 |
| Required | `seed` | `INT` | 0 to 99999 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-245"></a>

### Sigmas Lerp

Workflow ID `Sigmas Lerp` · Menu `RES4LYF/sigmas`

![Sigmas Lerp · wiring diagram](../docs-cn/art/node-245.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas_a` | `SIGMAS` | Connected input |
| Required | `sigmas_b` | `SIGMAS` | Connected input |
| Required | `t` | `FLOAT` | 0.0 to 1.0 |
| Required | `ensure_length` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-246"></a>

### Sigmas LinearSine

Workflow ID `Sigmas LinearSine` · Menu `RES4LYF/sigmas`

![Sigmas LinearSine · wiring diagram](../docs-cn/art/node-246.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `amplitude` | `FLOAT` | 0.0 to 10.0 |
| Required | `frequency` | `FLOAT` | 0.0 to 10.0 |
| Required | `phase` | `FLOAT` | -6.28 to 6.28 |
| Required | `linear_weight` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-247"></a>

### Sigmas Logarithm2

Workflow ID `Sigmas Logarithm2` · Menu `RES4LYF/sigmas`

![Sigmas Logarithm2 · wiring diagram](../docs-cn/art/node-247.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `handle_negative` | `BOOLEAN` | Boolean |
| Required | `epsilon` | `FLOAT` | 1e-15 to 0.1 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-248"></a>

### Sigmas Math1

Workflow ID `Sigmas Math1` · Menu `RES4LYF/sigmas`

![Sigmas Math1 · wiring diagram](../docs-cn/art/node-248.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `start` | `INT` | 0 to 10000 |
| Required | `stop` | `INT` | 0 to 10000 |
| Required | `trim` | `INT` | -10000 to 0 |
| Required | `x` | `FLOAT` | -10000 to 10000 |
| Required | `y` | `FLOAT` | -10000 to 10000 |
| Required | `z` | `FLOAT` | -10000 to 10000 |
| Required | `f1` | `STRING` | Text |
| Required | `rescale` | `BOOLEAN` | Boolean |
| Required | `max1` | `FLOAT` | -10000 to 10000 |
| Required | `min1` | `FLOAT` | -10000 to 10000 |
| Optional | `a` | `SIGMAS` | Sigma schedule |
| Optional | `b` | `SIGMAS` | Sigma schedule |
| Optional | `c` | `SIGMAS` | Sigma schedule |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-249"></a>

### Sigmas Math3

Workflow ID `Sigmas Math3` · Menu `RES4LYF/sigmas`

![Sigmas Math3 · wiring diagram](../docs-cn/art/node-249.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `start` | `INT` | 0 to 10000 |
| Required | `stop` | `INT` | 0 to 10000 |
| Required | `trim` | `INT` | -10000 to 0 |
| Optional | `a` | `SIGMAS` | Sigma schedule |
| Optional | `b` | `SIGMAS` | Sigma schedule |
| Optional | `c` | `SIGMAS` | Sigma schedule |
| Optional | `x` | `FLOAT` | -10000 to 10000 |
| Optional | `y` | `FLOAT` | -10000 to 10000 |
| Optional | `z` | `FLOAT` | -10000 to 10000 |
| Optional | `f1` | `STRING` | Text |
| Optional | `rescale1` | `BOOLEAN` | Boolean |
| Optional | `max1` | `FLOAT` | -10000 to 10000 |
| Optional | `min1` | `FLOAT` | -10000 to 10000 |
| Optional | `f2` | `STRING` | Text |
| Optional | `rescale2` | `BOOLEAN` | Boolean |
| Optional | `max2` | `FLOAT` | -10000 to 10000 |
| Optional | `min2` | `FLOAT` | -10000 to 10000 |
| Optional | `f3` | `STRING` | Text |
| Optional | `rescale3` | `BOOLEAN` | Boolean |
| Optional | `max3` | `FLOAT` | -10000 to 10000 |
| Optional | `min3` | `FLOAT` | -10000 to 10000 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |
| Output 2 | `SIGMAS` | `SIGMAS` | Sigma schedule |
| Output 3 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-250"></a>

### Sigmas Modulus

Workflow ID `Sigmas Modulus` · Menu `RES4LYF/sigmas`

![Sigmas Modulus · wiring diagram](../docs-cn/art/node-250.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `divisor` | `FLOAT` | -1000 to 1000 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

[Node index](nodes.md) · [Previous](ports-24.md) · [Next](ports-26.md)
