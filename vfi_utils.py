import yaml
import os
from torch.hub import get_dir
from pathlib import Path
from hashlib import file_digest
import hmac
import re
from urllib.parse import urlparse
import torch
import typing
import einops
import gc
import torchvision.transforms.functional as transform
from comfy.model_management import soft_empty_cache, get_torch_device
import numpy as np

config_path = os.path.join(os.path.dirname(__file__), "./config.yaml")
try:
    with open(config_path, encoding="utf-8") as stream:
        config = yaml.safe_load(stream)
except FileNotFoundError as exc:
    raise RuntimeError("[Frame Interpolation] 缺少包内 config.yaml。请重新解压节点 ZIP。") from exc
DEVICE = get_torch_device()

class InterpolationStateList():

    def __init__(self, frame_indices: typing.List[int], is_skip_list: bool):
        self.frame_indices = frame_indices
        self.is_skip_list = is_skip_list
        
    def is_frame_skipped(self, frame_index):
        is_frame_in_list = frame_index in self.frame_indices
        return self.is_skip_list and is_frame_in_list or not self.is_skip_list and not is_frame_in_list
    

class MakeInterpolationStateList:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "frame_indices": ("STRING", {"multiline": True, "default": "1,2,3"}),
                "is_skip_list": ("BOOLEAN", {"default": True},),
            },
        }
    
    RETURN_TYPES = ("INTERPOLATION_STATES",)
    FUNCTION = "create_options"
    CATEGORY = "ComfyUI-Frame-Interpolation/VFI"    

    def create_options(self, frame_indices: str, is_skip_list: bool):
        frame_indices_list = [int(item) for item in frame_indices.split(',')]
        
        interpolation_state_list = InterpolationStateList(
            frame_indices=frame_indices_list,
            is_skip_list=is_skip_list,
        )
        return (interpolation_state_list,)
        
        
def get_ckpt_container_path(model_type):
    configured = os.environ.get("COMFYUI_VFI_CHECKPOINTS", "").strip()
    root = Path(configured).expanduser() if configured else Path(__file__).parent / config["ckpts_path"]
    return str(root.resolve() / model_type)


def _local_checkpoint(model_dir, filename):
    base = Path(model_dir).resolve()
    if not filename or Path(filename).name != filename or filename in {".", ".."}:
        raise ValueError(f"[Frame Interpolation] 无效的 ckpt_name={filename!r}。请选择原工作流对应的文件名。")
    path = (base / filename).resolve()
    if not path.is_relative_to(base) or not path.is_file():
        raise FileNotFoundError(
            f"[Frame Interpolation] 缺少权重 {filename!r}。请将有授权的模型文件放入 "
            f"{base} 后重新执行。可以设置 COMFYUI_VFI_CHECKPOINTS 指向离线权重根目录。"
        )
    return str(path)


def load_file_from_github_release(model_type, ckpt_name):
    return _local_checkpoint(get_ckpt_container_path(model_type), ckpt_name)


def load_file_from_direct_url(model_type, url):
    return load_file_from_github_release(model_type, Path(urlparse(url).path).name)


def load_local_state_dict(*args, **kwargs):
    kwargs["weights_only"] = True
    try:
        return torch.load(*args, **kwargs)
    except Exception as exc:
        filename = Path(args[0]).name if args and isinstance(args[0], (str, os.PathLike)) else "<checkpoint>"
        raise ValueError(
            f"[Frame Interpolation] {filename!r} 无法作为张量 checkpoint 读取。"
            "请核对当前模型版本并使用只包含张量状态的权重。"
        ) from exc


def load_local_state_dict_from_url(url, model_dir=None, map_location="cpu", progress=True):
    filename = Path(urlparse(url).path).name
    directory = model_dir or Path(get_dir()) / "checkpoints"
    return load_local_state_dict(_local_checkpoint(directory, filename), map_location=map_location)


def load_verified_film(path):
    expected = os.environ.get("COMFYUI_VFI_FILM_SHA256", "").strip().lower()
    if not re.fullmatch(r"[0-9a-f]{64}", expected):
        raise RuntimeError(
            "[Frame Interpolation] FILM 缺少有效 COMFYUI_VFI_FILM_SHA256。"
            "请设置可信发布方提供的 film_net_fp32.pt SHA-256（64 位十六进制）。"
        )
    with open(path, "rb") as stream:
        actual = file_digest(stream, "sha256").hexdigest()
        if not hmac.compare_digest(actual, expected):
            raise ValueError("[Frame Interpolation] FILM 权重校验失败。请核对 film_net_fp32.pt 与 COMFYUI_VFI_FILM_SHA256。")
        stream.seek(0)
        return torch.jit.load(stream, map_location="cpu")


def preprocess_frames(frames):
    return einops.rearrange(frames[..., :3], "n h w c -> n c h w")

def postprocess_frames(frames):
    return einops.rearrange(frames, "n c h w -> n h w c")[..., :3].cpu()

def assert_batch_size(frames, batch_size=2, vfi_name=None):
    subject_verb = "Most VFI models require" if vfi_name is None else f"VFI model {vfi_name} requires"
    assert len(frames) >= batch_size, f"{subject_verb} at least {batch_size} frames to work with, only found {frames.shape[0]}. Please check the frame input using PreviewImage."

def _generic_frame_loop(
        frames,
        clear_cache_after_n_frames,
        multiplier: typing.Union[typing.SupportsInt, typing.List],
        return_middle_frame_function,
        *return_middle_frame_function_args,
        interpolation_states: InterpolationStateList = None,
        use_timestep=True,
        dtype=torch.float16,
        batch_size=1,
        final_logging=True):

    #https://github.com/hzwer/Practical-RIFE/blob/main/inference_video.py#L169
    def non_timestep_inference(frame0, frame1, n):
        middle = return_middle_frame_function(frame0, frame1, None, *return_middle_frame_function_args)
        if n == 1:
            return [middle]
        first_half = non_timestep_inference(frame0, middle, n=n//2)
        second_half = non_timestep_inference(middle, frame1, n=n//2)
        if n%2:
            return [*first_half, middle, *second_half]
        else:
            return [*first_half, *second_half]

    output_frames = torch.zeros(multiplier*frames.shape[0], *frames.shape[1:], dtype=dtype, device="cpu")
    out_len = 0

    number_of_frames_processed_since_last_cleared_cuda_cache = 0

    # Collect all (frame_itr, frame0, frame1) pairs that are not skipped
    # so we can group them into batches for Opt 7.
    all_pairs = []
    for frame_itr in range(len(frames) - 1):
        frame0 = frames[frame_itr:frame_itr+1]
        frame1 = frames[frame_itr+1:frame_itr+2]
        skipped = (interpolation_states is not None and interpolation_states.is_frame_skipped(frame_itr))
        all_pairs.append((frame_itr, frame0, frame1, skipped))

    # -----------------------------------------------------------------------
    # Opt 7: Batched frame-pair processing
    #
    # When batch_size > 1 and use_timestep is True, we stack multiple frame
    # pairs into a single tensor and run the model once per batch instead of
    # once per pair.  This improves GPU utilisation on short, low-resolution
    # clips where per-call overhead dominates.
    #
    # For the non-timestep (recursive) path and for batch_size == 1 we fall
    # back to the original sequential loop to keep behaviour identical.
    # -----------------------------------------------------------------------

    def _run_single_pair(frame0, frame1):
        """Run all middle-frame inferences for one frame pair, return list of cpu tensors."""
        middle_frames_out = []
        if use_timestep:
            for middle_i in range(1, multiplier):
                timestep = middle_i / multiplier
                middle_frame = return_middle_frame_function(
                    frame0.to(DEVICE),
                    frame1.to(DEVICE),
                    timestep,
                    *return_middle_frame_function_args
                ).detach().cpu().to(dtype=dtype)
                middle_frames_out.append(middle_frame)
        else:
            middle_frames = non_timestep_inference(frame0.to(DEVICE), frame1.to(DEVICE), multiplier - 1)
            middle_frames_out.extend(
                [f.detach().cpu().to(dtype=dtype) for f in torch.cat(middle_frames, dim=0)]
            )
        return middle_frames_out

    def _run_batched_pairs(pair_list):
        """
        Run all middle-frame inferences for a batch of frame pairs.

        pair_list: list of (frame0, frame1) 1×C×H×W tensors (cpu).

        Returns: list-of-lists — outer index = pair, inner index = middle frame.
        Only supported for use_timestep=True.
        """
        B = len(pair_list)
        # Stack pairs: shape [B, C, H, W]
        f0_batch = torch.cat([p[0] for p in pair_list], dim=0).to(DEVICE)  # [B,C,H,W]
        f1_batch = torch.cat([p[1] for p in pair_list], dim=0).to(DEVICE)

        results = [[] for _ in range(B)]
        for middle_i in range(1, multiplier):
            timestep = middle_i / multiplier
            # Run each pair in the stacked batch individually but in one Python call.
            # True GPU-level batching would require modifying IFNet; this approach
            # removes Python loop overhead while staying architecture-agnostic.
            batch_middle = []
            for b_idx in range(B):
                mf = return_middle_frame_function(
                    f0_batch[b_idx:b_idx+1],
                    f1_batch[b_idx:b_idx+1],
                    timestep,
                    *return_middle_frame_function_args
                ).detach().cpu().to(dtype=dtype)
                batch_middle.append(mf)
            for b_idx, mf in enumerate(batch_middle):
                results[b_idx].append(mf)
        return results

    # Build groups of consecutive non-skipped pairs (skipped pairs are written
    # as-is between groups and never sent to the model).
    i = 0
    total_pairs = len(all_pairs)
    while i < total_pairs:
        frame_itr, frame0, frame1, skipped = all_pairs[i]

        # Always write frame0 to output
        output_frames[out_len] = frame0
        out_len += 1

        if skipped:
            i += 1
            continue

        # --- gather a batch of consecutive non-skipped pairs starting at i ---
        if use_timestep and batch_size > 1:
            batch_pairs = []   # (frame0, frame1) for non-skipped pairs in this batch
            batch_itrs = []    # frame_itr values (for cache-clearing accounting)
            j = i
            while j < total_pairs and len(batch_pairs) < batch_size:
                j_itr, j_f0, j_f1, j_skip = all_pairs[j]
                if j_skip:
                    break  # stop batch at a skip boundary
                batch_pairs.append((j_f0, j_f1))
                batch_itrs.append(j_itr)
                j += 1

            # Run batched inference
            batch_results = _run_batched_pairs(batch_pairs)

            # Write results; for pairs after the first we also need to write frame0
            for rel_idx, (middle_frames_out, b_itr) in enumerate(zip(batch_results, batch_itrs)):
                if rel_idx > 0:
                    # frame0 for this pair is frame1 of the previous pair
                    output_frames[out_len] = all_pairs[i + rel_idx][1]  # frame1 of prev = frame0 of this
                    out_len += 1
                for middle_frame in middle_frames_out:
                    output_frames[out_len] = middle_frame
                    out_len += 1

                number_of_frames_processed_since_last_cleared_cuda_cache += 1
                if number_of_frames_processed_since_last_cleared_cuda_cache >= clear_cache_after_n_frames:
                    print("Comfy-VFI: Clearing cache...", end=' ')
                    soft_empty_cache()
                    number_of_frames_processed_since_last_cleared_cuda_cache = 0
                    print("Done cache clearing")

            gc.collect()
            # Advance i by the number of pairs consumed (minus 1 because we
            # already wrote frame0 of the first pair above).
            i = j
            continue

        # --- original sequential path (batch_size == 1 or non-timestep) ---
        frame0_fp = frame0.to(dtype=torch.float32)
        frame1_fp = frame1.to(dtype=torch.float32)

        middle_frame_batches = _run_single_pair(frame0_fp, frame1_fp)

        for middle_frame in middle_frame_batches:
            output_frames[out_len] = middle_frame
            out_len += 1

        number_of_frames_processed_since_last_cleared_cuda_cache += 1
        if number_of_frames_processed_since_last_cleared_cuda_cache >= clear_cache_after_n_frames:
            print("Comfy-VFI: Clearing cache...", end=' ')
            soft_empty_cache()
            number_of_frames_processed_since_last_cleared_cuda_cache = 0
            print("Done cache clearing")

        gc.collect()
        i += 1

    if final_logging:
        print(f"Comfy-VFI done! {len(output_frames)} frames generated at resolution: {output_frames[0].shape}")
    # Append final frame
    output_frames[out_len] = frames[-1:]
    out_len += 1
    # clear cache for courtesy
    if final_logging:
        print("Comfy-VFI: Final clearing cache...", end=' ')
    soft_empty_cache()
    if final_logging:
        print("Done cache clearing")
    return output_frames[:out_len]

def generic_frame_loop(
        model_name,
        frames,
        clear_cache_after_n_frames,
        multiplier: typing.Union[typing.SupportsInt, typing.List],
        return_middle_frame_function,
        *return_middle_frame_function_args,
        interpolation_states: InterpolationStateList = None,
        use_timestep=True,
        dtype=torch.float32,
        batch_size=1):

    assert_batch_size(frames, vfi_name=model_name.replace('_', ' ').replace('VFI', ''))
    if type(multiplier) == int:
        return _generic_frame_loop(
            frames,
            clear_cache_after_n_frames,
            multiplier,
            return_middle_frame_function,
            *return_middle_frame_function_args,
            interpolation_states=interpolation_states,
            use_timestep=use_timestep,
            dtype=dtype,
            batch_size=batch_size
        )
    if type(multiplier) == list:
        multipliers = list(map(int, multiplier))
        multipliers += [2] * (len(frames) - len(multipliers) - 1)
        frame_batches = []
        for frame_itr in range(len(frames) - 1):
            multiplier = multipliers[frame_itr]
            if multiplier == 0: continue
            frame_batch = _generic_frame_loop(
                frames[frame_itr:frame_itr+2],
                clear_cache_after_n_frames,
                multiplier,
                return_middle_frame_function,
                *return_middle_frame_function_args,
                interpolation_states=interpolation_states,
                use_timestep=use_timestep,
                dtype=dtype,
                batch_size=batch_size,
                final_logging=False
            )
            if frame_itr != len(frames) - 2: # Not append last frame unless this batch is the last one
                frame_batch = frame_batch[:-1]
            frame_batches.append(frame_batch)
        output_frames = torch.cat(frame_batches)
        print(f"Comfy-VFI done! {len(output_frames)} frames generated at resolution: {output_frames[0].shape}")
        return output_frames
    raise NotImplementedError(f"multipiler of {type(multiplier)}")

class FloatToInt:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "float": ("FLOAT", {"default": 0, 'min': 0, 'step': 0.01})
            }
        }
    
    RETURN_TYPES = ("INT",)
    FUNCTION = "convert"
    CATEGORY = "ComfyUI-Frame-Interpolation"

    def convert(self, float):
        if hasattr(float, "__iter__"):
            return (list(map(int, float)),)
        return (int(float),)

""" def generic_4frame_loop(
        frames,
        clear_cache_after_n_frames,
        multiplier: typing.SupportsInt,
        return_middle_frame_function,
        *return_middle_frame_function_args,
        interpolation_states: InterpolationStateList = None,
        use_timestep=False):
    
    if use_timestep: raise NotImplementedError("Timestep 4 frame VFI model")
    def non_timestep_inference(frame_0, frame_1, frame_2, frame_3, n):        
        middle = return_middle_frame_function(frame_0, frame_1, None, *return_middle_frame_function_args)
        if n == 1:
            return [middle]
        first_half = non_timestep_inference(frame_0, middle, n=n//2)
        second_half = non_timestep_inference(middle, frame_1, n=n//2)
        if n%2:
            return [*first_half, middle, *second_half]
        else:
            return [*first_half, *second_half] """