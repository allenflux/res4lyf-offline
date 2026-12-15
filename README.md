# RES4LYF

简体中文 · [English](README.en.md)

## 简介

将采样算法、噪声构造和参考图引导拆成可组合的组件。

**主要功能**

- 分别选择初始噪声和 SDE 采样噪声类型
- 可组合显式和隐式采样器
- 支持自定义采样引导参数

<details>
<summary>常用参数的可选值</summary>

- [Legacy2\_ClownsharKSampler](docs-cn/ports-09.md#node-81) · `noise_mode_sde`  
  `none` · `hard_sq` · `hard` · `lorentzian` · `soft` · `soft-linear` · `softer` · `eps` · `sinusoidal` · `exp` · `vpsde` · `hard_var`
- [Legacy2\_ClownsharKSampler](docs-cn/ports-09.md#node-81) · `sampler_mode`  
  `standard` · `unsample` · `resample`
- [Legacy2\_ClownsharKSampler](docs-cn/ports-09.md#node-81) · `scheduler`  
  `simple` · `sgm_uniform` · `karras` · `exponential` · `ddim_uniform` · `beta` · `normal` · `linear_quadratic` · `kl_optimal` · `bong_tangent` · `beta57`

</details>

<a name="catalog"></a>

[查看全部 300 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>对比采样算法对纹理的影响</summary>

固定模型、提示词和种子，先选定噪声类型，再逐一替换采样算法。对照观察物体轮廓与细部纹理，按需要加入风格或参考图引导。

相关节点　[Legacy2\_ClownsharKSampler](docs-cn/ports-09.md#node-81)

![对比采样算法对纹理的影响](docs-cn/art/workflow.svg)

![Legacy2_ClownsharKSampler 接线图](docs-cn/art/node-081.svg)

</details>

<details>
<summary>裁剪超出画布的区域</summary>

在 `96 × 64` 图像上从 `(72, 32)` 开始裁剪 `32 × 48` 的区域，超出右下边界的部分舍去。

示例节点　[Image Crop Location Exact](docs-cn/ports-03.md#node-27)

![裁剪超出画布的区域](docs-cn/art/node-027.svg)

</details>

## ComfyUI 工作流

[裁剪超出画布的区域 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/175-res4lyf-boundary-crop.json)

预览图尺寸应为 `24 × 32` 像素。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install res4lyf-offline@1.1.4 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Legacy2_ClownsharKSampler`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# res4lyf-offline

Offline-ready, memory-guarded repackaging of [RES4LYF](https://github.com/ClownsharkBatwing/RES4LYF.git) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`351` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `0` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `1` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
