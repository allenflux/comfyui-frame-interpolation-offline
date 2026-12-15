# Frame Interpolation

[简体中文](README.md) · English

## About

Generate intermediate frames with RIFE, FILM or AMT for smoother playback or slow motion.

**Features**

- Interpolate frames with RIFE, FILM, AMT and other models
- Set the RIFE interpolation multiplier and batch size
- Set how often to clear the frame cache

<details>
<summary>Supported options for common parameters</summary>

- [RIFE VFI (recommend rife4.25+)](docs-en/ports-02.md#node-13) · `dtype`  
  `float32` · `float16` · `bfloat16`

</details>

<a name="catalog"></a>

[Browse all 16 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Create slow motion with frame interpolation</summary>

1. Prepare consecutive frames.
2. Select RIFE interpolation.
3. Generate intermediate frames.
4. Export at the original frame rate.

Nodes · [RIFE VFI (recommend rife4.25+)](docs-en/ports-02.md#node-13)

![Create slow motion with frame interpolation (Chinese diagram)](docs-cn/art/workflow.svg)

![RIFE VFI (recommend rife4.25+) wiring diagram](docs-cn/art/node-013.svg)

</details>

<details>
<summary>Frame count conversion</summary>

The workflow converts `7.875` to an integer frame count.

Example node · [VFI FloatToInt](docs-en/ports-01.md#node-1)

![Frame count conversion](docs-cn/art/node-001.svg)

</details>

<details>
<summary>Interpolate frames with GMFSS and export a GIF</summary>

![Interpolate frames with GMFSS and export a GIF](example.png)

</details>

## ComfyUI workflow

[Frame count conversion · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/034-frame-count-conversion.json)

The preview should contain `7`.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-frame-interpolation-offline@1.0.16 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `RIFE VFI (recommend rife4.25+)`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
