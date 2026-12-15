# Frame Interpolation · 节点索引

[返回项目首页](../README.md) · [English](../docs-en/nodes.md)

按 ComfyUI 菜单分组。点击节点名查看接线图、参数和输出。导入 API 工作流时请使用 `class_type` 列中的标识。

接线图用实线表示必填输入和输出，虚线表示可选输入。每组最多画出四个端口，完整顺序见图下方的表格。

<a name="group-1"></a>

### ComfyUI-Frame-Interpolation

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [VFI FloatToInt](ports-01.md#node-1) | `VFI FloatToInt` | 1 / 0 | `INT` |

<a name="group-2"></a>

### ComfyUI-Frame-Interpolation/VFI

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [KSampler Gradually Adding More Denoise (efficient)](ports-02.md#node-16) | `KSampler Gradually Adding More Denoise (efficient)` | 12 / 1 | `MODEL` · `CONDITIONING` · `LATENT` … |
