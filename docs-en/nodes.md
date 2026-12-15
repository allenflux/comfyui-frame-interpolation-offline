# Frame Interpolation · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<a name="group-1"></a>

### ComfyUI-Frame-Interpolation

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [VFI FloatToInt](ports-01.md#node-1) | `VFI FloatToInt` | 1 / 0 | `INT` |

<a name="group-2"></a>

### ComfyUI-Frame-Interpolation/VFI

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [AMT VFI](ports-01.md#node-2) | `AMT VFI` | 4 / 1 | `IMAGE` |
| [ATM VFI (only supports 2x multiplier)](ports-01.md#node-3) | `ATM VFI` | 5 / 1 | `IMAGE` |
| [CAIN VFI](ports-01.md#node-4) | `CAIN VFI` | 4 / 1 | `IMAGE` |
| [FILM VFI](ports-01.md#node-5) | `FILM VFI` | 4 / 1 | `IMAGE` |
| [FLAVR VFI](ports-01.md#node-6) | `FLAVR VFI` | 5 / 1 | `IMAGE` |
| [GMFSS Fortuna VFI](ports-01.md#node-7) | `GMFSS Fortuna VFI` | 4 / 1 | `IMAGE` |
| [IFRNet VFI](ports-01.md#node-8) | `IFRNet VFI` | 5 / 1 | `IMAGE` |
| [IFUnet VFI](ports-01.md#node-9) | `IFUnet VFI` | 6 / 1 | `IMAGE` |
| [M2M VFI](ports-01.md#node-10) | `M2M VFI` | 4 / 1 | `IMAGE` |
| [Make Interpolation State List](ports-02.md#node-11) | `Make Interpolation State List` | 2 / 0 | `INTERPOLATION_STATES` |
| [MOMO VFI (only supports 2x multiplier)](ports-02.md#node-12) | `MOMO VFI` | 5 / 1 | `IMAGE` |
| [RIFE VFI (recommend rife4.25+)](ports-02.md#node-13) | `RIFE VFI` | 10 / 1 | `IMAGE` |
| [Sepconv VFI](ports-02.md#node-14) | `Sepconv VFI` | 4 / 1 | `IMAGE` |
| [STMFNet VFI](ports-02.md#node-15) | `STMFNet VFI` | 5 / 1 | `IMAGE` |

<a name="group-3"></a>

### ComfyUI-Frame-Interpolation/others

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [KSampler Gradually Adding More Denoise (efficient)](ports-02.md#node-16) | `KSampler Gradually Adding More Denoise (efficient)` | 12 / 1 | `MODEL` · `CONDITIONING` · `LATENT` … |
