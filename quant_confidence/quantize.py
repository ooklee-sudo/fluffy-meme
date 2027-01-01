"""Load a model at a given precision.

bf16  reference
int8  bitsandbytes LLM.int8()
nf4   bitsandbytes 4-bit NF4
rtnK  simulated K-bit round-to-nearest (K = 2..8), asymmetric, groups of 128
      input weights. Weights are rounded but stored as bf16, so this measures
      the effect of low precision on outputs, not memory or speed.

The output head and the embeddings are never quantized. The head runs in
float32: bf16 logits near 20 are spaced 0.125 apart, which would make the
confidence values coarse and tied.
"""
import re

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
    if cond in ("bf16", "int8", "nf4"):
        return cond, None
    m = re.fullmatch(r"rtn([2-8])", cond)
    if not m:
        raise ValueError(f"unknown condition {cond!r}: use bf16, int8, nf4 or rtn2..rtn8")
    return "rtn", int(m.group(1))


def float32_head(model):
    head = model.get_output_embeddings()
    # A new Parameter, so tied input embeddings keep their dtype.
    head.weight = nn.Parameter(head.weight.detach().float(), requires_grad=False)
    if head.bias is not None:
        head.bias = nn.Parameter(head.bias.detach().float(), requires_grad=False)
    head.register_forward_pre_hook(lambda _, args: (args[0].float(),))


def load_model(name, cond, device, revision=None):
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
    float32_head(model)
    return model
