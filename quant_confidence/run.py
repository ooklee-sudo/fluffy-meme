"""Score every question and save per-item option probabilities.

    python run.py                          # 2 models x {bf16, nf4} x {en, ko}
    python run.py --conditions rtn4 rtn3   # add more conditions later
    python run.py --main                   # main study: every question not used in the pilot

Finished batches are saved as they complete, so an interrupted run can simply be
restarted. With --auto-restart a batch that hangs is logged (Python stack), the
process is ended and a new one continues from the last finished batch.
"""
import argparse
import faulthandler
import gc
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import pandas as pd
import torch

import data
from quantize import load_model, parse_condition

MODELS = {  # pinned so that a rerun months later uses the same weights
    "Qwen/Qwen3-1.7B": "70d244cc86ccca08cf5af4e1e306ecf908b1ad5e",
    "kakaocorp/kanana-1.5-2.1b-instruct-2505": "7df4bc35ccd610e451809d7106e1c3cf82bfd44c",
    # 8B models need about 24 GB of GPU memory in bf16
    "Qwen/Qwen3-8B": "b968826d9c46dd6066d109eabc6255188de91218",
    "kakaocorp/kanana-1.5-8b-instruct-2505": "c963a5f4f6496c749f94064a20b33028b0db9f19",
}
SMALL = list(MODELS)[:2]
EXT = {  # extension study, see EXTENSION_PLAN.md
    "microsoft/Phi-4-mini-instruct": "cfbefacb99257ffa30c83adab238a50856ac3083",
    "HuggingFaceTB/SmolLM3-3B": "fcdab600285a1a9288ed2b08a38e2499bb9cca79",
    "skt/A.X-4.0-Light": "ba21c20ea1b31ded1ec3e2fb432335077dc4be98",
    "ibm-granite/granite-3.3-8b-instruct": "51dd4bc2ade4059a6bd87649d68aa11e4fb2529b",
}
MODELS |= EXT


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


def read_partial(path):
    """Rows from finished batches, {item position: values}; drops a torn last line."""
    rows, good = {}, []
    if path and path.exists():
        for line in path.read_text().splitlines():
            try:
                rows.update((int(i), v) for i, v in json.loads(line).items())
                good.append(line + "\n")
            except ValueError:
                break
        path.write_text("".join(good))
    return rows


@torch.inference_mode()
def score(model, tok, items, lang, max_tokens, max_batch, partial=None, stall=0, heartbeat=None):
    device = model.get_input_embeddings().weight.device
    opts = torch.tensor(option_ids(tok, lang), device=device)
    enc = [tok(p).input_ids for p in items["prompt"]]
    batches = make_batches([len(e) for e in enc], max_tokens, max_batch)
    rows = read_partial(partial)
    start, done = time.time(), 0
    if rows:
        print(f"    이어서 진행: {len(rows)}/{len(enc)} 완료됨", flush=True)
    for n, batch in enumerate(batches):
        if all(i in rows for i in batch):  # batches are the same on every run
            done += len(batch)
            continue
        if stall:
            faulthandler.dump_traceback_later(stall, file=sys.__stderr__)
            if heartbeat:
                heartbeat.write_text(str(os.getpid()))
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
        if partial:
            with partial.open("a") as f:
                f.write(json.dumps({i: rows[i] for i in batch}) + "\n")
        done += len(batch)
        if n % 20 == 0 or done == len(enc):
            print(f"    {done}/{len(enc)}  {time.time() - start:.0f}s", flush=True)
    if stall:
        faulthandler.cancel_dump_traceback_later()
        if heartbeat:
            heartbeat.unlink(missing_ok=True)
    cols = [f"p_{o}" for o in data.OPTIONS] + ["option_mass", "n_tokens"]
    return pd.concat([items.drop(columns="prompt").reset_index(drop=True),
                      pd.DataFrame([rows[i] for i in range(len(enc))], columns=cols)], axis=1)


def supervise(out, stall):
    """Rerun this command until it succeeds; give up after 3 tries without progress.

    The worker rewrites a heartbeat file (its pid) before every batch. When that
    file gets old the worker is killed from here: a process stuck in the GPU
    driver cannot end itself.
    """
    def progress():
        return sum(f.stat().st_size for f in out.glob("*@*@*") if f.suffix in (".csv", ".partial"))

    def heartbeat_age():
        try:
            return time.time() - heartbeat.stat().st_mtime
        except FileNotFoundError:  # loading a model or between languages
            return 0

    def log(text):
        print(f"{text} {time.strftime('%H:%M:%S')}", flush=True)

    heartbeat = out / "heartbeat"
    cmd = [sys.executable] + [a for a in sys.argv if a != "--auto-restart"]
    failures = 0
    while True:
        heartbeat.unlink(missing_ok=True)
        before = progress()
        proc = subprocess.Popen(cmd)
        while proc.poll() is None:
            time.sleep(1)
            if stall and heartbeat_age() > stall + 10:  # the worker logs its stack first
                log("[강제 종료] GPU 응답 없음")
                try:  # the pid matters: on Windows proc is only the venv launcher
                    os.kill(int(heartbeat.read_text()), getattr(signal, "SIGKILL", signal.SIGTERM))
                    proc.wait(60)
                except (OSError, ValueError):
                    proc.kill()
                except subprocess.TimeoutExpired:
                    log("[중단] 멈춘 프로그램이 종료되지 않습니다. 노트북을 재부팅한 뒤 같은 명령을 실행하세요.")
                    return 1
        if proc.returncode == 0:
            return 0
        failures = 0 if progress() > before else failures + 1
        if failures == 3:
            log("[중단] 세 번 연속 진행이 없었습니다. 위의 오류를 확인하세요.")
            return 1
        log(f"[재시작] 종료 코드 {proc.returncode}")
        time.sleep(5)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", default=SMALL)
    ap.add_argument("--conditions", nargs="+", default=["bf16", "nf4"])
    ap.add_argument("--main", action="store_true", help="main study: all non-pilot questions, saved to results/main")
    ap.add_argument("--n", type=int, help="questions per language (default 1000, or all with --main)")
    ap.add_argument("--langs", nargs="+", default=["en", "ko"], choices=list(data.LABELS))
    ap.add_argument("--exclude-pilot", action="store_true")
    ap.add_argument("--cache", default="cache", help="where GPTQ/AWQ weights are kept")
    ap.add_argument("--shots", type=int, default=5)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--max-tokens", type=int, default=8192, help="padded tokens per batch; lower if out of memory")
    ap.add_argument("--max-batch", type=int, default=16)
    ap.add_argument("--device", default="cuda", help="cuda or cpu")
    ap.add_argument("--out", help="default results/pilot, or results/main with --main")
    ap.add_argument("--auto-restart", action="store_true", help="restart and continue after a hang or crash")
    ap.add_argument("--stall", type=int, default=120, help="seconds without a finished batch that count as a hang (GPU only)")
    args = ap.parse_args()
    if not args.main and args.n is None:
        args.n = 1000
    args.out = args.out or ("results/main" if args.main else "results/pilot")

    for c in args.conditions:
        parse_condition(c)
    if args.auto_restart:
        sys.exit(supervise(Path(args.out), args.stall))
    if args.device.startswith("cuda") and not torch.cuda.is_available():
        raise SystemExit("PyTorch가 GPU를 찾지 못했습니다. README의 설치 단계를 확인하세요. (--device cpu로 CPU 실행 가능)")

    # Batch shape slightly changes bf16 outputs, so it is part of the config too.
    config = dict(dataset=data.REPO, dataset_revision=data.REVISION, n=args.n, shots=args.shots,
                  seed=args.seed, max_tokens=args.max_tokens, max_batch=args.max_batch,
                  device=args.device.split(":")[0])
    if args.main or args.exclude_pilot:
        config["exclude_pilot"] = True
    if args.langs != ["en", "ko"]:
        config["langs"] = args.langs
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
    items = data.load_items(args.n, args.seed, args.shots, tuple(args.langs), args.main or args.exclude_pilot)
    print(f"언어당 {len(next(iter(items.values())))}문항")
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
            model = load_model(name, cond, args.device, rev, args.cache)
            for lang in todo:
                print(f"  {lang}", flush=True)
                df = score(model, tok, items[lang], lang, args.max_tokens, args.max_batch,
                           out / f"{stem}@{lang}.partial", args.stall if args.device.startswith("cuda") else 0,
                           out / "heartbeat")
                tmp = out / f"{stem}@{lang}.tmp"
                df.to_csv(tmp, index=False)
                tmp.replace(out / f"{stem}@{lang}.csv")
                (out / f"{stem}@{lang}.partial").unlink(missing_ok=True)
            if args.device.startswith("cuda"):
                print(f"  peak GPU memory {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB")
            del model
            gc.collect()
            if args.device.startswith("cuda"):
                torch.cuda.empty_cache()
                torch.cuda.reset_peak_memory_stats()


if __name__ == "__main__":
    main()
