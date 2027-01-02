"""Load a model at a given precision.

bf16  reference
int8  bitsandbytes LLM.int8()
nf4   bitsandbytes 4-bit NF4
gptq4 GPTQ, symmetric, groups of 128 (llm-compressor)
awq4  AWQ, asymmetric, groups of 128 (llm-compressor)
      Both are calibrated on 128 English C4 documents of up to 2048 tokens, the
      common default. The rounded weights are then stored as bf16: outputs are
      those of the quantized model, memory and speed are not.
rtnK  simulated K-bit round-to-nearest (K = 2..8), asymmetric, groups of 128
      input weights. Weights are rounded but stored as bf16, so this measures
      the effect of low precision on outputs, not memory or speed.

The output head and the embeddings are never quantized. The head runs in
float32: bf16 logits near 20 are spaced 0.125 apart, which would make the
confidence values coarse and tied.
"""
import gc
import gzip
import json
import re
from pathlib import Path

import torch
from torch import nn


@torch.no_grad()
def rtn(weight, bits, group=128):
    """Round-to-nearest quantize-dequantize along the input dimension."""
    levels = 2 ** bits - 1
    out = []
    for g in weight.float().split(group, dim=1):
        lo = g.amin(1, keepdim=True).clamp(max=0)
        hi = g.amax(1, keepdim=True).clamp(min=0)
        scale = ((hi - lo) / levels).clamp(min=1e-10)
        zero = (-lo / scale).round()
        q = ((g / scale).round() + zero).clamp(0, levels)
        out.append((q - zero) * scale)
    return torch.cat(out, 1).to(weight.dtype)


def parse_condition(cond):
    if cond in ("bf16", "int8", "nf4", "gptq4", "awq4"):
        return cond, None
    m = re.fullmatch(r"rtn([2-8])", cond)
    if not m:
        raise ValueError(f"unknown condition {cond!r}: use bf16, int8, nf4, gptq4, awq4 or rtn2..rtn8")
    return "rtn", int(m.group(1))


def float32_head(model):
    head = model.get_output_embeddings()
    # A new Parameter, so tied input embeddings keep their dtype.
    head.weight = nn.Parameter(head.weight.detach().float(), requires_grad=False)
    if head.bias is not None:
        head.bias = nn.Parameter(head.bias.detach().float(), requires_grad=False)
    head.register_forward_pre_hook(lambda _, args: (args[0].float(),))


def c4_texts(n):
    from huggingface_hub import hf_hub_download
    path = hf_hub_download("allenai/c4", "en/c4-validation.00000-of-00008.json.gz", repo_type="dataset",
                           revision="1588ec454efa1a09f29cd18ddd04fe05fc8653a2")
    texts = []
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for line in f:
            text = json.loads(line)["text"]
            if len(text) > 4000:  # long enough to fill a good part of the window
                texts.append(text)
            if len(texts) == n:
                break
    return texts


@torch.no_grad()
def bake(model):
    """Replace weights by their quantize-dequantize values and drop the hooks."""
    from compressed_tensors.compressors import decompress_module
    from compressed_tensors.quantization import disable_quantization
    from compressed_tensors.quantization.lifecycle.forward import fake_quantize
    done = 0
    for m in model.modules():
        scheme = getattr(m, "quantization_scheme", None)
        if scheme is None or scheme.weights is None:
            continue
        if "weight" not in m._parameters:  # the library already packed it into integers
            decompress_module(m, leave_decompressed=False)
        else:
            m.weight.data = fake_quantize(m.weight, m.weight_scale, getattr(m, "weight_zero_point", None),
                                          scheme.weights)
            disable_quantization(m)
        m.weight.data = m.weight.data.to(torch.bfloat16)
        done += 1
    if not done:
        raise RuntimeError("nothing was quantized")
    return done


def compress(model, tok, kind, samples=128, length=2048):
    from datasets import Dataset
    from llmcompressor import oneshot
    from llmcompressor.modifiers.gptq import GPTQModifier
    from llmcompressor.modifiers.quantization import QuantizationModifier
    from llmcompressor.modifiers.transform.awq import AWQModifier
    ignore = ["lm_head", "re:.*vision.*", "re:.*multi_modal.*"]
    if kind == "gptq4":
        recipe = [GPTQModifier(targets=["Linear"], scheme="W4A16", ignore=ignore)]
    else:
        recipe = [AWQModifier(), QuantizationModifier(targets=["Linear"], scheme="W4A16_ASYM", ignore=ignore)]
    ids = [tok(t, truncation=True, max_length=length).input_ids for t in c4_texts(samples)]
    ds = Dataset.from_dict({"input_ids": ids, "attention_mask": [[1] * len(i) for i in ids]})
    # Phi's rotary embedding swaps in other frequencies beyond 4096 tokens, and the
    # tracer breaks that swap. Calibration texts are shorter, so switch it off here.
    for m in model.modules():
        if getattr(m, "rope_type", None) == "longrope":
            assert length <= m.config.rope_parameters["original_max_position_embeddings"]
            m.inv_freq.copy_(m.original_inv_freq)
            m.rope_type = "longrope-short"
    oneshot(model=model, dataset=ds, recipe=recipe, max_seq_length=length,
            num_calibration_samples=samples, shuffle_calibration_samples=False)
    print(f"  {kind}: {bake(model)} layers", flush=True)


def load_model(name, cond, device, revision=None, cache=None):
    from transformers import AutoModelForCausalLM, BitsAndBytesConfig
    kind, bits = parse_condition(cond)
    kwargs = dict(dtype=torch.bfloat16, revision=revision, device_map={"": device},
                  attn_implementation="sdpa")
    if kind in ("int8", "nf4"):
        kwargs["quantization_config"] = (
            BitsAndBytesConfig(load_in_8bit=True) if kind == "int8" else
            BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                               bnb_4bit_compute_dtype=torch.bfloat16))
    model = AutoModelForCausalLM.from_pretrained(name, **kwargs).eval()
    if kind == "rtn":
        head = model.get_output_embeddings()
        for m in model.modules():
            if isinstance(m, nn.Linear) and m is not head:
                m.weight.data = rtn(m.weight.data, bits)
    if kind in ("gptq4", "awq4"):
        # Kept on disk so that a restarted run continues with identical weights.
        saved = Path(cache or "cache") / f"{name.replace('/', '__')}@{kind}.pt"
        if not saved.exists():
            from transformers import AutoTokenizer
            compress(model, AutoTokenizer.from_pretrained(name, revision=revision), kind)
            saved.parent.mkdir(parents=True, exist_ok=True)
            tmp = saved.with_suffix(".tmp")
            torch.save({k: m.weight.data for k, m in model.named_modules()
                        if getattr(m, "weight", None) is not None}, tmp)
            tmp.replace(saved)
        weights = torch.load(saved, map_location=device)
        # Reload cleanly so no compression hooks are left behind.
        del model
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
        model = AutoModelForCausalLM.from_pretrained(name, **kwargs).eval()
        for k, m in model.named_modules():
            if k in weights:
                m.weight.data = weights[k].to(m.weight.dtype)
    float32_head(model)
    return model
