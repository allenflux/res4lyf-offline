<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="RES4LYF · 组合采样器、噪声与参考图引导"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/175-res4lyf-boundary-crop.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

将采样算法、噪声构造和参考图引导拆成可组合的组件。可以固定种子和模型，逐项更换采样器、频率分离或风格引导设置，观察图像结构与纹理的变化。

## 使用示例

![固定模型和随机种子 → 选择噪声类型 → 更换采样算法 → 对照纹理与轮廓](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.1.4**　·　**300** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install res4lyf-offline@1.1.4 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **CLIPTextEncodeFluxUnguided**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [CLIPTextEncodeFluxUnguided](docs-cn/ports-01.md#node-1) | `CLIPTextEncodeFluxUnguided` | 3 / 0 | `CONDITIONING` · `INT` |
| [ClownRegionalConditioning](docs-cn/ports-01.md#node-2) | `ClownRegionalConditioning` | 2 / 3 | `COND_REGIONS` |
| [ClownRegionalConditioning2](docs-cn/ports-01.md#node-3) | `ClownRegionalConditioning2` | 9 / 5 | `CONDITIONING` |
| [ClownRegionalConditioning3](docs-cn/ports-01.md#node-4) | `ClownRegionalConditioning3` | 9 / 7 | `CONDITIONING` |
| [ClownRegionalConditioning\_AB](docs-cn/ports-01.md#node-5) | `ClownRegionalConditioning_AB` | 9 / 6 | `CONDITIONING` |
| [ClownRegionalConditioning\_ABC](docs-cn/ports-01.md#node-6) | `ClownRegionalConditioning_ABC` | 9 / 8 | `CONDITIONING` |
| [ClownRegionalConditionings](docs-cn/ports-01.md#node-7) | `ClownRegionalConditionings` | 8 / 3 | `CONDITIONING` |
| [Conditioning Multiply (RES4LYF)](docs-cn/ports-01.md#node-8) | `RES4LYFConditioningMultiply` | 2 / 0 | `CONDITIONING` |
| [ConditioningAdd](docs-cn/ports-01.md#node-9) | `ConditioningAdd` | 3 / 0 | `CONDITIONING` |
| [ConditioningAverageScheduler](docs-cn/ports-01.md#node-10) | `ConditioningAverageScheduler` | 3 / 0 | `CONDITIONING` |
| [ConditioningBatch4](docs-cn/ports-02.md#node-11) | `ConditioningBatch4` | 1 / 3 | `CONDITIONING` |
| [ConditioningBatch8](docs-cn/ports-02.md#node-12) | `ConditioningBatch8` | 1 / 7 | `CONDITIONING` |
| [ConditioningDownsample (T5)](docs-cn/ports-02.md#node-13) | `ConditioningDownsample (T5)` | 2 / 0 | `CONDITIONING` |
| [ConditioningOrthoCollin](docs-cn/ports-02.md#node-14) | `ConditioningOrthoCollin` | 4 / 0 | `CONDITIONING` |
| [ConditioningTruncate](docs-cn/ports-02.md#node-15) | `ConditioningTruncate` | 1 / 0 | `CONDITIONING` |
| [ConditioningZeroAndTruncate](docs-cn/ports-02.md#node-16) | `ConditioningZeroAndTruncate` | 1 / 1 | `CONDITIONING` |
| [StableCascade\_StageB\_Conditioning64](docs-cn/ports-02.md#node-17) | `StableCascade_StageB_Conditioning64` | 2 / 0 | `CONDITIONING` |
| [StyleModelApplyStyle](docs-cn/ports-02.md#node-18) | `StyleModelApplyStyle` | 4 / 0 | `CONDITIONING` |
| [Film Grain](docs-cn/ports-02.md#node-19) | `Film Grain` | 6 / 0 | `IMAGE` |
| [Frame Select](docs-cn/ports-02.md#node-20) | `Frame Select` | 2 / 0 | `IMAGE` |
| [Frames Concat](docs-cn/ports-03.md#node-21) | `Frames Concat` | 2 / 0 | `IMAGE` |
| [Frames Slice](docs-cn/ports-03.md#node-22) | `Frames Slice` | 3 / 0 | `IMAGE` |
| [Frequency Separation Hard Light](docs-cn/ports-03.md#node-23) | `Frequency Separation Hard Light` | 0 / 3 | `IMAGE` |
| [Frequency Separation Hard Light LAB](docs-cn/ports-03.md#node-24) | `Frequency Separation Hard Light LAB` | 0 / 3 | `IMAGE` |
| [Frequency Separation Linear Light](docs-cn/ports-03.md#node-25) | `Frequency Separation Linear Light` | 0 / 3 | `IMAGE` |
| [Image Channels LAB](docs-cn/ports-03.md#node-26) | `Image Channels LAB` | 0 / 4 | `IMAGE` |
| [Image Crop Location Exact](docs-cn/ports-03.md#node-27) | `Image Crop Location Exact` | 6 / 0 | `IMAGE` · `CROP_DATA` |
| [Image Gaussian Blur](docs-cn/ports-03.md#node-28) | `Image Gaussian Blur` | 2 / 0 | `IMAGE` |
| [Image Get Color Swatches](docs-cn/ports-03.md#node-29) | `Image Get Color Swatches` | 1 / 0 | `COLOR_SWATCHES` |
| [Image Grain Add](docs-cn/ports-03.md#node-30) | `Image Grain Add` | 2 / 0 | `IMAGE` |
| [Image Median Blur](docs-cn/ports-04.md#node-31) | `Image Median Blur` | 2 / 0 | `IMAGE` |
| [Image Pair Split](docs-cn/ports-04.md#node-32) | `Image Pair Split` | 1 / 0 | `IMAGE` |
| [Image Repeat Tile To Size](docs-cn/ports-04.md#node-33) | `Image Repeat Tile To Size` | 4 / 0 | `IMAGE` |
| [Image Sharpen FS](docs-cn/ports-04.md#node-34) | `Image Sharpen FS` | 4 / 0 | `IMAGE` |
| [Masks From Color Swatches](docs-cn/ports-04.md#node-35) | `Masks From Color Swatches` | 2 / 0 | `MASK` |
| [Masks From Colors](docs-cn/ports-04.md#node-36) | `Masks From Colors` | 2 / 0 | `MASK` |
| [SetImageSize](docs-cn/ports-04.md#node-37) | `SetImageSize` | 2 / 0 | `INT` |
| [SetImageSizeWithScale](docs-cn/ports-04.md#node-38) | `SetImageSizeWithScale` | 3 / 0 | `INT` |
| [EmptyLatentImage64](docs-cn/ports-04.md#node-39) | `EmptyLatentImage64` | 3 / 0 | `LATENT` |
| [EmptyLatentImageCustom](docs-cn/ports-04.md#node-40) | `EmptyLatentImageCustom` | 7 / 0 | `LATENT` |
| [Frame Select Latent](docs-cn/ports-05.md#node-41) | `Frame Select Latent` | 2 / 0 | `LATENT` |
| [Frame Select Latent Raw](docs-cn/ports-05.md#node-42) | `Frame Select Latent Raw` | 2 / 0 | `LATENT` |
| [Frames Concat Latent](docs-cn/ports-05.md#node-43) | `Frames Concat Latent` | 2 / 0 | `LATENT` |
| [Frames Concat Latent Raw](docs-cn/ports-05.md#node-44) | `Frames Concat Latent Raw` | 2 / 0 | `LATENT` |
| [Frames Slice Latent](docs-cn/ports-05.md#node-45) | `Frames Slice Latent` | 3 / 0 | `LATENT` |
| [Frames Slice Latent Raw](docs-cn/ports-05.md#node-46) | `Frames Slice Latent Raw` | 3 / 0 | `LATENT` |
| [Latent Batcher](docs-cn/ports-05.md#node-47) | `Latent Batcher` | 2 / 0 | `LATENT` |
| [Latent Channels From To](docs-cn/ports-05.md#node-48) | `Latent Channels From To` | 2 / 0 | `LATENT` |
| [Latent Clear State Info](docs-cn/ports-05.md#node-49) | `Latent Clear State Info` | 1 / 0 | `LATENT` |
| [Latent CropGuides State Info](docs-cn/ports-05.md#node-50) | `Latent CropGuides State Info` | 1 / 2 | `LATENT` · `CONDITIONING` |
| [Latent Display State Info](docs-cn/ports-06.md#node-51) | `Latent Display State Info` | 1 / 0 | `STRING` |
| [Latent Extract State Info](docs-cn/ports-06.md#node-52) | `Latent Extract State Info` | 1 / 0 | `SIGMAS` · `INT` · `STRING` … |
| [Latent Get Channel Means](docs-cn/ports-06.md#node-53) | `Latent Get Channel Means` | 1 / 0 | `SIGMAS` |
| [Latent Match Channelwise](docs-cn/ports-06.md#node-54) | `Latent Match Channelwise` | 3 / 3 | `LATENT` |
| [Latent Normalize Channels](docs-cn/ports-06.md#node-55) | `Latent Normalize Channels` | 3 / 0 | `LATENT` |
| [Latent Replace State Info](docs-cn/ports-06.md#node-56) | `Latent Replace State Info` | 5 / 4 | `LATENT` |
| [Latent to Cuda](docs-cn/ports-06.md#node-57) | `Latent to Cuda` | 2 / 1 | `LATENT` |
| [Latent to RawX](docs-cn/ports-06.md#node-58) | `Latent to RawX` | 1 / 0 | `LATENT` |
| [Latent Transfer State Info](docs-cn/ports-06.md#node-59) | `Latent Transfer State Info` | 2 / 0 | `LATENT` |
| [Latent TrimVideo State Info](docs-cn/ports-06.md#node-60) | `Latent TrimVideo State Info` | 2 / 0 | `LATENT` |
| [LatentBatch\_channels](docs-cn/ports-07.md#node-61) | `LatentBatch_channels` | 6 / 4 | `LATENT` |
| [LatentBatch\_channels\_16](docs-cn/ports-07.md#node-62) | `LatentBatch_channels_16` | 18 / 16 | `LATENT` |
| [LatentPhaseMagnitude](docs-cn/ports-07.md#node-63) | `LatentPhaseMagnitude` | 21 / 10 | `LATENT` |
| [LatentPhaseMagnitudeMultiply](docs-cn/ports-07.md#node-64) | `LatentPhaseMagnitudeMultiply` | 11 / 8 | `LATENT` |
| [LatentPhaseMagnitudeOffset](docs-cn/ports-07.md#node-65) | `LatentPhaseMagnitudeOffset` | 11 / 8 | `LATENT` |
| [LatentPhaseMagnitudePower](docs-cn/ports-07.md#node-66) | `LatentPhaseMagnitudePower` | 11 / 8 | `LATENT` |
| [LatentUpscaleWithVAE](docs-cn/ports-07.md#node-67) | `LatentUpscaleWithVAE` | 4 / 0 | `LATENT` |
| [Legacy2\_ClownInpaint](docs-cn/ports-07.md#node-68) | `ClownInpaint` | 6 / 8 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [Legacy2\_ClownInpaintSimple](docs-cn/ports-07.md#node-69) | `ClownInpaintSimple` | 3 / 5 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [Legacy2\_ClownsharKSamplerAutomation](docs-cn/ports-07.md#node-70) | `ClownsharKSamplerAutomation` | 0 / 3 | `AUTOMATION` |
| [Legacy2\_ClownsharKSamplerAutomation\_Advanced](docs-cn/ports-08.md#node-71) | `ClownsharKSamplerAutomation_Advanced` | 0 / 7 | `AUTOMATION` |
| [Legacy2\_ClownsharKSamplerGuide](docs-cn/ports-08.md#node-72) | `ClownsharKSamplerGuide` | 5 / 3 | `GUIDES` |
| [Legacy2\_ClownsharKSamplerGuides](docs-cn/ports-08.md#node-73) | `ClownsharKSamplerGuides` | 9 / 6 | `GUIDES` |
| [Legacy2\_ClownsharKSamplerOptions](docs-cn/ports-08.md#node-74) | `ClownsharKSamplerOptions` | 18 / 1 | `OPTIONS` |
| [Legacy2\_SamplerOptions\_GarbageCollection](docs-cn/ports-08.md#node-75) | `SamplerOptions_GarbageCollection` | 2 / 0 | `SAMPLER` |
| [Legacy2\_SamplerOptions\_TimestepScaling](docs-cn/ports-08.md#node-76) | `SamplerOptions_TimestepScaling` | 3 / 0 | `SAMPLER` |
| [Legacy2\_ClownOptions\_FrameWeights](docs-cn/ports-08.md#node-77) | `ClownOptions_FrameWeights` | 1 / 1 | `OPTIONS` |
| [Legacy2\_ClownOptions\_SDE\_Noise](docs-cn/ports-08.md#node-78) | `ClownOptions_SDE_Noise` | 1 / 2 | `OPTIONS` |
| [Legacy2\_ClownSampler](docs-cn/ports-08.md#node-79) | `ClownSampler` | 9 / 4 | `SAMPLER` |
| [Legacy2\_ClownSamplerAdvanced](docs-cn/ports-08.md#node-80) | `ClownSamplerAdvanced` | 12 / 4 | `SAMPLER` |
| [Legacy2\_ClownsharKSampler](docs-cn/ports-09.md#node-81) | `ClownsharKSampler` | 16 / 7 | `LATENT` |
| [Legacy\_ClownSampler](docs-cn/ports-09.md#node-82) | `Legacy_ClownSampler` | 17 / 5 | `SAMPLER` |
| [Legacy\_ClownsharKSampler](docs-cn/ports-09.md#node-83) | `Legacy_ClownsharKSampler` | 18 / 6 | `LATENT` |
| [Legacy\_ClownsharKSamplerGuides](docs-cn/ports-09.md#node-84) | `Legacy_ClownsharKSamplerGuides` | 6 / 4 | `GUIDES` |
| [Legacy\_SharkSampler](docs-cn/ports-09.md#node-85) | `Legacy_SharkSampler` | 20 / 3 | `LATENT` |
| [Legacy2\_UltraSharkSampler](docs-cn/ports-09.md#node-86) | `UltraSharkSampler` | 15 / 2 | `LATENT` |
| [UltraSharkSampler Tiled](docs-cn/ports-09.md#node-87) | `UltraSharkSampler Tiled` | 22 / 4 | `LATENT` |
| [ClownModelLoader](docs-cn/ports-09.md#node-88) | `ClownModelLoader` | 8 / 0 | `MODEL` · `CLIP` · `VAE` |
| [FluxLoader](docs-cn/ports-09.md#node-89) | `FluxLoader` | 7 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [SD35Loader](docs-cn/ports-09.md#node-90) | `SD35Loader` | 6 / 0 | `MODEL` · `CLIP` · `VAE` |
| [Frames Concat Masks](docs-cn/ports-10.md#node-91) | `Frames Concat Masks` | 2 / 8 | `MASK` |
| [Frames Latent ReverseOrder](docs-cn/ports-10.md#node-92) | `Frames Latent ReverseOrder` | 1 / 0 | `LATENT` |
| [Frames Masks Uninterpolate](docs-cn/ports-10.md#node-93) | `Frames Masks Uninterpolate` | 2 / 0 | `MASK` |
| [Frames Masks ZeroOut](docs-cn/ports-10.md#node-94) | `Frames Masks ZeroOut` | 2 / 0 | `MASK` |
| [MaskEdge](docs-cn/ports-10.md#node-95) | `MaskEdge` | 5 / 0 | `MASK` |
| [MaskFloatToBoolean](docs-cn/ports-10.md#node-96) | `MaskFloatToBoolean` | 1 / 0 | `MASK` |
| [Masks Unpack 16](docs-cn/ports-10.md#node-97) | `Masks Unpack 16` | 1 / 0 | `MASK` |
| [Masks Unpack 4](docs-cn/ports-10.md#node-98) | `Masks Unpack 4` | 1 / 0 | `MASK` |
| [Masks Unpack 8](docs-cn/ports-10.md#node-99) | `Masks Unpack 8` | 1 / 0 | `MASK` |
| [MaskToggle](docs-cn/ports-10.md#node-100) | `MaskToggle` | 2 / 0 | `MASK` |
| [TemporalCrossAttnMask](docs-cn/ports-11.md#node-101) | `TemporalCrossAttnMask` | 2 / 0 | `MASK` |
| [TemporalMaskGenerator](docs-cn/ports-11.md#node-102) | `TemporalMaskGenerator` | 3 / 0 | `MASK` |
| [TemporalSplitAttnMask](docs-cn/ports-11.md#node-103) | `TemporalSplitAttnMask` | 4 / 0 | `MASK` |
| [TemporalSplitAttnMask (Midframe)](docs-cn/ports-11.md#node-104) | `TemporalSplitAttnMask (Midframe)` | 5 / 0 | `MASK` |
| [ClownpileModelWanVideo](docs-cn/ports-11.md#node-105) | `ClownpileModelWanVideo` | 9 / 0 | `MODEL` |
| [UNetSave](docs-cn/ports-11.md#node-106) | `UNetSave` | 2 / 0 | 执行终点 |
| [FluxGuidanceDisable](docs-cn/ports-11.md#node-107) | `FluxGuidanceDisable` | 3 / 0 | `MODEL` |
| [FluxOrthoCFGPatcher](docs-cn/ports-11.md#node-108) | `FluxOrthoCFGPatcher` | 5 / 0 | `MODEL` |
| [ReAuraPatcher](docs-cn/ports-11.md#node-109) | `ReAuraPatcher` | 3 / 0 | `MODEL` |
| [ReAuraPatcherAdvanced](docs-cn/ports-11.md#node-110) | `ReAuraPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReChromaPatcher](docs-cn/ports-12.md#node-111) | `ReChromaPatcher` | 3 / 0 | `MODEL` |
| [ReChromaPatcherAdvanced](docs-cn/ports-12.md#node-112) | `ReChromaPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReFluxPatcher](docs-cn/ports-12.md#node-113) | `ReFluxPatcher` | 3 / 0 | `MODEL` |
| [ReFluxPatcherAdvanced](docs-cn/ports-12.md#node-114) | `ReFluxPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReHiDreamPatcher](docs-cn/ports-12.md#node-115) | `ReHiDreamPatcher` | 3 / 0 | `MODEL` |
| [ReHiDreamPatcherAdvanced](docs-cn/ports-12.md#node-116) | `ReHiDreamPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReLTXVPatcher](docs-cn/ports-12.md#node-117) | `ReLTXVPatcher` | 3 / 0 | `MODEL` |
| [ReLTXVPatcherAdvanced](docs-cn/ports-12.md#node-118) | `ReLTXVPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReReduxPatcher](docs-cn/ports-12.md#node-119) | `ReReduxPatcher` | 3 / 0 | `STYLE_MODEL` |
| [ReSD35Patcher](docs-cn/ports-12.md#node-120) | `ReSD35Patcher` | 3 / 0 | `MODEL` |
| [ReSD35PatcherAdvanced](docs-cn/ports-13.md#node-121) | `ReSD35PatcherAdvanced` | 4 / 0 | `MODEL` |
| [ReSDPatcher](docs-cn/ports-13.md#node-122) | `ReSDPatcher` | 3 / 0 | `MODEL` |
| [ReWanPatcher](docs-cn/ports-13.md#node-123) | `ReWanPatcher` | 2 / 0 | `MODEL` |
| [ReWanPatcherAdvanced](docs-cn/ports-13.md#node-124) | `ReWanPatcherAdvanced` | 6 / 0 | `MODEL` |
| [TorchCompileModelAura](docs-cn/ports-13.md#node-125) | `TorchCompileModelAura` | 6 / 0 | `MODEL` |
| [TorchCompileModelFluxAdv](docs-cn/ports-13.md#node-126) | `TorchCompileModelFluxAdv` | 7 / 0 | `MODEL` |
| [TorchCompileModels](docs-cn/ports-13.md#node-127) | `TorchCompileModels` | 7 / 0 | `MODEL` |
| [TorchCompileModelSD35](docs-cn/ports-13.md#node-128) | `TorchCompileModelSD35` | 6 / 0 | `MODEL` |
| [ModelSamplingAdvanced](docs-cn/ports-13.md#node-129) | `ModelSamplingAdvanced` | 3 / 0 | `MODEL` |
| [ModelSamplingAdvancedResolution](docs-cn/ports-13.md#node-130) | `ModelSamplingAdvancedResolution` | 5 / 0 | `MODEL` |
| [ModelTimestepPatcher](docs-cn/ports-14.md#node-131) | `ModelTimestepPatcher` | 3 / 0 | `MODEL` |
| [AdvancedNoise](docs-cn/ports-14.md#node-132) | `AdvancedNoise` | 4 / 0 | `NOISE` |
| [LatentNoiseBatch\_fractal](docs-cn/ports-14.md#node-133) | `LatentNoiseBatch_fractal` | 5 / 3 | `LATENT` |
| [LatentNoiseBatch\_gaussian](docs-cn/ports-14.md#node-134) | `LatentNoiseBatch_gaussian` | 5 / 3 | `LATENT` |
| [LatentNoiseBatch\_gaussian\_channels](docs-cn/ports-14.md#node-135) | `LatentNoiseBatch_gaussian_channels` | 9 / 6 | `LATENT` |
| [LatentNoiseBatch\_perlin](docs-cn/ports-14.md#node-136) | `LatentNoiseBatch_perlin` | 5 / 1 | `LATENT` |
| [LatentNoised](docs-cn/ports-14.md#node-137) | `LatentNoised` | 9 / 2 | `LATENT` |
| [LatentNoiseList](docs-cn/ports-14.md#node-138) | `LatentNoiseList` | 5 / 2 | `LATENT` |
| [LayerPatcher](docs-cn/ports-14.md#node-139) | `LayerPatcher` | 5 / 0 | `MODEL` |
| [Conditioning Recast FP64](docs-cn/ports-14.md#node-140) | `Conditioning Recast FP64` | 1 / 1 | `CONDITIONING` |
| [Set Precision](docs-cn/ports-15.md#node-141) | `Set Precision` | 3 / 0 | `LATENT` |
| [Set Precision Advanced](docs-cn/ports-15.md#node-142) | `Set Precision Advanced` | 3 / 0 | `LATENT` |
| [Set Precision Universal](docs-cn/ports-15.md#node-143) | `Set Precision Universal` | 2 / 4 | `CONDITIONING` · `SIGMAS` · `LATENT` |
| [Sigmas Recast](docs-cn/ports-15.md#node-144) | `Sigmas Recast` | 3 / 0 | `SIGMAS` |
| [ClownGuide](docs-cn/ports-15.md#node-145) | `ClownGuide_Beta` | 9 / 3 | `GUIDES` |
| [ClownGuide AdaIN (HiDream)](docs-cn/ports-15.md#node-146) | `ClownGuide_AdaIN_MMDiT_Beta` | 9 / 4 | `GUIDES` |
| [ClownGuide AttnInj (HiDream)](docs-cn/ports-15.md#node-147) | `ClownGuide_AttnInj_MMDiT_Beta` | 21 / 4 | `GUIDES` |
| [ClownGuide Mean](docs-cn/ports-15.md#node-148) | `ClownGuide_Mean_Beta` | 6 / 4 | `GUIDES` |
| [ClownGuide SelfRefine](docs-cn/ports-15.md#node-149) | `ClownGuide_SelfRefine` | 11 / 2 | `GUIDES` |
| [ClownGuide Style](docs-cn/ports-15.md#node-150) | `ClownGuide_Style_Beta` | 8 / 4 | `GUIDES` |
| [ClownGuide\_FrequencySeparation](docs-cn/ports-16.md#node-151) | `ClownGuide_FrequencySeparation` | 9 / 1 | `GUIDES` |
| [ClownGuide\_Style\_EdgeWidth](docs-cn/ports-16.md#node-152) | `ClownGuide_Style_EdgeWidth` | 1 / 1 | `GUIDES` |
| [ClownGuide\_Style\_TileSize](docs-cn/ports-16.md#node-153) | `ClownGuide_Style_TileSize` | 3 / 1 | `GUIDES` |
| [ClownGuide\_StyleNorm\_Advanced\_HiDream](docs-cn/ports-16.md#node-154) | `ClownGuide_StyleNorm_Advanced_HiDream` | 56 / 4 | `GUIDES` |
| [ClownGuides](docs-cn/ports-16.md#node-155) | `ClownGuides_Beta` | 14 / 5 | `GUIDES` |
| [ClownGuides Sync](docs-cn/ports-16.md#node-156) | `ClownGuides_Sync` | 17 / 7 | `GUIDES` |
| [ClownGuides Sync\_Advanced](docs-cn/ports-16.md#node-157) | `ClownGuides_Sync_Advanced` | 61 / 20 | `GUIDES` |
| [ClownGuides VideoAudio Mask](docs-cn/ports-16.md#node-158) | `ClownGuides_VideoAudioMask` | 9 / 1 | `MASK` |
| [ClownGuidesAB](docs-cn/ports-16.md#node-159) | `ClownGuidesAB_Beta` | 14 / 6 | `GUIDES` |
| [ClownStyle\_Attn\_MMDiT](docs-cn/ports-16.md#node-160) | `ClownStyle_Attn_MMDiT` | 14 / 2 | `BLOCKS` |
| [ClownStyle\_Attn\_UNet](docs-cn/ports-17.md#node-161) | `ClownStyle_Attn_UNet` | 12 / 2 | `BLOCKS` |
| [ClownStyle\_Block\_MMDiT](docs-cn/ports-17.md#node-162) | `ClownStyle_Block_MMDiT` | 18 / 2 | `BLOCKS` |
| [ClownStyle\_Block\_UNet](docs-cn/ports-17.md#node-163) | `ClownStyle_Block_UNet` | 10 / 2 | `BLOCKS` |
| [ClownStyle\_Boost](docs-cn/ports-17.md#node-164) | `ClownStyle_Boost` | 8 / 1 | `GUIDES` |
| [ClownStyle\_MMDiT](docs-cn/ports-17.md#node-165) | `ClownStyle_MMDiT` | 6 / 6 | `GUIDES` |
| [ClownStyle\_ResBlock\_UNet](docs-cn/ports-17.md#node-166) | `ClownStyle_ResBlock_UNet` | 17 / 2 | `BLOCKS` |
| [ClownStyle\_SpatialBlock\_UNet](docs-cn/ports-17.md#node-167) | `ClownStyle_SpatialBlock_UNet` | 13 / 2 | `BLOCKS` |
| [ClownStyle\_TransformerBlock\_UNet](docs-cn/ports-17.md#node-168) | `ClownStyle_TransformerBlock_UNet` | 16 / 2 | `BLOCKS` |
| [ClownStyle\_UNet](docs-cn/ports-17.md#node-169) | `ClownStyle_UNet` | 6 / 6 | `GUIDES` |
| [ClownOptions Automation](docs-cn/ports-17.md#node-170) | `ClownOptions_Automation_Beta` | 0 / 7 | `OPTIONS` |
| [ClownOptions Combine](docs-cn/ports-18.md#node-171) | `ClownOptions_Combine` | 1 / 0 | `OPTIONS` |
| [ClownOptions Cycles](docs-cn/ports-18.md#node-172) | `ClownOptions_Cycles_Beta` | 7 / 1 | `OPTIONS` |
| [ClownOptions Detail Boost](docs-cn/ports-18.md#node-173) | `ClownOptions_DetailBoost_Beta` | 6 / 3 | `OPTIONS` |
| [ClownOptions Extra Options](docs-cn/ports-18.md#node-174) | `ClownOptions_ExtraOptions_Beta` | 1 / 1 | `OPTIONS` |
| [ClownOptions Frameweights](docs-cn/ports-18.md#node-175) | `ClownOptions_Frameweights` | 5 / 3 | `OPTIONS` |
| [ClownOptions Implicit Steps](docs-cn/ports-18.md#node-176) | `ClownOptions_ImplicitSteps_Beta` | 4 / 1 | `OPTIONS` |
| [ClownOptions Latent Normalize](docs-cn/ports-18.md#node-177) | `ClownOptions_LatentNormalize` | 2 / 1 | `OPTIONS` |
| [ClownOptions Momentum](docs-cn/ports-18.md#node-178) | `ClownOptions_Momentum_Beta` | 1 / 1 | `OPTIONS` |
| [ClownOptions SDE](docs-cn/ports-18.md#node-179) | `ClownOptions_SDE_Beta` | 7 / 3 | `OPTIONS` |
| [ClownOptions SDE Mask](docs-cn/ports-18.md#node-180) | `ClownOptions_SDE_Mask_Beta` | 3 / 2 | `OPTIONS` |
| [ClownOptions Sigma Scaling](docs-cn/ports-19.md#node-181) | `ClownOptions_SigmaScaling_Beta` | 7 / 3 | `OPTIONS` |
| [ClownOptions Step Size](docs-cn/ports-19.md#node-182) | `ClownOptions_StepSize_Beta` | 4 / 1 | `OPTIONS` |
| [ClownOptions Swap Sampler](docs-cn/ports-19.md#node-183) | `ClownOptions_SwapSampler_Beta` | 4 / 1 | `OPTIONS` |
| [ClownOptions Tile](docs-cn/ports-19.md#node-184) | `ClownOptions_Tile_Beta` | 2 / 1 | `OPTIONS` |
| [ClownOptions Tile Advanced](docs-cn/ports-19.md#node-185) | `ClownOptions_Tile_Advanced_Beta` | 1 / 1 | `OPTIONS` |
| [ClownOptions\_FlowGuide](docs-cn/ports-19.md#node-186) | `ClownOptions_FlowGuide` | 1 / 1 | `OPTIONS` |
| [ClownSamplerSelector](docs-cn/ports-19.md#node-187) | `ClownSamplerSelector_Beta` | 1 / 0 | `COMBO` |
| [SharkOptions](docs-cn/ports-19.md#node-188) | `SharkOptions_Beta` | 4 / 1 | `OPTIONS` |
| [SharkOptions Guide Cond](docs-cn/ports-19.md#node-189) | `SharkOptions_GuideCond_Beta` | 0 / 4 | `OPTIONS` |
| [SharkOptions Guide Conds](docs-cn/ports-19.md#node-190) | `SharkOptions_GuideConds_Beta` | 0 / 7 | `OPTIONS` |
| [SharkOptions Guider Input](docs-cn/ports-20.md#node-191) | `SharkOptions_GuiderInput` | 1 / 1 | `OPTIONS` |
| [SharkOptions Start Step](docs-cn/ports-20.md#node-192) | `SharkOptions_StartStep_Beta` | 1 / 1 | `OPTIONS` |
| [SharkOptions UltraCascade Latent](docs-cn/ports-20.md#node-193) | `SharkOptions_UltraCascade_Latent_Beta` | 2 / 1 | `OPTIONS` |
| [BongSampler](docs-cn/ports-20.md#node-194) | `BongSampler` | 7 / 3 | `LATENT` |
| [ClownSampler](docs-cn/ports-20.md#node-195) | `ClownSampler_Beta` | 4 / 2 | `SAMPLER` |
| [ClownSamplerAdvanced](docs-cn/ports-20.md#node-196) | `ClownSamplerAdvanced_Beta` | 25 / 4 | `SAMPLER` |
| [ClownsharkChainsampler](docs-cn/ports-20.md#node-197) | `ClownsharkChainsampler_Beta` | 6 / 7 | `LATENT` · `OPTIONS` |
| [ClownsharKSampler](docs-cn/ports-20.md#node-198) | `ClownsharKSampler_Beta` | 10 / 7 | `LATENT` · `OPTIONS` |
| [SharkChainsampler](docs-cn/ports-20.md#node-199) | `SharkChainsampler_Beta` | 3 / 7 | `LATENT` · `OPTIONS` |
| [SharkSampler](docs-cn/ports-20.md#node-200) | `SharkSampler_Beta` | 7 / 7 | `LATENT` · `OPTIONS` |
| [ClownScheduler](docs-cn/ports-21.md#node-201) | `ClownScheduler` | 9 / 1 | `SIGMAS` |
| [Constant Scheduler](docs-cn/ports-21.md#node-202) | `Constant Scheduler` | 4 / 0 | `SIGMAS` |
| [Linear Quadratic Advanced](docs-cn/ports-21.md#node-203) | `Linear Quadratic Advanced` | 5 / 0 | `SIGMAS` |
| [Sigmas Iteration Karras](docs-cn/ports-21.md#node-204) | `Sigmas Iteration Karras` | 7 / 2 | `SIGMAS` |
| [Sigmas Iteration Polyexp](docs-cn/ports-21.md#node-205) | `Sigmas Iteration Polyexp` | 7 / 2 | `SIGMAS` |
| [Tan Scheduler](docs-cn/ports-21.md#node-206) | `Tan Scheduler` | 7 / 0 | `SIGMAS` |
| [Tan Scheduler 2](docs-cn/ports-21.md#node-207) | `Tan Scheduler 2` | 10 / 0 | `SIGMAS` |
| [Tan Scheduler 2 Simple](docs-cn/ports-21.md#node-208) | `Tan Scheduler 2 Simple` | 9 / 0 | `SIGMAS` |
| [Sigmas Abs](docs-cn/ports-21.md#node-209) | `Sigmas Abs` | 1 / 0 | `SIGMAS` |
| [Sigmas AdaptiveNoiseFloor](docs-cn/ports-21.md#node-210) | `Sigmas AdaptiveNoiseFloor` | 4 / 0 | `SIGMAS` |
| [Sigmas AdaptiveStep](docs-cn/ports-22.md#node-211) | `Sigmas AdaptiveStep` | 6 / 0 | `SIGMAS` |
| [Sigmas Add](docs-cn/ports-22.md#node-212) | `Sigmas Add` | 2 / 0 | `SIGMAS` |
| [Sigmas Append](docs-cn/ports-22.md#node-213) | `Sigmas Append` | 3 / 1 | `SIGMAS` |
| [Sigmas ArcCosine](docs-cn/ports-22.md#node-214) | `Sigmas ArcCosine` | 5 / 0 | `SIGMAS` |
| [Sigmas ArcSine](docs-cn/ports-22.md#node-215) | `Sigmas ArcSine` | 5 / 0 | `SIGMAS` |
| [Sigmas ArcTangent](docs-cn/ports-22.md#node-216) | `Sigmas ArcTangent` | 4 / 0 | `SIGMAS` |
| [Sigmas Attractor](docs-cn/ports-22.md#node-217) | `Sigmas Attractor` | 6 / 0 | `SIGMAS` |
| [Sigmas CatmullRom](docs-cn/ports-22.md#node-218) | `Sigmas CatmullRom` | 4 / 0 | `SIGMAS` |
| [Sigmas Chaos](docs-cn/ports-22.md#node-219) | `Sigmas Chaos` | 6 / 0 | `SIGMAS` |
| [Sigmas Cleanup](docs-cn/ports-22.md#node-220) | `Sigmas Cleanup` | 2 / 0 | `SIGMAS` |
| [Sigmas CNFInverse](docs-cn/ports-23.md#node-221) | `Sigmas CNFInverse` | 4 / 0 | `SIGMAS` |
| [Sigmas CollatzIteration](docs-cn/ports-23.md#node-222) | `Sigmas CollatzIteration` | 4 / 0 | `SIGMAS` |
| [Sigmas Concat](docs-cn/ports-23.md#node-223) | `Sigmas Concat` | 2 / 0 | `SIGMAS` |
| [Sigmas ConwaySequence](docs-cn/ports-23.md#node-224) | `Sigmas ConwaySequence` | 5 / 0 | `SIGMAS` |
| [Sigmas Count](docs-cn/ports-23.md#node-225) | `Sigmas Count` | 1 / 0 | `INT` |
| [Sigmas CrossProduct](docs-cn/ports-23.md#node-226) | `Sigmas CrossProduct` | 2 / 0 | `SIGMAS` |
| [Sigmas DeleteBelowFloor](docs-cn/ports-23.md#node-227) | `Sigmas DeleteBelowFloor` | 2 / 0 | `SIGMAS` |
| [Sigmas DeleteDuplicates](docs-cn/ports-23.md#node-228) | `Sigmas DeleteDuplicates` | 1 / 0 | `SIGMAS` |
| [Sigmas DotProduct](docs-cn/ports-23.md#node-229) | `Sigmas DotProduct` | 3 / 0 | `SIGMAS` |
| [Sigmas Easing](docs-cn/ports-23.md#node-230) | `Sigmas Easing` | 6 / 0 | `SIGMAS` |
| [Sigmas Fmod](docs-cn/ports-24.md#node-231) | `Sigmas Fmod` | 2 / 0 | `SIGMAS` |
| [Sigmas Frac](docs-cn/ports-24.md#node-232) | `Sigmas Frac` | 1 / 0 | `SIGMAS` |
| [Sigmas From Text](docs-cn/ports-24.md#node-233) | `Sigmas From Text` | 1 / 0 | `SIGMAS` |
| [Sigmas GammaBeta](docs-cn/ports-24.md#node-234) | `Sigmas GammaBeta` | 7 / 0 | `SIGMAS` |
| [Sigmas Gaussian](docs-cn/ports-24.md#node-235) | `Sigmas Gaussian` | 5 / 0 | `SIGMAS` |
| [Sigmas GaussianCDF](docs-cn/ports-24.md#node-236) | `Sigmas GaussianCDF` | 4 / 0 | `SIGMAS` |
| [Sigmas GilbreathSequence](docs-cn/ports-24.md#node-237) | `Sigmas GilbreathSequence` | 5 / 0 | `SIGMAS` |
| [Sigmas HarmonicDecay](docs-cn/ports-24.md#node-238) | `Sigmas HarmonicDecay` | 6 / 0 | `SIGMAS` |
| [Sigmas Hyperbolic](docs-cn/ports-24.md#node-239) | `Sigmas Hyperbolic` | 4 / 0 | `SIGMAS` |
| [Sigmas If](docs-cn/ports-24.md#node-240) | `Sigmas If` | 5 / 0 | `SIGMAS` |
| [Sigmas InvLerp](docs-cn/ports-25.md#node-241) | `Sigmas InvLerp` | 3 / 0 | `SIGMAS` |
| [Sigmas KernelSmooth](docs-cn/ports-25.md#node-242) | `Sigmas KernelSmooth` | 4 / 0 | `SIGMAS` |
| [Sigmas LambertW](docs-cn/ports-25.md#node-243) | `Sigmas LambertW` | 5 / 0 | `SIGMAS` |
| [Sigmas LangevinDynamics](docs-cn/ports-25.md#node-244) | `Sigmas LangevinDynamics` | 6 / 0 | `SIGMAS` |
| [Sigmas Lerp](docs-cn/ports-25.md#node-245) | `Sigmas Lerp` | 4 / 0 | `SIGMAS` |
| [Sigmas LinearSine](docs-cn/ports-25.md#node-246) | `Sigmas LinearSine` | 5 / 0 | `SIGMAS` |
| [Sigmas Logarithm2](docs-cn/ports-25.md#node-247) | `Sigmas Logarithm2` | 3 / 0 | `SIGMAS` |
| [Sigmas Math1](docs-cn/ports-25.md#node-248) | `Sigmas Math1` | 10 / 3 | `SIGMAS` |
| [Sigmas Math3](docs-cn/ports-25.md#node-249) | `Sigmas Math3` | 3 / 18 | `SIGMAS` |
| [Sigmas Modulus](docs-cn/ports-25.md#node-250) | `Sigmas Modulus` | 2 / 0 | `SIGMAS` |
| [Sigmas Mult](docs-cn/ports-26.md#node-251) | `Sigmas Mult` | 2 / 1 | `SIGMAS` |
| [Sigmas Noise Inversion](docs-cn/ports-26.md#node-252) | `Sigmas Noise Inversion` | 1 / 0 | `SIGMAS` |
| [Sigmas NormalizingFlows](docs-cn/ports-26.md#node-253) | `Sigmas NormalizingFlows` | 6 / 0 | `SIGMAS` |
| [Sigmas Pad](docs-cn/ports-26.md#node-254) | `Sigmas Pad` | 2 / 0 | `SIGMAS` |
| [Sigmas Percentile](docs-cn/ports-26.md#node-255) | `Sigmas Percentile` | 6 / 0 | `SIGMAS` |
| [Sigmas PersistentHomology](docs-cn/ports-26.md#node-256) | `Sigmas PersistentHomology` | 6 / 0 | `SIGMAS` |
| [Sigmas Power](docs-cn/ports-26.md#node-257) | `Sigmas Power` | 2 / 0 | `SIGMAS` |
| [Sigmas QuantileNorm](docs-cn/ports-26.md#node-258) | `Sigmas QuantileNorm` | 3 / 1 | `SIGMAS` |
| [Sigmas Quotient](docs-cn/ports-26.md#node-259) | `Sigmas Quotient` | 2 / 0 | `SIGMAS` |
| [Sigmas ReactionDiffusion](docs-cn/ports-26.md#node-260) | `Sigmas ReactionDiffusion` | 9 / 0 | `SIGMAS` |
| [Sigmas Resample](docs-cn/ports-27.md#node-261) | `Sigmas Resample` | 5 / 0 | `SIGMAS` |
| [Sigmas Rescale](docs-cn/ports-27.md#node-262) | `Sigmas Rescale` | 3 / 0 | `SIGMAS` |
| [Sigmas RiemannianFlow](docs-cn/ports-27.md#node-263) | `Sigmas RiemannianFlow` | 5 / 0 | `SIGMAS` |
| [Sigmas SetFloor](docs-cn/ports-27.md#node-264) | `Sigmas SetFloor` | 3 / 0 | `SIGMAS` |
| [Sigmas Sigmoid](docs-cn/ports-27.md#node-265) | `Sigmas Sigmoid` | 5 / 0 | `SIGMAS` |
| [Sigmas SmoothStep](docs-cn/ports-27.md#node-266) | `Sigmas SmoothStep` | 4 / 0 | `SIGMAS` |
| [Sigmas Split](docs-cn/ports-27.md#node-267) | `Sigmas Split` | 3 / 0 | `SIGMAS` |
| [Sigmas Split Value](docs-cn/ports-27.md#node-268) | `Sigmas Split Value` | 3 / 0 | `SIGMAS` |
| [Sigmas SquareRoot](docs-cn/ports-27.md#node-269) | `Sigmas SquareRoot` | 2 / 0 | `SIGMAS` |
| [Sigmas Start](docs-cn/ports-27.md#node-270) | `Sigmas Start` | 2 / 0 | `SIGMAS` |
| [Sigmas StepwiseMultirate](docs-cn/ports-28.md#node-271) | `Sigmas StepwiseMultirate` | 6 / 0 | `SIGMAS` |
| [Sigmas TimeStep](docs-cn/ports-28.md#node-272) | `Sigmas TimeStep` | 4 / 0 | `SIGMAS` |
| [Sigmas Truncate](docs-cn/ports-28.md#node-273) | `Sigmas Truncate` | 2 / 0 | `SIGMAS` |
| [Sigmas Unpad](docs-cn/ports-28.md#node-274) | `Sigmas Unpad` | 1 / 0 | `SIGMAS` |
| [Sigmas Variance Floor](docs-cn/ports-28.md#node-275) | `Sigmas Variance Floor` | 1 / 0 | `SIGMAS` |
| [Sigmas ZetaEta](docs-cn/ports-28.md#node-276) | `Sigmas ZetaEta` | 6 / 0 | `SIGMAS` |
| [Sigmas2 Add](docs-cn/ports-28.md#node-277) | `Sigmas2 Add` | 2 / 0 | `SIGMAS` |
| [Sigmas2 Mult](docs-cn/ports-28.md#node-278) | `Sigmas2 Mult` | 2 / 0 | `SIGMAS` |
| [SigmasPreview](docs-cn/ports-28.md#node-279) | `SigmasPreview` | 3 / 0 | `IMAGE` |
| [SigmasSchedulePreview](docs-cn/ports-28.md#node-280) | `SigmasSchedulePreview` | 10 / 1 | 执行终点 |
| [TextBox1](docs-cn/ports-29.md#node-281) | `TextBox1` | 1 / 0 | `STRING` |
| [TextBox2](docs-cn/ports-29.md#node-282) | `TextBox2` | 2 / 0 | `STRING` |
| [TextBox3](docs-cn/ports-29.md#node-283) | `TextBox3` | 3 / 0 | `STRING` |
| [TextBoxConcatenate](docs-cn/ports-29.md#node-284) | `TextBoxConcatenate` | 1 / 3 | `STRING` |
| [TextConcatenate](docs-cn/ports-29.md#node-285) | `TextConcatenate` | 0 / 3 | `STRING` |
| [TextLoadFile](docs-cn/ports-29.md#node-286) | `TextLoadFile` | 1 / 0 | `STRING` |
| [TextShuffle](docs-cn/ports-29.md#node-287) | `TextShuffle` | 3 / 0 | `STRING` |
| [TextShuffleAndTruncate](docs-cn/ports-29.md#node-288) | `TextShuffleAndTruncate` | 5 / 1 | `STRING` |
| [TextTruncateTokens](docs-cn/ports-29.md#node-289) | `TextTruncateTokens` | 5 / 1 | `STRING` |
| [Base64ToConditioning](docs-cn/ports-29.md#node-290) | `Base64ToConditioning` | 1 / 0 | `CONDITIONING` |
| [ConditioningToBase64](docs-cn/ports-30.md#node-291) | `ConditioningToBase64` | 1 / 0 | `STRING` |
| [SeedGenerator](docs-cn/ports-30.md#node-292) | `SeedGenerator` | 1 / 0 | `INT` |
| [PrepForUnsampling](docs-cn/ports-30.md#node-293) | `PrepForUnsampling` | 8 / 5 | `LATENT` · `MASK` · `INT` |
| [StableCascade\_StageC\_VAEEncode\_Exact](docs-cn/ports-30.md#node-294) | `StableCascade_StageC_VAEEncode_Exact` | 4 / 0 | `LATENT` |
| [VAEEncodeAdvanced](docs-cn/ports-30.md#node-295) | `VAEEncodeAdvanced` | 8 / 5 | `LATENT` · `MASK` · `INT` |
| [VAEStyleTransferLatent](docs-cn/ports-30.md#node-296) | `VAEStyleTransferLatent` | 4 / 0 | `LATENT` |
| [CrossAttn\_EraseReplace\_HiDream](docs-cn/ports-30.md#node-297) | `CrossAttn_EraseReplace_HiDream` | 9 / 0 | `CONDITIONING` |
| [Mask Bounding Box Aspect Ratio](docs-cn/ports-30.md#node-298) | `Mask Bounding Box Aspect Ratio` | 4 / 2 | `IMAGE` · `MASK` · `INT` |
| [Mask Sketch](docs-cn/ports-30.md#node-299) | `Mask Sketch` | 1 / 0 | `IMAGE` · `MASK` |
| [Latent Upscale State Info](docs-cn/ports-30.md#node-300) | `Latent Upscale State Info` | 3 / 0 | `LATENT` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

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
