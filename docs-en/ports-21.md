# RES4LYF · Node reference

[Node index](nodes.md) · [Previous](ports-20.md) · [Next](ports-22.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ClownScheduler](#node-201) | `ClownScheduler` | 9 / 1 | `SIGMAS` |
| [Constant Scheduler](#node-202) | `Constant Scheduler` | 4 / 0 | `SIGMAS` |
| [Linear Quadratic Advanced](#node-203) | `Linear Quadratic Advanced` | 5 / 0 | `SIGMAS` |
| [Sigmas Iteration Karras](#node-204) | `Sigmas Iteration Karras` | 7 / 2 | `SIGMAS` |
| [Sigmas Iteration Polyexp](#node-205) | `Sigmas Iteration Polyexp` | 7 / 2 | `SIGMAS` |
| [Tan Scheduler](#node-206) | `Tan Scheduler` | 7 / 0 | `SIGMAS` |
| [Tan Scheduler 2](#node-207) | `Tan Scheduler 2` | 10 / 0 | `SIGMAS` |
| [Tan Scheduler 2 Simple](#node-208) | `Tan Scheduler 2 Simple` | 9 / 0 | `SIGMAS` |
| [Sigmas Abs](#node-209) | `Sigmas Abs` | 1 / 0 | `SIGMAS` |
| [Sigmas AdaptiveNoiseFloor](#node-210) | `Sigmas AdaptiveNoiseFloor` | 4 / 0 | `SIGMAS` |

<a name="node-201"></a>

### ClownScheduler

Workflow ID `ClownScheduler` · Menu `RES4LYF/schedulers`

![ClownScheduler · wiring diagram](../docs-cn/art/node-201.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pad_start_value` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `start_value` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `end_value` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `pad_end_value` | `FLOAT` | -10000.0 to 10000.0 |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `scheduler_start_step` | `INT` | 0 to 10000 |
| Required | `scheduler_end_step` | `INT` | -1 to 10000 |
| Required | `total_steps` | `INT` | -1 to 10000 |
| Required | `flip_schedule` | `BOOLEAN` | Boolean |
| Optional | `model` | `MODEL` | Diffusion model |
| Output 1 | `sigmas` | `SIGMAS` | Sigma schedule |

<a name="node-202"></a>

### Constant Scheduler

Workflow ID `Constant Scheduler` · Menu `RES4LYF/schedulers`

![Constant Scheduler · wiring diagram](../docs-cn/art/node-202.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 0 to 100000 |
| Required | `value_start` | `FLOAT` | -100000 to 100000 |
| Required | `value_end` | `FLOAT` | -100000 to 100000 |
| Required | `cutoff_percent` | `FLOAT` | 0 to 1 |
| Output 1 | `sigmas` | `SIGMAS` | Sigma schedule |

<a name="node-203"></a>

### Linear Quadratic Advanced

Workflow ID `Linear Quadratic Advanced` · Menu `RES4LYF/schedulers`

![Linear Quadratic Advanced · wiring diagram](../docs-cn/art/node-203.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `steps` | `INT` | 0 to 100000 |
| Required | `denoise` | `FLOAT` | -100000 to 100000 |
| Required | `inflection_percent` | `FLOAT` | 0 to 1 |
| Required | `threshold_noise` | `FLOAT` | 0.001 to 1.0 |
| Output 1 | `sigmas` | `SIGMAS` | Sigma schedule |

<a name="node-204"></a>

### Sigmas Iteration Karras

Workflow ID `Sigmas Iteration Karras` · Menu `RES4LYF/schedulers`

![Sigmas Iteration Karras · wiring diagram](../docs-cn/art/node-204.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps_up` | `INT` | 0 to 10000 |
| Required | `steps_down` | `INT` | 0 to 10000 |
| Required | `rho_up` | `FLOAT` | -10000 to 10000 |
| Required | `rho_down` | `FLOAT` | -10000 to 10000 |
| Required | `s_min_start` | `FLOAT` | -10000 to 10000 |
| Required | `s_max` | `FLOAT` | -10000 to 10000 |
| Required | `s_min_end` | `FLOAT` | -10000 to 10000 |
| Optional | `momentums` | `SIGMAS` | Sigma schedule |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 1 | `momentums` | `SIGMAS` | Sigma schedule |
| Output 2 | `sigmas` | `SIGMAS` | Sigma schedule |

<a name="node-205"></a>

### Sigmas Iteration Polyexp

Workflow ID `Sigmas Iteration Polyexp` · Menu `RES4LYF/schedulers`

![Sigmas Iteration Polyexp · wiring diagram](../docs-cn/art/node-205.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps_up` | `INT` | 0 to 10000 |
| Required | `steps_down` | `INT` | 0 to 10000 |
| Required | `rho_up` | `FLOAT` | -10000 to 10000 |
| Required | `rho_down` | `FLOAT` | -10000 to 10000 |
| Required | `s_min_start` | `FLOAT` | -10000 to 10000 |
| Required | `s_max` | `FLOAT` | -10000 to 10000 |
| Required | `s_min_end` | `FLOAT` | -10000 to 10000 |
| Optional | `momentums` | `SIGMAS` | Sigma schedule |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 1 | `momentums` | `SIGMAS` | Sigma schedule |
| Output 2 | `sigmas` | `SIGMAS` | Sigma schedule |

<a name="node-206"></a>

### Tan Scheduler

Workflow ID `Tan Scheduler` · Menu `RES4LYF/schedulers`

![Tan Scheduler · wiring diagram](../docs-cn/art/node-206.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 0 to 100000 |
| Required | `offset` | `FLOAT` | 0 to 100000 |
| Required | `slope` | `FLOAT` | -100000 to 100000 |
| Required | `start` | `FLOAT` | -100000 to 100000 |
| Required | `end` | `FLOAT` | -100000 to 100000 |
| Required | `sgm` | `BOOLEAN` | Boolean |
| Required | `pad` | `BOOLEAN` | Boolean |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-207"></a>

### Tan Scheduler 2

Workflow ID `Tan Scheduler 2` · Menu `RES4LYF/schedulers`

![Tan Scheduler 2 · wiring diagram](../docs-cn/art/node-207.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 0 to 100000 |
| Required | `midpoint` | `INT` | 0 to 100000 |
| Required | `pivot_1` | `INT` | 0 to 100000 |
| Required | `pivot_2` | `INT` | 0 to 100000 |
| Required | `slope_1` | `FLOAT` | -100000 to 100000 |
| Required | `slope_2` | `FLOAT` | -100000 to 100000 |
| Required | `start` | `FLOAT` | -100000 to 100000 |
| Required | `middle` | `FLOAT` | -100000 to 100000 |
| Required | `end` | `FLOAT` | -100000 to 100000 |
| Required | `pad` | `BOOLEAN` | Boolean |
| Output 1 | `sigmas` | `SIGMAS` | Sigma schedule |

<a name="node-208"></a>

### Tan Scheduler 2 Simple

Workflow ID `Tan Scheduler 2 Simple` · Menu `RES4LYF/schedulers`

![Tan Scheduler 2 Simple · wiring diagram](../docs-cn/art/node-208.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps` | `INT` | 0 to 100000 |
| Required | `pivot_1` | `FLOAT` | -100000 to 100000 |
| Required | `pivot_2` | `FLOAT` | -100000 to 100000 |
| Required | `slope_1` | `FLOAT` | -100000 to 100000 |
| Required | `slope_2` | `FLOAT` | -100000 to 100000 |
| Required | `start` | `FLOAT` | -100000 to 100000 |
| Required | `middle` | `FLOAT` | -100000 to 100000 |
| Required | `end` | `FLOAT` | -100000 to 100000 |
| Required | `pad` | `BOOLEAN` | Boolean |
| Output 1 | `sigmas` | `SIGMAS` | Sigma schedule |

<a name="node-209"></a>

### Sigmas Abs

Workflow ID `Sigmas Abs` · Menu `RES4LYF/sigmas`

![Sigmas Abs · wiring diagram](../docs-cn/art/node-209.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-210"></a>

### Sigmas AdaptiveNoiseFloor

Workflow ID `Sigmas AdaptiveNoiseFloor` · Menu `RES4LYF/sigmas`

![Sigmas AdaptiveNoiseFloor · wiring diagram](../docs-cn/art/node-210.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Connected input |
| Required | `min_noise_level` | `FLOAT` | 0.0 to 1.0 |
| Required | `adaptation_factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `window_size` | `INT` | 1 to 10 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

[Node index](nodes.md) · [Previous](ports-20.md) · [Next](ports-22.md)
