# Frame Interpolation · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Make Interpolation State List](#node-11) | `Make Interpolation State List` | 2 / 0 | `INTERPOLATION_STATES` |
| [MOMO VFI (only supports 2x multiplier)](#node-12) | `MOMO VFI` | 5 / 1 | `IMAGE` |
| [RIFE VFI (recommend rife4.25+)](#node-13) | `RIFE VFI` | 10 / 1 | `IMAGE` |
| [Sepconv VFI](#node-14) | `Sepconv VFI` | 4 / 1 | `IMAGE` |
| [STMFNet VFI](#node-15) | `STMFNet VFI` | 5 / 1 | `IMAGE` |
| [KSampler Gradually Adding More Denoise (efficient)](#node-16) | `KSampler Gradually Adding More Denoise (efficient)` | 12 / 1 | `MODEL` · `CONDITIONING` · `LATENT` … |

<a name="node-11"></a>

### Make Interpolation State List

工作流标识 `Make Interpolation State List`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

![Make Interpolation State List · 接线图](art/node-011.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frame_indices` | `STRING` | 文本 |
| 必填 | `is_skip_list` | `BOOLEAN` | 布尔值 |
| 输出 1 | `INTERPOLATION_STATES` | `INTERPOLATION_STATES` | — |

<a name="node-12"></a>

### MOMO VFI (only supports 2x multiplier)

工作流标识 `MOMO VFI`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

![MOMO VFI (only supports 2x multiplier) · 接线图](art/node-012.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `clear_cache_after_n_frames` | `INT` | 1 ～ 1000 |
| 必填 | `multiplier` | `INT` | 2 ～ 2 |
| 必填 | `num_inference_steps` | `INT` | 2 ～ 20 |
| 可选 | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-13"></a>

### RIFE VFI (recommend rife4.25+)

工作流标识 `RIFE VFI`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

![RIFE VFI (recommend rife4.25+) · 接线图](art/node-013.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `clear_cache_after_n_frames` | `INT` | 1 ～ 1000 |
| 必填 | `multiplier` | `INT` | 整数 |
| 必填 | `fast_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `ensemble` | `BOOLEAN` | 布尔值 |
| 必填 | `scale_factor` | `COMBO` | 下拉选项 |
| 必填 | `dtype` | `COMBO` | `float32` / `float16` / `bfloat16` |
| 必填 | `torch_compile` | `BOOLEAN` | 布尔值 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 可选 | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-14"></a>

### Sepconv VFI

工作流标识 `Sepconv VFI`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

![Sepconv VFI · 接线图](art/node-014.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `clear_cache_after_n_frames` | `INT` | 1 ～ 1000 |
| 必填 | `multiplier` | `INT` | 2 ～ 1000 |
| 可选 | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-15"></a>

### STMFNet VFI

工作流标识 `STMFNet VFI`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

![STMFNet VFI · 接线图](art/node-015.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `clear_cache_after_n_frames` | `INT` | 1 ～ 1000 |
| 必填 | `multiplier` | `INT` | 2 ～ 2 |
| 必填 | `duplicate_first_last_frames` | `BOOLEAN` | 布尔值 |
| 可选 | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-16"></a>

### KSampler Gradually Adding More Denoise (efficient)

工作流标识 `KSampler Gradually Adding More Denoise (efficient)`　·　菜单 `ComfyUI-Frame-Interpolation/others`

![KSampler Gradually Adding More Denoise (efficient) · 接线图](art/node-016.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 10000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `start_denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `denoise_increment` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `denoise_increment_steps` | `INT` | 1 ～ 10000 |
| 可选 | `optional_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CONDITIONING+` | `CONDITIONING` | 条件数据 |
| 输出 3 | `CONDITIONING-` | `CONDITIONING` | 条件数据 |
| 输出 4 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 5 | `VAE` | `VAE` | 图像编解码器 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)
