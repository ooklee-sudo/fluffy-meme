"""Score every question and save per-item option probabilities.

    python run.py                          # 2 models x {bf16, nf4} x {en, ko}
    python run.py --conditions rtn4 rtn3   # add more conditions later
    python run.py --main                   # main study: every question not used in the pilot

Finished files are skipped, so an interrupted run can simply be restarted.
"""
import argparse
import gc
import json
import time
from pathlib import Path

import pandas as pd
import torch

import data
from quantize import load_model, parse_condition

MODELS = {  # pinned so that a rerun months later uses the same weights
    "Qwen/Qwen3-1.7B": "70d244cc86ccca08cf5af4e1e306ecf908b1ad5e",
    "kakaocorp/kanana-1.5-2.1b-instruct-2505": "7df4bc35ccd610e451809d7106e1c3cf82bfd44c",
}


def option_ids(tok, lang):
    """Token id of each option letter as it appears right after 'Answer:'."""
    stem = f"{data.LABELS[lang][1]}:"
    base = tok(stem, add_special_tokens=False).input_ids
    ids = []
    for o in data.OPTIONS:
        full = tok(f"{stem} {o}", add_special_tokens=False).input_ids
        if full[:-1] != base:
            raise ValueError(f"' {o}' is not a single token after {stem!r} for this tokenizer")
        ids.append(full[-1])
    return ids


def make_batches(lengths, max_tokens, max_batch):
    """Group similar lengths; padded size of a batch stays under max_tokens."""
    batches, cur = [], []
    for i in sorted(range(len(lengths)), key=lambda i: -lengths[i]):
        if cur and (len(cur) == max_batch or lengths[cur[0]] * (len(cur) + 1) > max_tokens):
            batches.append(cur)
            cur = []
        cur.append(i)
    return batches + [cur] if cur else batches


@torch.inference_mode()
def score(model, tok, items, lang, max_tokens, max_batch):
    device = model.get_input_embeddings().weight.device
    opts = torch.tensor(option_ids(tok, lang), device=device)
    enc = [tok(p).input_ids for p in items["prompt"]]
    batches = make_batches([len(e) for e in enc], max_tokens, max_batch)
    rows = [None] * len(enc)
    start, done = time.time(), 0
    for n, batch in enumerate(batches):
        width = max(len(enc[i]) for i in batch)
        ids = torch.zeros(len(batch), width, dtype=torch.long)
        mask = torch.zeros_like(ids)
        for r, i in enumerate(batch):  # left padding
            ids[r, width - len(enc[i]):] = torch.tensor(enc[i])
            mask[r, width - len(enc[i]):] = 1
        mask = mask.to(device)
        pos = (mask.cumsum(1) - 1).clamp(min=0)
        logits = model(input_ids=ids.to(device), attention_mask=mask, position_ids=pos,
                       use_cache=False, logits_to_keep=1).logits[:, -1].float()
        if not torch.isfinite(logits).all():
            raise RuntimeError("non-finite logits")
        probs = logits[:, opts].softmax(-1).tolist()
        mass = logits.softmax(-1)[:, opts].sum(-1).tolist()
        for i, p, m in zip(batch, probs, mass):
            rows[i] = p + [m, len(enc[i])]
        done += len(batch)
        if n % 20 == 0 or done == len(enc):
            print(f"    {done}/{len(enc)}  {time.time() - start:.0f}s", flush=True)
    cols = [f"p_{o}" for o in data.OPTIONS] + ["option_mass", "n_tokens"]
    return pd.concat([items.drop(columns="prompt").reset_index(drop=True),
                      pd.DataFrame(rows, columns=cols)], axis=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", default=list(MODELS))
    ap.add_argument("--conditions", nargs="+", default=["bf16", "nf4"])
    ap.add_argument("--main", action="store_true", help="main study: all non-pilot questions, saved to results/main")
    ap.add_argument("--n", type=int, help="questions per language (default 1000, or all with --main)")
    ap.add_argument("--shots", type=int, default=5)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--max-tokens", type=int, default=8192, help="padded tokens per batch; lower if out of memory")
    ap.add_argument("--max-batch", type=int, default=16)
    ap.add_argument("--device", default="cuda", help="cuda or cpu")
    ap.add_argument("--out", help="default results/pilot, or results/main with --main")
    args = ap.parse_args()
    if not args.main and args.n is None:
        args.n = 1000
    args.out = args.out or ("results/main" if args.main else "results/pilot")

    for c in args.conditions:
        parse_condition(c)
    if args.device.startswith("cuda") and not torch.cuda.is_available():
        raise SystemExit("PyTorch가 GPU를 찾지 못했습니다. README의 설치 단계를 확인하세요. (--device cpu로 CPU 실행 가능)")

    # Batch shape slightly changes bf16 outputs, so it is part of the config too.
    config = dict(dataset=data.REPO, dataset_revision=data.REVISION, n=args.n, shots=args.shots,
                  seed=args.seed, max_tokens=args.max_tokens, max_batch=args.max_batch,
                  device=args.device.split(":")[0])
    if args.main:
        config["exclude_pilot"] = True
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    cfg_path = out / "config.json"
    if cfg_path.exists():
        old = json.loads(cfg_path.read_text())
        if old != config:
            raise SystemExit(f"{out}에 다른 설정의 결과가 있습니다. --out을 바꾸세요.\n기존: {old}\n현재: {config}")
    else:
        cfg_path.write_text(json.dumps(config, indent=2))

    from transformers import AutoTokenizer
    items = data.load_items(args.n, args.seed, args.shots, exclude_pilot=args.main)
    print(f"언어당 {len(items['en'])}문항")
    for name in args.models:
        rev = MODELS.get(name)
        tok = AutoTokenizer.from_pretrained(name, revision=rev)
        for cond in args.conditions:
            stem = f"{name.replace('/', '__')}@{cond}"
            todo = [l for l in items if not (out / f"{stem}@{l}.csv").exists()]
            if not todo:
                print(f"[skip] {name} {cond}")
                continue
            print(f"[load] {name} {cond}", flush=True)
            model = load_model(name, cond, args.device, rev)
            for lang in todo:
                print(f"  {lang}", flush=True)
                df = score(model, tok, items[lang], lang, args.max_tokens, args.max_batch)
                tmp = out / f"{stem}@{lang}.tmp"
                df.to_csv(tmp, index=False)
                tmp.replace(out / f"{stem}@{lang}.csv")
            if args.device.startswith("cuda"):
                print(f"  peak GPU memory {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB")
            del model
            gc.collect()
            if args.device.startswith("cuda"):
                torch.cuda.empty_cache()
                torch.cuda.reset_peak_memory_stats()


if __name__ == "__main__":
    main()
