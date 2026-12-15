# Frame Interpolation · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [VFI FloatToInt](#node-1) | `VFI FloatToInt` | 1 / 0 | `INT` |
| [AMT VFI](#node-2) | `AMT VFI` | 4 / 1 | `IMAGE` |
| [ATM VFI (only supports 2x multiplier)](#node-3) | `ATM VFI` | 5 / 1 | `IMAGE` |
| [CAIN VFI](#node-4) | `CAIN VFI` | 4 / 1 | `IMAGE` |
| [FILM VFI](#node-5) | `FILM VFI` | 4 / 1 | `IMAGE` |
| [FLAVR VFI](#node-6) | `FLAVR VFI` | 5 / 1 | `IMAGE` |
| [GMFSS Fortuna VFI](#node-7) | `GMFSS Fortuna VFI` | 4 / 1 | `IMAGE` |
| [IFRNet VFI](#node-8) | `IFRNet VFI` | 5 / 1 | `IMAGE` |
| [IFUnet VFI](#node-9) | `IFUnet VFI` | 6 / 1 | `IMAGE` |
| [M2M VFI](#node-10) | `M2M VFI` | 4 / 1 | `IMAGE` |

<a name="node-1"></a>

### VFI FloatToInt

Workflow ID `VFI FloatToInt` · Menu `ComfyUI-Frame-Interpolation`

![VFI FloatToInt · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `float` | `FLOAT` | Float |
| Output 1 | `INT` | `INT` | Integer |

<a name="node-2"></a>

### AMT VFI

Workflow ID `AMT VFI` · Menu `ComfyUI-Frame-Interpolation/VFI`

![AMT VFI · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `clear_cache_after_n_frames` | `INT` | 1 to 100 |
| Required | `multiplier` | `INT` | 2 to 1000 |
| Optional | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-3"></a>

### ATM VFI (only supports 2x multiplier)

Workflow ID `ATM VFI` · Menu `ComfyUI-Frame-Interpolation/VFI`

![ATM VFI (only supports 2x multiplier) · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `clear_cache_after_n_frames` | `INT` | 1 to 1000 |
| Required | `multiplier` | `INT` | 2 to 2 |
| Required | `global_motion` | `COMBO` | Dropdown |
| Optional | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-4"></a>

### CAIN VFI

Workflow ID `CAIN VFI` · Menu `ComfyUI-Frame-Interpolation/VFI`

![CAIN VFI · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `clear_cache_after_n_frames` | `INT` | 1 to 1000 |
| Required | `multiplier` | `INT` | 2 to 1000 |
| Optional | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-5"></a>

### FILM VFI

Workflow ID `FILM VFI` · Menu `ComfyUI-Frame-Interpolation/VFI`

![FILM VFI · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `clear_cache_after_n_frames` | `INT` | 1 to 1000 |
| Required | `multiplier` | `INT` | 2 to 1000 |
| Optional | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-6"></a>

### FLAVR VFI

Workflow ID `FLAVR VFI` · Menu `ComfyUI-Frame-Interpolation/VFI`

![FLAVR VFI · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `clear_cache_after_n_frames` | `INT` | 1 to 1000 |
| Required | `multiplier` | `INT` | 2 to 2 |
| Required | `duplicate_first_last_frames` | `BOOLEAN` | Boolean |
| Optional | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-7"></a>

### GMFSS Fortuna VFI

Workflow ID `GMFSS Fortuna VFI` · Menu `ComfyUI-Frame-Interpolation/VFI`

![GMFSS Fortuna VFI · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `clear_cache_after_n_frames` | `INT` | 1 to 1000 |
| Required | `multiplier` | `INT` | 2 to 1000 |
| Optional | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-8"></a>

### IFRNet VFI

Workflow ID `IFRNet VFI` · Menu `ComfyUI-Frame-Interpolation/VFI`

![IFRNet VFI · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `clear_cache_after_n_frames` | `INT` | 1 to 1000 |
| Required | `multiplier` | `INT` | 2 to 1000 |
| Required | `scale_factor` | `COMBO` | Dropdown |
| Optional | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-9"></a>

### IFUnet VFI

Workflow ID `IFUnet VFI` · Menu `ComfyUI-Frame-Interpolation/VFI`

![IFUnet VFI · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `clear_cache_after_n_frames` | `INT` | 1 to 1000 |
| Required | `multiplier` | `INT` | 2 to 1000 |
| Required | `scale_factor` | `FLOAT` | 0.1 to 100 |
| Required | `ensemble` | `BOOLEAN` | Boolean |
| Optional | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-10"></a>

### M2M VFI

Workflow ID `M2M VFI` · Menu `ComfyUI-Frame-Interpolation/VFI`

![M2M VFI · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `frames` | `IMAGE` | Image batch |
| Required | `clear_cache_after_n_frames` | `INT` | 1 to 1000 |
| Required | `multiplier` | `INT` | 2 to 1000 |
| Optional | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Next](ports-02.md)
