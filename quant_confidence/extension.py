"""Extension study: recalibrating a quantized model without labels.

    python extension.py results/ext

For every model x quantization x language cell, on evaluation questions:
    transfer  temperature fitted on bf16 with labels, reused as is
    soft      proposed: temperature of the quantized model fitted to the
              calibrated bf16 probabilities, no labels needed
    agree     the same, only where both models pick the same answer (as in DACA)
    match     matched to the uncalibrated bf16 model (as in TempQuant), then
              the bf16 temperature on top
    labels    temperature fitted on the quantized model with labels

Primary endpoint: |mean confidence - accuracy|, transfer minus soft, averaged
over cells. Success: at least 0.5 points, 95% interval above 0, and the same
direction in every model. See EXTENSION_PLAN.md.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from analyze import REF, load, tune_mask
from recalibrate import arrays, fit_beta, gap, metrics, softmax

TARGET = 0.005
SIZES = (50, 100, 200, 500)
METHODS = ("raw", "transfer", "soft", "agree", "match", "labels")


def fit_soft(z, q):
    """Inverse temperature minimizing cross-entropy to the soft labels q."""
    target = (q * z).sum(1).mean()
    lo, hi = np.log(1e-3), np.log(20.0)
    for _ in range(25):
        mid = (lo + hi) / 2
        if (softmax(z * np.exp(mid)) * z).sum(1).mean() > target:
            hi = mid
        else:
            lo = mid
    return float(np.exp((lo + hi) / 2))


def betas(zf, zq, y, b_ref=None, methods=METHODS):
    """Inverse temperature of the quantized model under each method, from calibration data."""
    b = fit_beta(zf, y) if b_ref is None else b_ref
    q = softmax(zf * b)
    same = zf.argmax(1) == zq.argmax(1)
    f = dict(raw=lambda: 1.0, transfer=lambda: b, soft=lambda: fit_soft(zq, q),
             agree=lambda: fit_soft(zq[same], q[same]),
             match=lambda: b * fit_soft(zq, softmax(zf)), labels=lambda: fit_beta(zq, y))
    return {m: f[m]() for m in methods}


def cells(data):
    """[(model, cond, lang, zf, zq, y, bf16 accuracy)]"""
    out = []
    for model, a in data.items():
        for (cond, lang), (zq, y) in a.items():
            if cond != REF and (REF, lang) in a:
                zf = a[REF, lang][0]
                out.append((model, cond, lang, zf, zq, y, (zf.argmax(1) == y).mean()))
    return out


def abs_gaps(cs, cal, ev, methods):
    """Array [cell, method] of |gap| on the evaluation questions."""
    rows, ref = [], {}
    for model, _, lang, zf, zq, y, _ in cs:
        if (model, lang) not in ref:
            ref[model, lang] = fit_beta(zf[cal], y[cal])
        b = betas(zf[cal], zq[cal], y[cal], ref[model, lang], methods)
        rows.append([abs(gap(zq[ev], y[ev], b[m])) for m in methods])
    return np.array(rows)


def primary(cs, cal, ev, n_boot, seed=0):
    """Paired over questions: each resample draws the same questions in every cell."""
    methods = ("transfer", "soft", "labels")
    rng = np.random.default_rng(seed)
    point = abs_gaps(cs, cal, ev, methods)
    boot = np.array([abs_gaps(cs, rng.choice(cal, len(cal)), rng.choice(ev, len(ev)), methods)
                     for _ in range(n_boot)])
    gain, loss = point[:, 0] - point[:, 1], point[:, 1] - point[:, 2]
    models = np.array([c[0] for c in cs])
    acc = np.array([c[6] for c in cs])

    def interval(d):
        return np.quantile(d, [.025, .975])
    res = dict(cells=len(cs), transfer=point[:, 0].mean(), soft=point[:, 1].mean(), labels=point[:, 2].mean(),
               gain=gain.mean(), by_model={m: gain[models == m].mean() for m in dict.fromkeys(models)})
    res["gain_lo"], res["gain_hi"] = interval((boot[:, :, 0] - boot[:, :, 1]).mean(1))
    res["vs_labels"] = loss.mean()
    res["vs_labels_lo"], res["vs_labels_hi"] = interval((boot[:, :, 1] - boot[:, :, 2]).mean(1))
    res["gain_excluding_weak"] = gain[acc >= .35].mean() if (acc >= .35).any() else float("nan")
    res["weak_cells"] = int((acc < .35).sum())
    res["success"] = bool(res["gain"] >= TARGET and res["gain_lo"] > 0 and min(res["by_model"].values()) > 0)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", nargs="?", default="results/ext")
    ap.add_argument("--boot", type=int, default=1000)
    args = ap.parse_args()
    runs = load(args.folder)
    cs = cells({m: arrays(r) for m, r in runs.items()})
    mask = tune_mask(len(cs[0][5]))
    cal, ev = np.flatnonzero(mask), np.flatnonzero(~mask)

    rows, size_rows, rng = [], [], np.random.default_rng(0)
    for model, cond, lang, zf, zq, y, acc in cs:
        b_ref = fit_beta(zf[cal], y[cal])
        for m, b in betas(zf[cal], zq[cal], y[cal], b_ref).items():
            rows.append(dict(model=model, condition=cond, lang=lang, method=m, acc_bf16=acc,
                             acc=(zq[ev].argmax(1) == y[ev]).mean(), T=1 / b, **metrics(zq[ev], y[ev], b)))
        for k in SIZES:
            for _ in range(20):
                i = rng.choice(cal, k, replace=False)
                b = betas(zf[i], zq[i], y[i], b_ref, ("soft", "labels"))
                size_rows.append(dict(k=k, **{m: abs(gap(zq[ev], y[ev], b[m])) for m in b}))
    t = pd.DataFrame(rows)
    t["abs_gap"] = t["gap"].abs()
    out = Path(args.folder)
    t.to_csv(out / "ext_methods.csv", index=False)
    cols = ["abs_gap", "ece", "nll"]
    print("== 방법별 평균 (평가용 문항) ==")
    print(t.groupby("method")[cols].mean().loc[list(METHODS)].round(4).to_string())
    for by in ("model", "condition", "lang"):
        print(f"\n== 평균 과신 절댓값(%p), {by}별 ==")
        print((100 * t.pivot_table("abs_gap", by, "method")[list(METHODS)]).round(2).to_string())
    print("\n== bf16 정확도 ==")
    print(t.pivot_table("acc_bf16", "model", "lang").round(3).to_string())
    print("\n== 문항 수 k별 평균 과신 절댓값(%p): 제안(정답 없음) 대 정답 k개 ==")
    sizes = pd.DataFrame(size_rows).groupby("k").mean()
    sizes.to_csv(out / "ext_sizes.csv")
    print((100 * sizes).round(2).to_string())

    r = primary(cs, cal, ev, args.boot)
    pd.Series({k: v for k, v in r.items() if k != "by_model"}).to_csv(out / "ext_primary.csv", header=False)
    print(f"\n== 1차 지표 ({r['cells']}칸) ==")
    print(f"원본 온도 그대로 {100*r['transfer']:.2f} -> 제안 방법 {100*r['soft']:.2f} (정답 재보정 {100*r['labels']:.2f})")
    print(f"개선 {100*r['gain']:+.2f}%p [{100*r['gain_lo']:+.2f}, {100*r['gain_hi']:+.2f}]")
    print("모델별 개선: " + ", ".join(f"{m.split('/')[-1]} {100*v:+.2f}" for m, v in r["by_model"].items()))
    print(f"정답 재보정과의 차이 {100*r['vs_labels']:+.2f} [{100*r['vs_labels_lo']:+.2f}, {100*r['vs_labels_hi']:+.2f}]"
          f" -> 비열등(여유 0.5%p): {'예' if r['vs_labels_hi'] < TARGET else '아니오'}")
    print(f"bf16 정확도 35% 미만 {r['weak_cells']}칸을 빼면 개선 {100*r['gain_excluding_weak']:+.2f}%p")
    print("판정: " + ("성공" if r["success"] else "실패"))


if __name__ == "__main__":
    main()
