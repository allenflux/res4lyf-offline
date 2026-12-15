# RES4LYF

[简体中文](README.md) · English

## About

Experiment with sampling algorithms, noise generation, and reference guidance. Compare how individual choices affect image structure and texture.

**Features**

- Separate noise types for initialization and SDE sampling
- Configurable combinations of explicit and implicit samplers
- Custom sampling guidance controls

<details>
<summary>Supported options for common parameters</summary>

- [Legacy2\_ClownsharKSampler](docs-en/ports-09.md#node-81) · `noise_mode_sde`  
  `none` · `hard_sq` · `hard` · `lorentzian` · `soft` · `soft-linear` · `softer` · `eps` · `sinusoidal` · `exp` · `vpsde` · `hard_var`
- [Legacy2\_ClownsharKSampler](docs-en/ports-09.md#node-81) · `sampler_mode`  
  `standard` · `unsample` · `resample`
- [Legacy2\_ClownsharKSampler](docs-en/ports-09.md#node-81) · `scheduler`  
  `simple` · `sgm_uniform` · `karras` · `exponential` · `ddim_uniform` · `beta` · `normal` · `linear_quadratic` · `kl_optimal` · `bong_tangent` · `beta57`

</details>

<a name="catalog"></a>

[Browse all 300 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Compare textures across sampling algorithms</summary>

1. Fix the model and seed.
2. Choose a noise type.
3. Switch sampling algorithms.
4. Compare textures and contours.

Nodes · [Legacy2\_ClownsharKSampler](docs-en/ports-09.md#node-81)

![Compare textures across sampling algorithms (Chinese diagram)](docs-cn/art/workflow.svg)

![Legacy2_ClownsharKSampler wiring diagram](docs-cn/art/node-081.svg)

</details>

<details>
<summary>Clip a crop to the canvas</summary>

A `32 × 48` crop starting at `(72, 32)` on a `96 × 64` image is clipped at the right and bottom edges.

Example node · [Image Crop Location Exact](docs-en/ports-03.md#node-27)

![Clip a crop to the canvas](docs-cn/art/node-027.svg)

</details>

## ComfyUI workflow

[Clip a crop to the canvas · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/175-res4lyf-boundary-crop.json)

The preview should measure `24 × 32` pixels.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install res4lyf-offline@1.1.4 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Legacy2_ClownsharKSampler`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
