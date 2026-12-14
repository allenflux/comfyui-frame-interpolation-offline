# Frame Interpolation

在相邻视频帧之间生成中间帧，提供 RIFE、FILM、AMT 等插帧算法。导出时提高帧率可保持原片时长，沿用原帧率则可得到慢动作效果。

[节点索引](#catalog)　·　[示例工作流 ↗](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/034-frame-count-conversion.json)　·　[打包说明](PACKAGING.md)　·　[许可协议](LICENSE)　·　[原版说明](#original)

## 使用示例

```mermaid
flowchart LR
    A["准备连续帧"] --> B["选择RIFE插帧"] --> C["生成中间帧"] --> D["按原帧率导出慢动作"]
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style C fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style D fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

## 安装与定位

接口参考版本 **1.0.16**　·　**16** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

在已配置对应 Registry 的 ComfyUI 环境中，使用以下命令安装指定版本。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-frame-interpolation-offline@1.0.16 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **VFI FloatToInt**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。蓝色表示必填项，橙色表示可选项，绿色表示输出。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [VFI FloatToInt](docs-cn/ports-01.md#node-1) | `VFI FloatToInt` | 1 / 0 | `INT` |
| [AMT VFI](docs-cn/ports-01.md#node-2) | `AMT VFI` | 4 / 1 | `IMAGE` |
| [ATM VFI (only supports 2x multiplier)](docs-cn/ports-01.md#node-3) | `ATM VFI` | 5 / 1 | `IMAGE` |
| [CAIN VFI](docs-cn/ports-01.md#node-4) | `CAIN VFI` | 4 / 1 | `IMAGE` |
| [FILM VFI](docs-cn/ports-01.md#node-5) | `FILM VFI` | 4 / 1 | `IMAGE` |
| [FLAVR VFI](docs-cn/ports-01.md#node-6) | `FLAVR VFI` | 5 / 1 | `IMAGE` |
| [GMFSS Fortuna VFI](docs-cn/ports-01.md#node-7) | `GMFSS Fortuna VFI` | 4 / 1 | `IMAGE` |
| [IFRNet VFI](docs-cn/ports-01.md#node-8) | `IFRNet VFI` | 5 / 1 | `IMAGE` |
| [IFUnet VFI](docs-cn/ports-01.md#node-9) | `IFUnet VFI` | 6 / 1 | `IMAGE` |
| [M2M VFI](docs-cn/ports-01.md#node-10) | `M2M VFI` | 4 / 1 | `IMAGE` |
| [Make Interpolation State List](docs-cn/ports-02.md#node-11) | `Make Interpolation State List` | 2 / 0 | `INTERPOLATION_STATES` |
| [MOMO VFI (only supports 2x multiplier)](docs-cn/ports-02.md#node-12) | `MOMO VFI` | 5 / 1 | `IMAGE` |
| [RIFE VFI (recommend rife4.25+)](docs-cn/ports-02.md#node-13) | `RIFE VFI` | 10 / 1 | `IMAGE` |
| [Sepconv VFI](docs-cn/ports-02.md#node-14) | `Sepconv VFI` | 4 / 1 | `IMAGE` |
| [STMFNet VFI](docs-cn/ports-02.md#node-15) | `STMFNet VFI` | 5 / 1 | `IMAGE` |
| [KSampler Gradually Adding More Denoise (efficient)](docs-cn/ports-02.md#node-16) | `KSampler Gradually Adding More Denoise (efficient)` | 12 / 1 | `MODEL` · `CONDITIONING` · `LATENT` … |

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-frame-interpolation-offline

Offline-ready, memory-guarded repackaging of [ComfyUI-Frame-Interpolation](https://github.com/Fannovel16/ComfyUI-Frame-Interpolation) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`10` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `0` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
