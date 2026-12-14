# ComfyUI-Frame-Interpolation · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `VFI FloatToInt`　·　菜单 `ComfyUI-Frame-Interpolation`

```mermaid
flowchart LR
    N["VFI FloatToInt"]
    A["float · FLOAT"] -->|必填| N
    N -->|输出| Z["INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `float` | `FLOAT` | 浮点数 |
| 输出 1 | `INT` | `INT` | 整数 |

<a name="node-2"></a>

### AMT VFI

工作流标识 `AMT VFI`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

```mermaid
flowchart LR
    N["AMT VFI"]
    A["ckpt_name · COMBO<br/>frames · IMAGE<br/>clear_cache_after_n_frames · INT<br/>multiplier · INT"] -->|必填| N
    B["optional_interpolation_states · INTERPOLATION_STATES"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `clear_cache_after_n_frames` | `INT` | 1 ～ 100 |
| 必填 | `multiplier` | `INT` | 2 ～ 1000 |
| 可选 | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-3"></a>

### ATM VFI (only supports 2x multiplier)

工作流标识 `ATM VFI`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

```mermaid
flowchart LR
    N["ATM VFI (only supports 2x multiplier)"]
    A["ckpt_name · COMBO<br/>frames · IMAGE<br/>clear_cache_after_n_frames · INT<br/>multiplier · INT<br/>另有 1 项"] -->|必填| N
    B["optional_interpolation_states · INTERPOLATION_STATES"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `clear_cache_after_n_frames` | `INT` | 1 ～ 1000 |
| 必填 | `multiplier` | `INT` | 2 ～ 2 |
| 必填 | `global_motion` | `COMBO` | 下拉选项 |
| 可选 | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-4"></a>

### CAIN VFI

工作流标识 `CAIN VFI`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

```mermaid
flowchart LR
    N["CAIN VFI"]
    A["ckpt_name · COMBO<br/>frames · IMAGE<br/>clear_cache_after_n_frames · INT<br/>multiplier · INT"] -->|必填| N
    B["optional_interpolation_states · INTERPOLATION_STATES"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `clear_cache_after_n_frames` | `INT` | 1 ～ 1000 |
| 必填 | `multiplier` | `INT` | 2 ～ 1000 |
| 可选 | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-5"></a>

### FILM VFI

工作流标识 `FILM VFI`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

```mermaid
flowchart LR
    N["FILM VFI"]
    A["ckpt_name · COMBO<br/>frames · IMAGE<br/>clear_cache_after_n_frames · INT<br/>multiplier · INT"] -->|必填| N
    B["optional_interpolation_states · INTERPOLATION_STATES"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `clear_cache_after_n_frames` | `INT` | 1 ～ 1000 |
| 必填 | `multiplier` | `INT` | 2 ～ 1000 |
| 可选 | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-6"></a>

### FLAVR VFI

工作流标识 `FLAVR VFI`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

```mermaid
flowchart LR
    N["FLAVR VFI"]
    A["ckpt_name · COMBO<br/>frames · IMAGE<br/>clear_cache_after_n_frames · INT<br/>multiplier · INT<br/>另有 1 项"] -->|必填| N
    B["optional_interpolation_states · INTERPOLATION_STATES"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `clear_cache_after_n_frames` | `INT` | 1 ～ 1000 |
| 必填 | `multiplier` | `INT` | 2 ～ 2 |
| 必填 | `duplicate_first_last_frames` | `BOOLEAN` | 布尔值 |
| 可选 | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-7"></a>

### GMFSS Fortuna VFI

工作流标识 `GMFSS Fortuna VFI`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

```mermaid
flowchart LR
    N["GMFSS Fortuna VFI"]
    A["ckpt_name · COMBO<br/>frames · IMAGE<br/>clear_cache_after_n_frames · INT<br/>multiplier · INT"] -->|必填| N
    B["optional_interpolation_states · INTERPOLATION_STATES"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `clear_cache_after_n_frames` | `INT` | 1 ～ 1000 |
| 必填 | `multiplier` | `INT` | 2 ～ 1000 |
| 可选 | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-8"></a>

### IFRNet VFI

工作流标识 `IFRNet VFI`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

```mermaid
flowchart LR
    N["IFRNet VFI"]
    A["ckpt_name · COMBO<br/>frames · IMAGE<br/>clear_cache_after_n_frames · INT<br/>multiplier · INT<br/>另有 1 项"] -->|必填| N
    B["optional_interpolation_states · INTERPOLATION_STATES"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `clear_cache_after_n_frames` | `INT` | 1 ～ 1000 |
| 必填 | `multiplier` | `INT` | 2 ～ 1000 |
| 必填 | `scale_factor` | `COMBO` | 下拉选项 |
| 可选 | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-9"></a>

### IFUnet VFI

工作流标识 `IFUnet VFI`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

```mermaid
flowchart LR
    N["IFUnet VFI"]
    A["ckpt_name · COMBO<br/>frames · IMAGE<br/>clear_cache_after_n_frames · INT<br/>multiplier · INT<br/>另有 2 项"] -->|必填| N
    B["optional_interpolation_states · INTERPOLATION_STATES"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `clear_cache_after_n_frames` | `INT` | 1 ～ 1000 |
| 必填 | `multiplier` | `INT` | 2 ～ 1000 |
| 必填 | `scale_factor` | `FLOAT` | 0.1 ～ 100 |
| 必填 | `ensemble` | `BOOLEAN` | 布尔值 |
| 可选 | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-10"></a>

### M2M VFI

工作流标识 `M2M VFI`　·　菜单 `ComfyUI-Frame-Interpolation/VFI`

```mermaid
flowchart LR
    N["M2M VFI"]
    A["ckpt_name · COMBO<br/>frames · IMAGE<br/>clear_cache_after_n_frames · INT<br/>multiplier · INT"] -->|必填| N
    B["optional_interpolation_states · INTERPOLATION_STATES"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `IMAGE` | 图像批次 |
| 必填 | `clear_cache_after_n_frames` | `INT` | 1 ～ 1000 |
| 必填 | `multiplier` | `INT` | 2 ～ 1000 |
| 可选 | `optional_interpolation_states` | `INTERPOLATION_STATES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
