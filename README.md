# Frame Interpolation

简体中文 · [English](README.en.md)

## 简介

在相邻视频帧之间生成中间帧，提供 RIFE、FILM、AMT 等插帧算法。

**主要功能**

- 提供 RIFE、FILM 和 AMT 等插帧算法
- RIFE 支持自定义插帧倍数和批量大小
- 可指定缓存清理的帧间隔

<details>
<summary>常用参数的可选值</summary>

- [RIFE VFI (recommend rife4.25+)](docs-cn/ports-02.md#node-13) · `dtype`  
  `float32` · `float16` · `bfloat16`

</details>

<a name="catalog"></a>

[查看全部 16 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>用插帧制作慢动作视频</summary>

在相邻画面之间生成过渡帧。沿用原帧率导出可以制作慢动作，按插帧倍数相应提高输出帧率则可以保持接近原片的时长。

相关节点　[RIFE VFI (recommend rife4.25+)](docs-cn/ports-02.md#node-13)

![用插帧制作慢动作视频](docs-cn/art/workflow.svg)

![RIFE VFI (recommend rife4.25+) 接线图](docs-cn/art/node-013.svg)

</details>

<details>
<summary>浮点帧数转整数</summary>

将浮点值 `7.875` 转换为整数帧数。

示例节点　[VFI FloatToInt](docs-cn/ports-01.md#node-1)

![浮点帧数转整数](docs-cn/art/node-001.svg)

</details>

<details>
<summary>用 GMFSS 补帧并导出 GIF</summary>

![用 GMFSS 补帧并导出 GIF](example.png)

</details>

## ComfyUI 工作流

[浮点帧数转整数 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/034-frame-count-conversion.json)

预览文本应包含 `7`。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-frame-interpolation-offline@1.0.16 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `RIFE VFI (recommend rife4.25+)`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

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
