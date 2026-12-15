# RES4LYF · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [RES4LYF/conditioning](#group-1) (18)
- [RES4LYF/images](#group-2) (20)
- [RES4LYF/latents](#group-3) (29)
- [RES4LYF/legacy/sampler_extensions](#group-4) (9)
- [RES4LYF/legacy/sampler_options](#group-5) (2)
- [RES4LYF/legacy/samplers](#group-6) (7)
- [RES4LYF/legacy/samplers/UltraCascade](#group-7) (1)
- [RES4LYF/legacy/samplers/ultracascade](#group-8) (1)
- [RES4LYF/loaders](#group-9) (3)
- [RES4LYF/masks](#group-10) (14)
- [RES4LYF/model](#group-11) (1)
- [RES4LYF/model_merging](#group-12) (1)
- [RES4LYF/model_patches](#group-13) (22)
- [RES4LYF/model_shift](#group-14) (3)
- [RES4LYF/noise](#group-15) (7)
- [RES4LYF/patchers](#group-16) (1)
- [RES4LYF/precision](#group-17) (5)
- [RES4LYF/sampler_extensions](#group-18) (25)
- [RES4LYF/sampler_options](#group-19) (24)
- [RES4LYF/samplers](#group-20) (7)
- [RES4LYF/schedulers](#group-21) (8)
- [RES4LYF/sigmas](#group-22) (72)
- [RES4LYF/text](#group-23) (9)
- [RES4LYF/utilities](#group-24) (3)
- [RES4LYF/vae](#group-25) (4)
- [advanced/conditioning](#group-26) (1)
- [essentials/mask](#group-27) (1)
- [image](#group-28) (1)
- [latent](#group-29) (1)

</details>

<a name="group-1"></a>

### RES4LYF/conditioning

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [CLIPTextEncodeFluxUnguided](ports-01.md#node-1) | `CLIPTextEncodeFluxUnguided` | 3 / 0 | `CONDITIONING` · `INT` |
| [ClownRegionalConditioning](ports-01.md#node-2) | `ClownRegionalConditioning` | 2 / 3 | `COND_REGIONS` |
| [ClownRegionalConditioning2](ports-01.md#node-3) | `ClownRegionalConditioning2` | 9 / 5 | `CONDITIONING` |
| [ClownRegionalConditioning3](ports-01.md#node-4) | `ClownRegionalConditioning3` | 9 / 7 | `CONDITIONING` |
| [ClownRegionalConditioning\_AB](ports-01.md#node-5) | `ClownRegionalConditioning_AB` | 9 / 6 | `CONDITIONING` |
| [ClownRegionalConditioning\_ABC](ports-01.md#node-6) | `ClownRegionalConditioning_ABC` | 9 / 8 | `CONDITIONING` |
| [ClownRegionalConditionings](ports-01.md#node-7) | `ClownRegionalConditionings` | 8 / 3 | `CONDITIONING` |
| [Conditioning Multiply (RES4LYF)](ports-01.md#node-8) | `RES4LYFConditioningMultiply` | 2 / 0 | `CONDITIONING` |
| [ConditioningAdd](ports-01.md#node-9) | `ConditioningAdd` | 3 / 0 | `CONDITIONING` |
| [ConditioningAverageScheduler](ports-01.md#node-10) | `ConditioningAverageScheduler` | 3 / 0 | `CONDITIONING` |
| [ConditioningBatch4](ports-02.md#node-11) | `ConditioningBatch4` | 1 / 3 | `CONDITIONING` |
| [ConditioningBatch8](ports-02.md#node-12) | `ConditioningBatch8` | 1 / 7 | `CONDITIONING` |
| [ConditioningDownsample (T5)](ports-02.md#node-13) | `ConditioningDownsample (T5)` | 2 / 0 | `CONDITIONING` |
| [ConditioningOrthoCollin](ports-02.md#node-14) | `ConditioningOrthoCollin` | 4 / 0 | `CONDITIONING` |
| [ConditioningTruncate](ports-02.md#node-15) | `ConditioningTruncate` | 1 / 0 | `CONDITIONING` |
| [ConditioningZeroAndTruncate](ports-02.md#node-16) | `ConditioningZeroAndTruncate` | 1 / 1 | `CONDITIONING` |
| [StableCascade\_StageB\_Conditioning64](ports-02.md#node-17) | `StableCascade_StageB_Conditioning64` | 2 / 0 | `CONDITIONING` |
| [StyleModelApplyStyle](ports-02.md#node-18) | `StyleModelApplyStyle` | 4 / 0 | `CONDITIONING` |

<a name="group-2"></a>

### RES4LYF/images

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Film Grain](ports-02.md#node-19) | `Film Grain` | 6 / 0 | `IMAGE` |
| [Frame Select](ports-02.md#node-20) | `Frame Select` | 2 / 0 | `IMAGE` |
| [Frames Concat](ports-03.md#node-21) | `Frames Concat` | 2 / 0 | `IMAGE` |
| [Frames Slice](ports-03.md#node-22) | `Frames Slice` | 3 / 0 | `IMAGE` |
| [Frequency Separation Hard Light](ports-03.md#node-23) | `Frequency Separation Hard Light` | 0 / 3 | `IMAGE` |
| [Frequency Separation Hard Light LAB](ports-03.md#node-24) | `Frequency Separation Hard Light LAB` | 0 / 3 | `IMAGE` |
| [Frequency Separation Linear Light](ports-03.md#node-25) | `Frequency Separation Linear Light` | 0 / 3 | `IMAGE` |
| [Image Channels LAB](ports-03.md#node-26) | `Image Channels LAB` | 0 / 4 | `IMAGE` |
| [Image Crop Location Exact](ports-03.md#node-27) | `Image Crop Location Exact` | 6 / 0 | `IMAGE` · `CROP_DATA` |
| [Image Gaussian Blur](ports-03.md#node-28) | `Image Gaussian Blur` | 2 / 0 | `IMAGE` |
| [Image Get Color Swatches](ports-03.md#node-29) | `Image Get Color Swatches` | 1 / 0 | `COLOR_SWATCHES` |
| [Image Grain Add](ports-03.md#node-30) | `Image Grain Add` | 2 / 0 | `IMAGE` |
| [Image Median Blur](ports-04.md#node-31) | `Image Median Blur` | 2 / 0 | `IMAGE` |
| [Image Pair Split](ports-04.md#node-32) | `Image Pair Split` | 1 / 0 | `IMAGE` |
| [Image Repeat Tile To Size](ports-04.md#node-33) | `Image Repeat Tile To Size` | 4 / 0 | `IMAGE` |
| [Image Sharpen FS](ports-04.md#node-34) | `Image Sharpen FS` | 4 / 0 | `IMAGE` |
| [Masks From Color Swatches](ports-04.md#node-35) | `Masks From Color Swatches` | 2 / 0 | `MASK` |
| [Masks From Colors](ports-04.md#node-36) | `Masks From Colors` | 2 / 0 | `MASK` |
| [SetImageSize](ports-04.md#node-37) | `SetImageSize` | 2 / 0 | `INT` |
| [SetImageSizeWithScale](ports-04.md#node-38) | `SetImageSizeWithScale` | 3 / 0 | `INT` |

<a name="group-3"></a>

### RES4LYF/latents

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [EmptyLatentImage64](ports-04.md#node-39) | `EmptyLatentImage64` | 3 / 0 | `LATENT` |
| [EmptyLatentImageCustom](ports-04.md#node-40) | `EmptyLatentImageCustom` | 7 / 0 | `LATENT` |
| [Frame Select Latent](ports-05.md#node-41) | `Frame Select Latent` | 2 / 0 | `LATENT` |
| [Frame Select Latent Raw](ports-05.md#node-42) | `Frame Select Latent Raw` | 2 / 0 | `LATENT` |
| [Frames Concat Latent](ports-05.md#node-43) | `Frames Concat Latent` | 2 / 0 | `LATENT` |
| [Frames Concat Latent Raw](ports-05.md#node-44) | `Frames Concat Latent Raw` | 2 / 0 | `LATENT` |
| [Frames Slice Latent](ports-05.md#node-45) | `Frames Slice Latent` | 3 / 0 | `LATENT` |
| [Frames Slice Latent Raw](ports-05.md#node-46) | `Frames Slice Latent Raw` | 3 / 0 | `LATENT` |
| [Latent Batcher](ports-05.md#node-47) | `Latent Batcher` | 2 / 0 | `LATENT` |
| [Latent Channels From To](ports-05.md#node-48) | `Latent Channels From To` | 2 / 0 | `LATENT` |
| [Latent Clear State Info](ports-05.md#node-49) | `Latent Clear State Info` | 1 / 0 | `LATENT` |
| [Latent CropGuides State Info](ports-05.md#node-50) | `Latent CropGuides State Info` | 1 / 2 | `LATENT` · `CONDITIONING` |
| [Latent Display State Info](ports-06.md#node-51) | `Latent Display State Info` | 1 / 0 | `STRING` |
| [Latent Extract State Info](ports-06.md#node-52) | `Latent Extract State Info` | 1 / 0 | `SIGMAS` · `INT` · `STRING` … |
| [Latent Get Channel Means](ports-06.md#node-53) | `Latent Get Channel Means` | 1 / 0 | `SIGMAS` |
| [Latent Match Channelwise](ports-06.md#node-54) | `Latent Match Channelwise` | 3 / 3 | `LATENT` |
| [Latent Normalize Channels](ports-06.md#node-55) | `Latent Normalize Channels` | 3 / 0 | `LATENT` |
| [Latent Replace State Info](ports-06.md#node-56) | `Latent Replace State Info` | 5 / 4 | `LATENT` |
| [Latent to Cuda](ports-06.md#node-57) | `Latent to Cuda` | 2 / 1 | `LATENT` |
| [Latent to RawX](ports-06.md#node-58) | `Latent to RawX` | 1 / 0 | `LATENT` |
| [Latent Transfer State Info](ports-06.md#node-59) | `Latent Transfer State Info` | 2 / 0 | `LATENT` |
| [Latent TrimVideo State Info](ports-06.md#node-60) | `Latent TrimVideo State Info` | 2 / 0 | `LATENT` |
| [LatentBatch\_channels](ports-07.md#node-61) | `LatentBatch_channels` | 6 / 4 | `LATENT` |
| [LatentBatch\_channels\_16](ports-07.md#node-62) | `LatentBatch_channels_16` | 18 / 16 | `LATENT` |
| [LatentPhaseMagnitude](ports-07.md#node-63) | `LatentPhaseMagnitude` | 21 / 10 | `LATENT` |
| [LatentPhaseMagnitudeMultiply](ports-07.md#node-64) | `LatentPhaseMagnitudeMultiply` | 11 / 8 | `LATENT` |
| [LatentPhaseMagnitudeOffset](ports-07.md#node-65) | `LatentPhaseMagnitudeOffset` | 11 / 8 | `LATENT` |
| [LatentPhaseMagnitudePower](ports-07.md#node-66) | `LatentPhaseMagnitudePower` | 11 / 8 | `LATENT` |
| [LatentUpscaleWithVAE](ports-07.md#node-67) | `LatentUpscaleWithVAE` | 4 / 0 | `LATENT` |

<a name="group-4"></a>

### RES4LYF/legacy/sampler_extensions

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Legacy2\_ClownInpaint](ports-07.md#node-68) | `ClownInpaint` | 6 / 8 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [Legacy2\_ClownInpaintSimple](ports-07.md#node-69) | `ClownInpaintSimple` | 3 / 5 | `MODEL` · `CONDITIONING` · `LATENT` … |
| [Legacy2\_ClownsharKSamplerAutomation](ports-07.md#node-70) | `ClownsharKSamplerAutomation` | 0 / 3 | `AUTOMATION` |
| [Legacy2\_ClownsharKSamplerAutomation\_Advanced](ports-08.md#node-71) | `ClownsharKSamplerAutomation_Advanced` | 0 / 7 | `AUTOMATION` |
| [Legacy2\_ClownsharKSamplerGuide](ports-08.md#node-72) | `ClownsharKSamplerGuide` | 5 / 3 | `GUIDES` |
| [Legacy2\_ClownsharKSamplerGuides](ports-08.md#node-73) | `ClownsharKSamplerGuides` | 9 / 6 | `GUIDES` |
| [Legacy2\_ClownsharKSamplerOptions](ports-08.md#node-74) | `ClownsharKSamplerOptions` | 18 / 1 | `OPTIONS` |
| [Legacy2\_SamplerOptions\_GarbageCollection](ports-08.md#node-75) | `SamplerOptions_GarbageCollection` | 2 / 0 | `SAMPLER` |
| [Legacy2\_SamplerOptions\_TimestepScaling](ports-08.md#node-76) | `SamplerOptions_TimestepScaling` | 3 / 0 | `SAMPLER` |

<a name="group-5"></a>

### RES4LYF/legacy/sampler_options

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Legacy2\_ClownOptions\_FrameWeights](ports-08.md#node-77) | `ClownOptions_FrameWeights` | 1 / 1 | `OPTIONS` |
| [Legacy2\_ClownOptions\_SDE\_Noise](ports-08.md#node-78) | `ClownOptions_SDE_Noise` | 1 / 2 | `OPTIONS` |

<a name="group-6"></a>

### RES4LYF/legacy/samplers

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Legacy2\_ClownSampler](ports-08.md#node-79) | `ClownSampler` | 9 / 4 | `SAMPLER` |
| [Legacy2\_ClownSamplerAdvanced](ports-08.md#node-80) | `ClownSamplerAdvanced` | 12 / 4 | `SAMPLER` |
| [Legacy2\_ClownsharKSampler](ports-09.md#node-81) | `ClownsharKSampler` | 16 / 7 | `LATENT` |
| [Legacy\_ClownSampler](ports-09.md#node-82) | `Legacy_ClownSampler` | 17 / 5 | `SAMPLER` |
| [Legacy\_ClownsharKSampler](ports-09.md#node-83) | `Legacy_ClownsharKSampler` | 18 / 6 | `LATENT` |
| [Legacy\_ClownsharKSamplerGuides](ports-09.md#node-84) | `Legacy_ClownsharKSamplerGuides` | 6 / 4 | `GUIDES` |
| [Legacy\_SharkSampler](ports-09.md#node-85) | `Legacy_SharkSampler` | 20 / 3 | `LATENT` |

<a name="group-7"></a>

### RES4LYF/legacy/samplers/UltraCascade

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Legacy2\_UltraSharkSampler](ports-09.md#node-86) | `UltraSharkSampler` | 15 / 2 | `LATENT` |

<a name="group-8"></a>

### RES4LYF/legacy/samplers/ultracascade

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [UltraSharkSampler Tiled](ports-09.md#node-87) | `UltraSharkSampler Tiled` | 22 / 4 | `LATENT` |

<a name="group-9"></a>

### RES4LYF/loaders

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ClownModelLoader](ports-09.md#node-88) | `ClownModelLoader` | 8 / 0 | `MODEL` · `CLIP` · `VAE` |
| [FluxLoader](ports-09.md#node-89) | `FluxLoader` | 7 / 0 | `MODEL` · `CLIP` · `VAE` … |
| [SD35Loader](ports-09.md#node-90) | `SD35Loader` | 6 / 0 | `MODEL` · `CLIP` · `VAE` |

<a name="group-10"></a>

### RES4LYF/masks

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Frames Concat Masks](ports-10.md#node-91) | `Frames Concat Masks` | 2 / 8 | `MASK` |
| [Frames Latent ReverseOrder](ports-10.md#node-92) | `Frames Latent ReverseOrder` | 1 / 0 | `LATENT` |
| [Frames Masks Uninterpolate](ports-10.md#node-93) | `Frames Masks Uninterpolate` | 2 / 0 | `MASK` |
| [Frames Masks ZeroOut](ports-10.md#node-94) | `Frames Masks ZeroOut` | 2 / 0 | `MASK` |
| [MaskEdge](ports-10.md#node-95) | `MaskEdge` | 5 / 0 | `MASK` |
| [MaskFloatToBoolean](ports-10.md#node-96) | `MaskFloatToBoolean` | 1 / 0 | `MASK` |
| [Masks Unpack 16](ports-10.md#node-97) | `Masks Unpack 16` | 1 / 0 | `MASK` |
| [Masks Unpack 4](ports-10.md#node-98) | `Masks Unpack 4` | 1 / 0 | `MASK` |
| [Masks Unpack 8](ports-10.md#node-99) | `Masks Unpack 8` | 1 / 0 | `MASK` |
| [MaskToggle](ports-10.md#node-100) | `MaskToggle` | 2 / 0 | `MASK` |
| [TemporalCrossAttnMask](ports-11.md#node-101) | `TemporalCrossAttnMask` | 2 / 0 | `MASK` |
| [TemporalMaskGenerator](ports-11.md#node-102) | `TemporalMaskGenerator` | 3 / 0 | `MASK` |
| [TemporalSplitAttnMask](ports-11.md#node-103) | `TemporalSplitAttnMask` | 4 / 0 | `MASK` |
| [TemporalSplitAttnMask (Midframe)](ports-11.md#node-104) | `TemporalSplitAttnMask (Midframe)` | 5 / 0 | `MASK` |

<a name="group-11"></a>

### RES4LYF/model

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ClownpileModelWanVideo](ports-11.md#node-105) | `ClownpileModelWanVideo` | 9 / 0 | `MODEL` |

<a name="group-12"></a>

### RES4LYF/model_merging

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [UNetSave](ports-11.md#node-106) | `UNetSave` | 2 / 0 | Output node |

<a name="group-13"></a>

### RES4LYF/model_patches

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FluxGuidanceDisable](ports-11.md#node-107) | `FluxGuidanceDisable` | 3 / 0 | `MODEL` |
| [FluxOrthoCFGPatcher](ports-11.md#node-108) | `FluxOrthoCFGPatcher` | 5 / 0 | `MODEL` |
| [ReAuraPatcher](ports-11.md#node-109) | `ReAuraPatcher` | 3 / 0 | `MODEL` |
| [ReAuraPatcherAdvanced](ports-11.md#node-110) | `ReAuraPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReChromaPatcher](ports-12.md#node-111) | `ReChromaPatcher` | 3 / 0 | `MODEL` |
| [ReChromaPatcherAdvanced](ports-12.md#node-112) | `ReChromaPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReFluxPatcher](ports-12.md#node-113) | `ReFluxPatcher` | 3 / 0 | `MODEL` |
| [ReFluxPatcherAdvanced](ports-12.md#node-114) | `ReFluxPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReHiDreamPatcher](ports-12.md#node-115) | `ReHiDreamPatcher` | 3 / 0 | `MODEL` |
| [ReHiDreamPatcherAdvanced](ports-12.md#node-116) | `ReHiDreamPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReLTXVPatcher](ports-12.md#node-117) | `ReLTXVPatcher` | 3 / 0 | `MODEL` |
| [ReLTXVPatcherAdvanced](ports-12.md#node-118) | `ReLTXVPatcherAdvanced` | 5 / 0 | `MODEL` |
| [ReReduxPatcher](ports-12.md#node-119) | `ReReduxPatcher` | 3 / 0 | `STYLE_MODEL` |
| [ReSD35Patcher](ports-12.md#node-120) | `ReSD35Patcher` | 3 / 0 | `MODEL` |
| [ReSD35PatcherAdvanced](ports-13.md#node-121) | `ReSD35PatcherAdvanced` | 4 / 0 | `MODEL` |
| [ReSDPatcher](ports-13.md#node-122) | `ReSDPatcher` | 3 / 0 | `MODEL` |
| [ReWanPatcher](ports-13.md#node-123) | `ReWanPatcher` | 2 / 0 | `MODEL` |
| [ReWanPatcherAdvanced](ports-13.md#node-124) | `ReWanPatcherAdvanced` | 6 / 0 | `MODEL` |
| [TorchCompileModelAura](ports-13.md#node-125) | `TorchCompileModelAura` | 6 / 0 | `MODEL` |
| [TorchCompileModelFluxAdv](ports-13.md#node-126) | `TorchCompileModelFluxAdv` | 7 / 0 | `MODEL` |
| [TorchCompileModels](ports-13.md#node-127) | `TorchCompileModels` | 7 / 0 | `MODEL` |
| [TorchCompileModelSD35](ports-13.md#node-128) | `TorchCompileModelSD35` | 6 / 0 | `MODEL` |

<a name="group-14"></a>

### RES4LYF/model_shift

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ModelSamplingAdvanced](ports-13.md#node-129) | `ModelSamplingAdvanced` | 3 / 0 | `MODEL` |
| [ModelSamplingAdvancedResolution](ports-13.md#node-130) | `ModelSamplingAdvancedResolution` | 5 / 0 | `MODEL` |
| [ModelTimestepPatcher](ports-14.md#node-131) | `ModelTimestepPatcher` | 3 / 0 | `MODEL` |

<a name="group-15"></a>

### RES4LYF/noise

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [AdvancedNoise](ports-14.md#node-132) | `AdvancedNoise` | 4 / 0 | `NOISE` |
| [LatentNoiseBatch\_fractal](ports-14.md#node-133) | `LatentNoiseBatch_fractal` | 5 / 3 | `LATENT` |
| [LatentNoiseBatch\_gaussian](ports-14.md#node-134) | `LatentNoiseBatch_gaussian` | 5 / 3 | `LATENT` |
| [LatentNoiseBatch\_gaussian\_channels](ports-14.md#node-135) | `LatentNoiseBatch_gaussian_channels` | 9 / 6 | `LATENT` |
| [LatentNoiseBatch\_perlin](ports-14.md#node-136) | `LatentNoiseBatch_perlin` | 5 / 1 | `LATENT` |
| [LatentNoised](ports-14.md#node-137) | `LatentNoised` | 9 / 2 | `LATENT` |
| [LatentNoiseList](ports-14.md#node-138) | `LatentNoiseList` | 5 / 2 | `LATENT` |

<a name="group-16"></a>

### RES4LYF/patchers

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LayerPatcher](ports-14.md#node-139) | `LayerPatcher` | 5 / 0 | `MODEL` |

<a name="group-17"></a>

### RES4LYF/precision

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Conditioning Recast FP64](ports-14.md#node-140) | `Conditioning Recast FP64` | 1 / 1 | `CONDITIONING` |
| [Set Precision](ports-15.md#node-141) | `Set Precision` | 3 / 0 | `LATENT` |
| [Set Precision Advanced](ports-15.md#node-142) | `Set Precision Advanced` | 3 / 0 | `LATENT` |
| [Set Precision Universal](ports-15.md#node-143) | `Set Precision Universal` | 2 / 4 | `CONDITIONING` · `SIGMAS` · `LATENT` |
| [Sigmas Recast](ports-15.md#node-144) | `Sigmas Recast` | 3 / 0 | `SIGMAS` |

<a name="group-18"></a>

### RES4LYF/sampler_extensions

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ClownGuide](ports-15.md#node-145) | `ClownGuide_Beta` | 9 / 3 | `GUIDES` |
| [ClownGuide AdaIN (HiDream)](ports-15.md#node-146) | `ClownGuide_AdaIN_MMDiT_Beta` | 9 / 4 | `GUIDES` |
| [ClownGuide AttnInj (HiDream)](ports-15.md#node-147) | `ClownGuide_AttnInj_MMDiT_Beta` | 21 / 4 | `GUIDES` |
| [ClownGuide Mean](ports-15.md#node-148) | `ClownGuide_Mean_Beta` | 6 / 4 | `GUIDES` |
| [ClownGuide SelfRefine](ports-15.md#node-149) | `ClownGuide_SelfRefine` | 11 / 2 | `GUIDES` |
| [ClownGuide Style](ports-15.md#node-150) | `ClownGuide_Style_Beta` | 8 / 4 | `GUIDES` |
| [ClownGuide\_FrequencySeparation](ports-16.md#node-151) | `ClownGuide_FrequencySeparation` | 9 / 1 | `GUIDES` |
| [ClownGuide\_Style\_EdgeWidth](ports-16.md#node-152) | `ClownGuide_Style_EdgeWidth` | 1 / 1 | `GUIDES` |
| [ClownGuide\_Style\_TileSize](ports-16.md#node-153) | `ClownGuide_Style_TileSize` | 3 / 1 | `GUIDES` |
| [ClownGuide\_StyleNorm\_Advanced\_HiDream](ports-16.md#node-154) | `ClownGuide_StyleNorm_Advanced_HiDream` | 56 / 4 | `GUIDES` |
| [ClownGuides](ports-16.md#node-155) | `ClownGuides_Beta` | 14 / 5 | `GUIDES` |
| [ClownGuides Sync](ports-16.md#node-156) | `ClownGuides_Sync` | 17 / 7 | `GUIDES` |
| [ClownGuides Sync\_Advanced](ports-16.md#node-157) | `ClownGuides_Sync_Advanced` | 61 / 20 | `GUIDES` |
| [ClownGuides VideoAudio Mask](ports-16.md#node-158) | `ClownGuides_VideoAudioMask` | 9 / 1 | `MASK` |
| [ClownGuidesAB](ports-16.md#node-159) | `ClownGuidesAB_Beta` | 14 / 6 | `GUIDES` |
| [ClownStyle\_Attn\_MMDiT](ports-16.md#node-160) | `ClownStyle_Attn_MMDiT` | 14 / 2 | `BLOCKS` |
| [ClownStyle\_Attn\_UNet](ports-17.md#node-161) | `ClownStyle_Attn_UNet` | 12 / 2 | `BLOCKS` |
| [ClownStyle\_Block\_MMDiT](ports-17.md#node-162) | `ClownStyle_Block_MMDiT` | 18 / 2 | `BLOCKS` |
| [ClownStyle\_Block\_UNet](ports-17.md#node-163) | `ClownStyle_Block_UNet` | 10 / 2 | `BLOCKS` |
| [ClownStyle\_Boost](ports-17.md#node-164) | `ClownStyle_Boost` | 8 / 1 | `GUIDES` |
| [ClownStyle\_MMDiT](ports-17.md#node-165) | `ClownStyle_MMDiT` | 6 / 6 | `GUIDES` |
| [ClownStyle\_ResBlock\_UNet](ports-17.md#node-166) | `ClownStyle_ResBlock_UNet` | 17 / 2 | `BLOCKS` |
| [ClownStyle\_SpatialBlock\_UNet](ports-17.md#node-167) | `ClownStyle_SpatialBlock_UNet` | 13 / 2 | `BLOCKS` |
| [ClownStyle\_TransformerBlock\_UNet](ports-17.md#node-168) | `ClownStyle_TransformerBlock_UNet` | 16 / 2 | `BLOCKS` |
| [ClownStyle\_UNet](ports-17.md#node-169) | `ClownStyle_UNet` | 6 / 6 | `GUIDES` |

<a name="group-19"></a>

### RES4LYF/sampler_options

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ClownOptions Automation](ports-17.md#node-170) | `ClownOptions_Automation_Beta` | 0 / 7 | `OPTIONS` |
| [ClownOptions Combine](ports-18.md#node-171) | `ClownOptions_Combine` | 1 / 0 | `OPTIONS` |
| [ClownOptions Cycles](ports-18.md#node-172) | `ClownOptions_Cycles_Beta` | 7 / 1 | `OPTIONS` |
| [ClownOptions Detail Boost](ports-18.md#node-173) | `ClownOptions_DetailBoost_Beta` | 6 / 3 | `OPTIONS` |
| [ClownOptions Extra Options](ports-18.md#node-174) | `ClownOptions_ExtraOptions_Beta` | 1 / 1 | `OPTIONS` |
| [ClownOptions Frameweights](ports-18.md#node-175) | `ClownOptions_Frameweights` | 5 / 3 | `OPTIONS` |
| [ClownOptions Implicit Steps](ports-18.md#node-176) | `ClownOptions_ImplicitSteps_Beta` | 4 / 1 | `OPTIONS` |
| [ClownOptions Latent Normalize](ports-18.md#node-177) | `ClownOptions_LatentNormalize` | 2 / 1 | `OPTIONS` |
| [ClownOptions Momentum](ports-18.md#node-178) | `ClownOptions_Momentum_Beta` | 1 / 1 | `OPTIONS` |
| [ClownOptions SDE](ports-18.md#node-179) | `ClownOptions_SDE_Beta` | 7 / 3 | `OPTIONS` |
| [ClownOptions SDE Mask](ports-18.md#node-180) | `ClownOptions_SDE_Mask_Beta` | 3 / 2 | `OPTIONS` |
| [ClownOptions Sigma Scaling](ports-19.md#node-181) | `ClownOptions_SigmaScaling_Beta` | 7 / 3 | `OPTIONS` |
| [ClownOptions Step Size](ports-19.md#node-182) | `ClownOptions_StepSize_Beta` | 4 / 1 | `OPTIONS` |
| [ClownOptions Swap Sampler](ports-19.md#node-183) | `ClownOptions_SwapSampler_Beta` | 4 / 1 | `OPTIONS` |
| [ClownOptions Tile](ports-19.md#node-184) | `ClownOptions_Tile_Beta` | 2 / 1 | `OPTIONS` |
| [ClownOptions Tile Advanced](ports-19.md#node-185) | `ClownOptions_Tile_Advanced_Beta` | 1 / 1 | `OPTIONS` |
| [ClownOptions\_FlowGuide](ports-19.md#node-186) | `ClownOptions_FlowGuide` | 1 / 1 | `OPTIONS` |
| [ClownSamplerSelector](ports-19.md#node-187) | `ClownSamplerSelector_Beta` | 1 / 0 | `COMBO` |
| [SharkOptions](ports-19.md#node-188) | `SharkOptions_Beta` | 4 / 1 | `OPTIONS` |
| [SharkOptions Guide Cond](ports-19.md#node-189) | `SharkOptions_GuideCond_Beta` | 0 / 4 | `OPTIONS` |
| [SharkOptions Guide Conds](ports-19.md#node-190) | `SharkOptions_GuideConds_Beta` | 0 / 7 | `OPTIONS` |
| [SharkOptions Guider Input](ports-20.md#node-191) | `SharkOptions_GuiderInput` | 1 / 1 | `OPTIONS` |
| [SharkOptions Start Step](ports-20.md#node-192) | `SharkOptions_StartStep_Beta` | 1 / 1 | `OPTIONS` |
| [SharkOptions UltraCascade Latent](ports-20.md#node-193) | `SharkOptions_UltraCascade_Latent_Beta` | 2 / 1 | `OPTIONS` |

<a name="group-20"></a>

### RES4LYF/samplers

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [BongSampler](ports-20.md#node-194) | `BongSampler` | 7 / 3 | `LATENT` |
| [ClownSampler](ports-20.md#node-195) | `ClownSampler_Beta` | 4 / 2 | `SAMPLER` |
| [ClownSamplerAdvanced](ports-20.md#node-196) | `ClownSamplerAdvanced_Beta` | 25 / 4 | `SAMPLER` |
| [ClownsharkChainsampler](ports-20.md#node-197) | `ClownsharkChainsampler_Beta` | 6 / 7 | `LATENT` · `OPTIONS` |
| [ClownsharKSampler](ports-20.md#node-198) | `ClownsharKSampler_Beta` | 10 / 7 | `LATENT` · `OPTIONS` |
| [SharkChainsampler](ports-20.md#node-199) | `SharkChainsampler_Beta` | 3 / 7 | `LATENT` · `OPTIONS` |
| [SharkSampler](ports-20.md#node-200) | `SharkSampler_Beta` | 7 / 7 | `LATENT` · `OPTIONS` |

<a name="group-21"></a>

### RES4LYF/schedulers

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [ClownScheduler](ports-21.md#node-201) | `ClownScheduler` | 9 / 1 | `SIGMAS` |
| [Constant Scheduler](ports-21.md#node-202) | `Constant Scheduler` | 4 / 0 | `SIGMAS` |
| [Linear Quadratic Advanced](ports-21.md#node-203) | `Linear Quadratic Advanced` | 5 / 0 | `SIGMAS` |
| [Sigmas Iteration Karras](ports-21.md#node-204) | `Sigmas Iteration Karras` | 7 / 2 | `SIGMAS` |
| [Sigmas Iteration Polyexp](ports-21.md#node-205) | `Sigmas Iteration Polyexp` | 7 / 2 | `SIGMAS` |
| [Tan Scheduler](ports-21.md#node-206) | `Tan Scheduler` | 7 / 0 | `SIGMAS` |
| [Tan Scheduler 2](ports-21.md#node-207) | `Tan Scheduler 2` | 10 / 0 | `SIGMAS` |
| [Tan Scheduler 2 Simple](ports-21.md#node-208) | `Tan Scheduler 2 Simple` | 9 / 0 | `SIGMAS` |

<a name="group-22"></a>

### RES4LYF/sigmas

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Sigmas Abs](ports-21.md#node-209) | `Sigmas Abs` | 1 / 0 | `SIGMAS` |
| [Sigmas AdaptiveNoiseFloor](ports-21.md#node-210) | `Sigmas AdaptiveNoiseFloor` | 4 / 0 | `SIGMAS` |
| [Sigmas AdaptiveStep](ports-22.md#node-211) | `Sigmas AdaptiveStep` | 6 / 0 | `SIGMAS` |
| [Sigmas Add](ports-22.md#node-212) | `Sigmas Add` | 2 / 0 | `SIGMAS` |
| [Sigmas Append](ports-22.md#node-213) | `Sigmas Append` | 3 / 1 | `SIGMAS` |
| [Sigmas ArcCosine](ports-22.md#node-214) | `Sigmas ArcCosine` | 5 / 0 | `SIGMAS` |
| [Sigmas ArcSine](ports-22.md#node-215) | `Sigmas ArcSine` | 5 / 0 | `SIGMAS` |
| [Sigmas ArcTangent](ports-22.md#node-216) | `Sigmas ArcTangent` | 4 / 0 | `SIGMAS` |
| [Sigmas Attractor](ports-22.md#node-217) | `Sigmas Attractor` | 6 / 0 | `SIGMAS` |
| [Sigmas CatmullRom](ports-22.md#node-218) | `Sigmas CatmullRom` | 4 / 0 | `SIGMAS` |
| [Sigmas Chaos](ports-22.md#node-219) | `Sigmas Chaos` | 6 / 0 | `SIGMAS` |
| [Sigmas Cleanup](ports-22.md#node-220) | `Sigmas Cleanup` | 2 / 0 | `SIGMAS` |
| [Sigmas CNFInverse](ports-23.md#node-221) | `Sigmas CNFInverse` | 4 / 0 | `SIGMAS` |
| [Sigmas CollatzIteration](ports-23.md#node-222) | `Sigmas CollatzIteration` | 4 / 0 | `SIGMAS` |
| [Sigmas Concat](ports-23.md#node-223) | `Sigmas Concat` | 2 / 0 | `SIGMAS` |
| [Sigmas ConwaySequence](ports-23.md#node-224) | `Sigmas ConwaySequence` | 5 / 0 | `SIGMAS` |
| [Sigmas Count](ports-23.md#node-225) | `Sigmas Count` | 1 / 0 | `INT` |
| [Sigmas CrossProduct](ports-23.md#node-226) | `Sigmas CrossProduct` | 2 / 0 | `SIGMAS` |
| [Sigmas DeleteBelowFloor](ports-23.md#node-227) | `Sigmas DeleteBelowFloor` | 2 / 0 | `SIGMAS` |
| [Sigmas DeleteDuplicates](ports-23.md#node-228) | `Sigmas DeleteDuplicates` | 1 / 0 | `SIGMAS` |
| [Sigmas DotProduct](ports-23.md#node-229) | `Sigmas DotProduct` | 3 / 0 | `SIGMAS` |
| [Sigmas Easing](ports-23.md#node-230) | `Sigmas Easing` | 6 / 0 | `SIGMAS` |
| [Sigmas Fmod](ports-24.md#node-231) | `Sigmas Fmod` | 2 / 0 | `SIGMAS` |
| [Sigmas Frac](ports-24.md#node-232) | `Sigmas Frac` | 1 / 0 | `SIGMAS` |
| [Sigmas From Text](ports-24.md#node-233) | `Sigmas From Text` | 1 / 0 | `SIGMAS` |
| [Sigmas GammaBeta](ports-24.md#node-234) | `Sigmas GammaBeta` | 7 / 0 | `SIGMAS` |
| [Sigmas Gaussian](ports-24.md#node-235) | `Sigmas Gaussian` | 5 / 0 | `SIGMAS` |
| [Sigmas GaussianCDF](ports-24.md#node-236) | `Sigmas GaussianCDF` | 4 / 0 | `SIGMAS` |
| [Sigmas GilbreathSequence](ports-24.md#node-237) | `Sigmas GilbreathSequence` | 5 / 0 | `SIGMAS` |
| [Sigmas HarmonicDecay](ports-24.md#node-238) | `Sigmas HarmonicDecay` | 6 / 0 | `SIGMAS` |
| [Sigmas Hyperbolic](ports-24.md#node-239) | `Sigmas Hyperbolic` | 4 / 0 | `SIGMAS` |
| [Sigmas If](ports-24.md#node-240) | `Sigmas If` | 5 / 0 | `SIGMAS` |
| [Sigmas InvLerp](ports-25.md#node-241) | `Sigmas InvLerp` | 3 / 0 | `SIGMAS` |
| [Sigmas KernelSmooth](ports-25.md#node-242) | `Sigmas KernelSmooth` | 4 / 0 | `SIGMAS` |
| [Sigmas LambertW](ports-25.md#node-243) | `Sigmas LambertW` | 5 / 0 | `SIGMAS` |
| [Sigmas LangevinDynamics](ports-25.md#node-244) | `Sigmas LangevinDynamics` | 6 / 0 | `SIGMAS` |
| [Sigmas Lerp](ports-25.md#node-245) | `Sigmas Lerp` | 4 / 0 | `SIGMAS` |
| [Sigmas LinearSine](ports-25.md#node-246) | `Sigmas LinearSine` | 5 / 0 | `SIGMAS` |
| [Sigmas Logarithm2](ports-25.md#node-247) | `Sigmas Logarithm2` | 3 / 0 | `SIGMAS` |
| [Sigmas Math1](ports-25.md#node-248) | `Sigmas Math1` | 10 / 3 | `SIGMAS` |
| [Sigmas Math3](ports-25.md#node-249) | `Sigmas Math3` | 3 / 18 | `SIGMAS` |
| [Sigmas Modulus](ports-25.md#node-250) | `Sigmas Modulus` | 2 / 0 | `SIGMAS` |
| [Sigmas Mult](ports-26.md#node-251) | `Sigmas Mult` | 2 / 1 | `SIGMAS` |
| [Sigmas Noise Inversion](ports-26.md#node-252) | `Sigmas Noise Inversion` | 1 / 0 | `SIGMAS` |
| [Sigmas NormalizingFlows](ports-26.md#node-253) | `Sigmas NormalizingFlows` | 6 / 0 | `SIGMAS` |
| [Sigmas Pad](ports-26.md#node-254) | `Sigmas Pad` | 2 / 0 | `SIGMAS` |
| [Sigmas Percentile](ports-26.md#node-255) | `Sigmas Percentile` | 6 / 0 | `SIGMAS` |
| [Sigmas PersistentHomology](ports-26.md#node-256) | `Sigmas PersistentHomology` | 6 / 0 | `SIGMAS` |
| [Sigmas Power](ports-26.md#node-257) | `Sigmas Power` | 2 / 0 | `SIGMAS` |
| [Sigmas QuantileNorm](ports-26.md#node-258) | `Sigmas QuantileNorm` | 3 / 1 | `SIGMAS` |
| [Sigmas Quotient](ports-26.md#node-259) | `Sigmas Quotient` | 2 / 0 | `SIGMAS` |
| [Sigmas ReactionDiffusion](ports-26.md#node-260) | `Sigmas ReactionDiffusion` | 9 / 0 | `SIGMAS` |
| [Sigmas Resample](ports-27.md#node-261) | `Sigmas Resample` | 5 / 0 | `SIGMAS` |
| [Sigmas Rescale](ports-27.md#node-262) | `Sigmas Rescale` | 3 / 0 | `SIGMAS` |
| [Sigmas RiemannianFlow](ports-27.md#node-263) | `Sigmas RiemannianFlow` | 5 / 0 | `SIGMAS` |
| [Sigmas SetFloor](ports-27.md#node-264) | `Sigmas SetFloor` | 3 / 0 | `SIGMAS` |
| [Sigmas Sigmoid](ports-27.md#node-265) | `Sigmas Sigmoid` | 5 / 0 | `SIGMAS` |
| [Sigmas SmoothStep](ports-27.md#node-266) | `Sigmas SmoothStep` | 4 / 0 | `SIGMAS` |
| [Sigmas Split](ports-27.md#node-267) | `Sigmas Split` | 3 / 0 | `SIGMAS` |
| [Sigmas Split Value](ports-27.md#node-268) | `Sigmas Split Value` | 3 / 0 | `SIGMAS` |
| [Sigmas SquareRoot](ports-27.md#node-269) | `Sigmas SquareRoot` | 2 / 0 | `SIGMAS` |
| [Sigmas Start](ports-27.md#node-270) | `Sigmas Start` | 2 / 0 | `SIGMAS` |
| [Sigmas StepwiseMultirate](ports-28.md#node-271) | `Sigmas StepwiseMultirate` | 6 / 0 | `SIGMAS` |
| [Sigmas TimeStep](ports-28.md#node-272) | `Sigmas TimeStep` | 4 / 0 | `SIGMAS` |
| [Sigmas Truncate](ports-28.md#node-273) | `Sigmas Truncate` | 2 / 0 | `SIGMAS` |
| [Sigmas Unpad](ports-28.md#node-274) | `Sigmas Unpad` | 1 / 0 | `SIGMAS` |
| [Sigmas Variance Floor](ports-28.md#node-275) | `Sigmas Variance Floor` | 1 / 0 | `SIGMAS` |
| [Sigmas ZetaEta](ports-28.md#node-276) | `Sigmas ZetaEta` | 6 / 0 | `SIGMAS` |
| [Sigmas2 Add](ports-28.md#node-277) | `Sigmas2 Add` | 2 / 0 | `SIGMAS` |
| [Sigmas2 Mult](ports-28.md#node-278) | `Sigmas2 Mult` | 2 / 0 | `SIGMAS` |
| [SigmasPreview](ports-28.md#node-279) | `SigmasPreview` | 3 / 0 | `IMAGE` |
| [SigmasSchedulePreview](ports-28.md#node-280) | `SigmasSchedulePreview` | 10 / 1 | Output node |

<a name="group-23"></a>

### RES4LYF/text

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [TextBox1](ports-29.md#node-281) | `TextBox1` | 1 / 0 | `STRING` |
| [TextBox2](ports-29.md#node-282) | `TextBox2` | 2 / 0 | `STRING` |
| [TextBox3](ports-29.md#node-283) | `TextBox3` | 3 / 0 | `STRING` |
| [TextBoxConcatenate](ports-29.md#node-284) | `TextBoxConcatenate` | 1 / 3 | `STRING` |
| [TextConcatenate](ports-29.md#node-285) | `TextConcatenate` | 0 / 3 | `STRING` |
| [TextLoadFile](ports-29.md#node-286) | `TextLoadFile` | 1 / 0 | `STRING` |
| [TextShuffle](ports-29.md#node-287) | `TextShuffle` | 3 / 0 | `STRING` |
| [TextShuffleAndTruncate](ports-29.md#node-288) | `TextShuffleAndTruncate` | 5 / 1 | `STRING` |
| [TextTruncateTokens](ports-29.md#node-289) | `TextTruncateTokens` | 5 / 1 | `STRING` |

<a name="group-24"></a>

### RES4LYF/utilities

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Base64ToConditioning](ports-29.md#node-290) | `Base64ToConditioning` | 1 / 0 | `CONDITIONING` |
| [ConditioningToBase64](ports-30.md#node-291) | `ConditioningToBase64` | 1 / 0 | `STRING` |
| [SeedGenerator](ports-30.md#node-292) | `SeedGenerator` | 1 / 0 | `INT` |

<a name="group-25"></a>

### RES4LYF/vae

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [PrepForUnsampling](ports-30.md#node-293) | `PrepForUnsampling` | 8 / 5 | `LATENT` · `MASK` · `INT` |
| [StableCascade\_StageC\_VAEEncode\_Exact](ports-30.md#node-294) | `StableCascade_StageC_VAEEncode_Exact` | 4 / 0 | `LATENT` |
| [VAEEncodeAdvanced](ports-30.md#node-295) | `VAEEncodeAdvanced` | 8 / 5 | `LATENT` · `MASK` · `INT` |
| [VAEStyleTransferLatent](ports-30.md#node-296) | `VAEStyleTransferLatent` | 4 / 0 | `LATENT` |

<a name="group-26"></a>

### advanced/conditioning

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [CrossAttn\_EraseReplace\_HiDream](ports-30.md#node-297) | `CrossAttn_EraseReplace_HiDream` | 9 / 0 | `CONDITIONING` |

<a name="group-27"></a>

### essentials/mask

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Mask Bounding Box Aspect Ratio](ports-30.md#node-298) | `Mask Bounding Box Aspect Ratio` | 4 / 2 | `IMAGE` · `MASK` · `INT` |

<a name="group-28"></a>

### image

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Mask Sketch](ports-30.md#node-299) | `Mask Sketch` | 1 / 0 | `IMAGE` · `MASK` |

<a name="group-29"></a>

### latent

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Latent Upscale State Info](ports-30.md#node-300) | `Latent Upscale State Info` | 3 / 0 | `LATENT` |
