"""Does temperature scaling fitted on the bf16 model still work after quantization?

    python recalibrate.py results/main

Temperature scaling divides the option logits by one number T chosen to minimize
negative log-likelihood. Questions are split in half: temperatures are fitted on
the calibration half and every number below comes from the evaluation half.

    raw        no correction
    transfer   T fitted on bf16 in the same language
    transfer_en  T fitted on bf16 in English only
    refit      T fitted on the quantized model in the same language

Primary contrast: the change in overconfidence caused by quantization, Korean
minus English, after the transfer correction. Its interval comes from a bootstrap
that resamples both halves and refits T each time.
"""
import argparse
import math
from pathlib import Path

import numpy as np
import pandas as pd

from analyze import ALPHA, MARGIN, P, REF, ece, holm, load, tune_mask, verdict

SIZES = (50, 100, 200, 500, 1000)
ECE_SLACK = 0.01  # a refit counts as good enough within 1 point of the full refit


def softmax(z):
    e = np.exp(z - z.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)


def fit_beta(z, y):
    """Inverse temperature 1/T minimizing NLL (convex, so bisect the gradient)."""
    target = z[np.arange(len(y)), y].mean()
    lo, hi = math.log(1e-3), math.log(20.0)
    for _ in range(25):
        mid = (lo + hi) / 2
        if (softmax(z * math.exp(mid)) * z).sum(1).mean() > target:
            hi = mid
        else:
            lo = mid
    return math.exp((lo + hi) / 2)


def metrics(z, y, beta):
    p = softmax(z * beta)
    conf, ok = p.max(1), p.argmax(1) == y
    return dict(gap=conf.mean() - ok.mean(), ece=ece(conf, ok),
                nll=-np.log(np.clip(p[np.arange(len(y)), y], 1e-12, None)).mean())


def gap(z, y, beta):
    p = softmax(z * beta)
    return p.max(1).mean() - (p.argmax(1) == y).mean()


def arrays(r):
    out = {}
    for key, d in r.items():
        z = np.log(np.clip(d[P].to_numpy(), 1e-30, None))
        out[key] = z - z.mean(1, keepdims=True), d["answer"].map("ABCD".index).to_numpy()
    return out


def methods_table(model, a, cal, ev):
    rows = []
    for (cond, lang), (z, y) in a.items():
        betas = dict(raw=1.0, transfer=fit_beta(*(x[cal] for x in a[REF, lang])),
                     transfer_en=fit_beta(*(x[cal] for x in a[REF, "en"])),
                     refit=fit_beta(z[cal], y[cal]))
        for method, b in betas.items():
            if cond == REF and method == "refit":  # identical to transfer
                continue
            rows.append(dict(model=model, condition=cond, lang=lang, method=method,
                             T=1 / b, **metrics(z[ev], y[ev], b)))
    return rows


def size_table(model, a, cal, ev, draws, rng):
    """How many labelled questions does a refit need?"""
    rows = []
    for (cond, lang), (z, y) in a.items():
        if cond == REF:
            continue
        full = metrics(z[ev], y[ev], fit_beta(z[cal], y[cal]))["ece"]
        transfer = metrics(z[ev], y[ev], fit_beta(*(x[cal] for x in a[REF, lang])))["ece"]
        for k in SIZES:
            if k > len(cal):
                continue
            e = []
            for _ in range(draws):
                i = rng.choice(cal, k, replace=False)
                e.append(metrics(z[ev], y[ev], fit_beta(z[i], y[i]))["ece"])
            e = np.array(e)
            rows.append(dict(model=model, condition=cond, lang=lang, k=k, ece_mean=e.mean(),
                             ece_p90=np.quantile(e, .9), ece_full=full, ece_transfer=transfer,
                             share_ok=(e <= full + ECE_SLACK).mean()))
    return rows


def transfer_contrast(model, a, cond, cal, ev, n_boot, rng):
    def stat(c, e):
        d = {}
        for lang in ("en", "ko"):
            zf, yf = a[REF, lang]
            zq, yq = a[cond, lang]
            b = fit_beta(zf[c], yf[c])
            d[lang] = gap(zq[e], yq[e], b) - gap(zf[e], yf[e], b)
        return d["ko"] - d["en"], d["ko"], d["en"]

    est = stat(cal, ev)
    boot = np.array([stat(rng.choice(cal, len(cal)), rng.choice(ev, len(ev)))
                     for _ in range(n_boot)])
    se = boot.std(0, ddof=1)
    row = dict(model=model, condition=cond)
    for name, e, s in zip(("gap_did", "ko_change", "en_change"), est, se):
        row[name] = e
        row[name.replace("gap_did", "gap") + "_lo"] = e - 1.96 * s
        row[name.replace("gap_did", "gap") + "_hi"] = e + 1.96 * s
    row["p"] = math.erfc(abs(est[0]) / se[0] / math.sqrt(2)) if se[0] > 0 else float(est[0] == 0)
    row["mde80"] = 2.80 * se[0]
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", nargs="?", default="results/main")
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--draws", type=int, default=200)
    args = ap.parse_args()

    methods, sizes, cons = [], [], []
    for model, r in load(args.folder).items():
        conds = [c for c in dict.fromkeys(c for c, _ in r)
                 if all((c, l) in r and (REF, l) in r for l in ("en", "ko"))]
        if len(conds) < 2:
            print(f"[건너뜀] {model}: bf16과 양자화 결과가 두 언어 모두 필요합니다.")
            continue
        print(f"[분석 중] {model}", flush=True)
        a = arrays({k: d for k, d in r.items() if k[0] in conds})
        mask = tune_mask(len(next(iter(r.values()))))
        cal, ev = np.flatnonzero(mask), np.flatnonzero(~mask)
        if len(cal) < min(SIZES):
            raise SystemExit(f"문항이 너무 적습니다: 언어당 {2 * min(SIZES)}문항 이상 필요합니다.")
        methods += methods_table(model, a, cal, ev)
        sizes += size_table(model, a, cal, ev, args.draws, np.random.default_rng(0))
        cons += [transfer_contrast(model, a, c, cal, ev, args.boot, np.random.default_rng(0))
                 for c in conds if c != REF]
    if not cons:
        raise SystemExit(f"{args.folder}에 비교할 결과가 없습니다.")

    methods, sizes, con = map(pd.DataFrame, (methods, sizes, cons))
    con["p_holm"] = holm(con["p"].to_numpy())
    con["verdict"] = con.apply(verdict, axis=1)
    out = Path(args.folder)
    methods.to_csv(out / "recal_methods.csv", index=False)
    sizes.to_csv(out / "recal_sizes.csv", index=False)
    con.to_csv(out / "recal_contrasts.csv", index=False)

    pd.set_option("display.width", 200, "display.max_columns", 50)
    print("\n== 보정 방법별 결과 (평가용 절반) ==")
    print(methods.round(3).to_string(index=False))
    print("\n== 다시 맞추는 데 필요한 문항 수 ==")
    print(sizes.round(3).to_string(index=False))
    print(f"\n== 핵심: bf16 보정을 그대로 썼을 때 남는 과신 변화, 한국어 - 영어"
          f" (기준 {100*MARGIN:.0f}%p, Holm p<{ALPHA}) ==")
    for x in con.itertuples():
        print(f"\n{x.model} {x.condition}: {x.verdict}")
        print(f"  차이 {100*x.gap_did:+.1f} [{100*x.gap_lo:+.1f}, {100*x.gap_hi:+.1f}], Holm p={x.p_holm:.3g}"
              f", 최소 검출 차이 {100*x.mde80:.1f}%p")
        print(f"  한국어 {100*x.ko_change:+.1f} [{100*x.ko_change_lo:+.1f}, {100*x.ko_change_hi:+.1f}]"
              f", 영어 {100*x.en_change:+.1f} [{100*x.en_change_lo:+.1f}, {100*x.en_change_hi:+.1f}]")
        s = sizes[(sizes.model == x.model) & (sizes.condition == x.condition) & (sizes.share_ok >= .9)]
        need = s.groupby("lang")["k"].min()
        print("  재보정에 충분한 문항 수: " + ", ".join(
            f"{name} {need[l] if l in need else f'{max(SIZES)}개로도 부족'}"
            for l, name in (("ko", "한국어"), ("en", "영어"))))


if __name__ == "__main__":
    main()
