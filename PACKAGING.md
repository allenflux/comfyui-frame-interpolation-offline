# comfyui-frame-interpolation-offline 1.0.16

基于 1.0.15 版本的离线包，源包 SHA-256 为 `186ef17d40df622b95287ca284c10603a5a5d28fa7758b515da74a1cdbaf3a06`。保留节点 ID、工作流参数、依赖与许可证。使用 Linux x86_64、CPython 3.12 和 ComfyUI 0.48.1，安装选项 `--mode local --no-deps --exit-on-fail`。

## 内存预检

按类型提升和输出缓冲区宽度估算 cat 和 stack，按填充值推断 full 的默认类型。repeat_interleave 按实际重复总量和每项元素数计算。沿用原来 64 MiB 的预检门槛和 ComfyUI 的内存检查接口。预检针对输出张量，不涵盖所有算子的内部临时空间。

补丁在 2.5 GiB 无网络 CPU 容器通过类型、输出尺寸、拒绝与恢复回归。每个适用模块覆盖 9 个生产阈值边界，超预算场景用拦截后端验证。GPU 异步路径只做接口检查。最终 ZIP 的 SHA-256、单包断网启动、注册核验与签名状态见按版本配套的外部发布记录。未单独承诺所有业务模型推理均通过。

## 上一版打包记录

# Packaging & Hardening Summary — `comfyui-frame-interpolation-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-frame-interpolation-offline` |
| Version | `1.0.12` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/Fannovel16/ComfyUI-Frame-Interpolation` (`unknown`) |
| Python Files Modified | `8` / `66` |
| OOM Preflight Call Sites Guarded | `10` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `0` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `0` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `2` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |


## Registry 候选版 1.0.13

采集版 1.0.12 的 SHA-256 为 `f520b9b18551e53d79808586bb842a8b3c00b8e28f63b4f154fdd1cbc523e9f8`。用对应的断网 ComfyUI 0.46.0 运行结果生成 `comfy-nodes.json`。保留现有节点标识与源码，候选版只更新清单、版本和本条记录。候选包完整的工作流、内存和 Registry 发布验收尚待核对。


## Dev Registry 候选版 1.0.14

发布者调整为 `allenflux`。运行时代码、资源、包内节点清单和许可证与上一候选版相同。本候选版继续等待代表性工作流验收和签名发布。

## Registry 1.0.15

按需读取部署机模型。默认使用节点 config.yaml 的 ckpts_path，可用 COMFYUI_VFI_CHECKPOINTS 指向现有根目录，保留各模型类型子目录。普通 checkpoint 强制张量模式。FILM 的 film_net_fp32.pt 使用部署方独立设置的 COMFYUI_VFI_FILM_SHA256 核对后加载。模型留在部署机。

## Security Hardening (1.0.17, 2026-12-26)

- Added `timeout=(5, 30)` to `vfi_models/eisai/eisai_arch.py:flownet2` HTTP request.
