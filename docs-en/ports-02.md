# Frame Interpolation · Node reference

[Node index](nodes.md) · [Previous](ports-01.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Make Interpolation State List](#node-11) | `Make Interpolation State List` | 2 / 0 | `INTERPOLATION_STATES` |
| [MOMO VFI (only supports 2x multiplier)](#node-12) | `MOMO VFI` | 5 / 1 | `IMAGE` |
| [RIFE VFI (recommend rife4.25+)](#node-13) | `RIFE VFI` | 10 / 1 | `IMAGE` |
| [Sepconv VFI](#node-14) | `Sepconv VFI` | 4 / 1 | `IMAGE` |
| [STMFNet VFI](#node-15) | `STMFNet VFI` | 5 / 1 | `IMAGE` |
| [KSampler Gradually Adding More Denoise (efficient)](#node-16) | `KSampler Gradually Adding More Denoise (efficient)` | 12 / 1 | `MODEL` · `CONDITIONING` · `LATENT` … |

<a name="node-11"></a>

### Make Interpolation State List

Workflow ID `Make Interpolation State List` · Menu `ComfyUI-Frame-Interpolation/VFI`

![Make Interpolation State List · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frame_indices` | `STRING` | Text |
| Required | `is_skip_list` | `BOOLEAN` | Boolean |
| Output 1 | `INTERPOLATION_STATES` | `INTERPOLATION_STATES` | — |

<a name="node-12"></a>

### MOMO VFI (only supports 2x multiplier)

Workflow ID `MOMO VFI` · Menu `ComfyUI-Frame-Interpolation/VFI`

![MOMO VFI (only supports 2x multiplier) · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `clear_cache_after_n_frames` | `INT` | 1 to 1000 |
| Required | `multiplier` | `INT` | 2 to 2 |
| Required | `num_inference_steps` | `INT` | 2 to 20 |
| Optional | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-13"></a>

### RIFE VFI (recommend rife4.25+)

Workflow ID `RIFE VFI` · Menu `ComfyUI-Frame-Interpolation/VFI`

![RIFE VFI (recommend rife4.25+) · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `clear_cache_after_n_frames` | `INT` | 1 to 1000 |
| Required | `multiplier` | `INT` | Integer |
| Required | `fast_mode` | `BOOLEAN` | Boolean |
| Required | `ensemble` | `BOOLEAN` | Boolean |
| Required | `scale_factor` | `COMBO` | Dropdown |
| Required | `dtype` | `COMBO` | `float32` / `float16` / `bfloat16` |
| Required | `torch_compile` | `BOOLEAN` | Boolean |
| Required | `batch_size` | `INT` | 1 to 64 |
| Optional | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-14"></a>

### Sepconv VFI

Workflow ID `Sepconv VFI` · Menu `ComfyUI-Frame-Interpolation/VFI`

![Sepconv VFI · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `clear_cache_after_n_frames` | `INT` | 1 to 1000 |
| Required | `multiplier` | `INT` | 2 to 1000 |
| Optional | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-15"></a>

### STMFNet VFI

Workflow ID `STMFNet VFI` · Menu `ComfyUI-Frame-Interpolation/VFI`

![STMFNet VFI · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `clear_cache_after_n_frames` | `INT` | 1 to 1000 |
| Required | `multiplier` | `INT` | 2 to 2 |
| Required | `duplicate_first_last_frames` | `BOOLEAN` | Boolean |
| Optional | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-16"></a>

### KSampler Gradually Adding More Denoise (efficient)

Workflow ID `KSampler Gradually Adding More Denoise (efficient)` · Menu `ComfyUI-Frame-Interpolation/others`

![KSampler Gradually Adding More Denoise (efficient) · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 10000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `start_denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `denoise_increment` | `FLOAT` | 0.0 to 1.0 |
| Required | `denoise_increment_steps` | `INT` | 1 to 10000 |
| Optional | `optional_vae` | `VAE` | VAE |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CONDITIONING+` | `CONDITIONING` | Conditioning |
| Output 3 | `CONDITIONING-` | `CONDITIONING` | Conditioning |
| Output 4 | `LATENT` | `LATENT` | Latent samples |
| Output 5 | `VAE` | `VAE` | VAE |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-01.md)
