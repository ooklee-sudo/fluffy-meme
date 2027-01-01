"""Compare confidence reliability across precisions and languages.

Main quantity, per model and quantized condition (difference in differences):

    [gap(quant, ko) - gap(bf16, ko)] - [gap(quant, en) - gap(bf16, en)]

where gap = mean confidence - accuracy (positive = overconfident). The gap is a
mean over questions, so unlike ECE it has no binning bias, and its change splits
exactly into a confidence part and an accuracy part.

Answer/abstain rule: per language, the confidence threshold is the bf16 median
on a tuning half of the questions; it is then applied unchanged to every
precision on the other half. Coverage = share answered, risk = error rate among
the answered.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd

MARGIN = 0.02  # smallest difference treated as meaningful; fixed before seeing data
ALPHA = 0.05
P = ["p_A", "p_B", "p_C", "p_D"]
REF = "bf16"


def ece(conf, correct, bins=15):
    """Expected calibration error with equal-count bins."""
    order = np.argsort(conf, kind="stable")
    return sum(len(b) / len(conf) * abs(conf[b].mean() - correct[b].mean())
               for b in np.array_split(order, bins) if len(b))


def auroc(conf, correct):
    pos, neg = int(correct.sum()), int((~correct).sum())
    if not pos or not neg:
        return float("nan")
    ranks = pd.Series(conf).rank().to_numpy()
    return (ranks[correct].sum() - pos * (pos + 1) / 2) / (pos * neg)


def load(folder):
    """{model: {(cond, lang): DataFrame indexed by sample_id}}, all aligned."""
    runs = {}
    for f in sorted(Path(folder).glob("*@*@*.csv")):
        model, cond, lang = f.stem.rsplit("@", 2)
        df = pd.read_csv(f).set_index("sample_id").sort_index()
        p = df[P].to_numpy()
        df["conf"] = p.max(1)
        df["correct"] = np.array(list("ABCD"))[p.argmax(1)] == df["answer"]
        onehot = (df["answer"].to_numpy()[:, None] == np.array(list("ABCD")))
        df["brier"] = ((p - onehot) ** 2).sum(1)
        runs.setdefault(model.replace("__", "/"), {})[cond, lang] = df
    for model, r in runs.items():
        first = next(iter(r.values())).index
        for key, df in r.items():
            if not df.index.equals(first):
                raise ValueError(f"{model} {key}: questions differ from the other runs")
    return runs


def tune_mask(n, seed=0):
    mask = np.zeros(n, bool)
    mask[np.random.default_rng(seed).permutation(n)[: n // 2]] = True
    return mask


def risk_coverage(conf, correct, threshold):
    answered = conf >= threshold
    return (1 - correct[answered].mean() if answered.any() else np.nan), answered.mean()


def summarize(model, r):
    tune = tune_mask(len(next(iter(r.values()))))
    rows = []
    for (cond, lang), d in r.items():
        conf, ok = d["conf"].to_numpy(), d["correct"].to_numpy()
        row = dict(model=model, condition=cond, lang=lang, n=len(d), accuracy=ok.mean(),
                   confidence=conf.mean(), gap=conf.mean() - ok.mean(), ece=ece(conf, ok),
                   brier=d["brier"].mean(), auroc=auroc(conf, ok), option_mass=d["option_mass"].mean())
        if (REF, lang) in r:
            t = np.median(r[REF, lang]["conf"].to_numpy()[tune])
            row["risk"], row["coverage"] = risk_coverage(conf[~tune], ok[~tune], t)
        rows.append(row)
    return rows


def mean_test(x):
    """Estimate, standard error and two-sided p for a mean of paired differences."""
    est, se = x.mean(), x.std(ddof=1) / math.sqrt(len(x))
    p = math.erfc(abs(est) / se / math.sqrt(2)) if se > 0 else float(est == 0)
    return est, se, p


def risk_did(r, cond, tune, n_boot, rng):
    """Bootstrap the risk contrast, redoing the threshold choice each time."""
    arr = {k: (r[k]["conf"].to_numpy(), r[k]["correct"].to_numpy())
           for k in [(c, l) for c in (REF, cond) for l in ("en", "ko")]}
    ti, ei = np.flatnonzero(tune), np.flatnonzero(~tune)

    def stat(t_idx, e_idx):
        d = {}
        for lang in ("en", "ko"):
            t = np.median(arr[REF, lang][0][t_idx])
            q, f = (risk_coverage(arr[c, lang][0][e_idx], arr[c, lang][1][e_idx], t)[0]
                    for c in (cond, REF))
            d[lang] = q - f
        return d["ko"] - d["en"]

    boot = [stat(rng.choice(ti, len(ti)), rng.choice(ei, len(ei))) for _ in range(n_boot)]
    if np.isnan(boot).any():  # some resample answered nothing
        return stat(ti, ei), np.nan, np.nan
    return stat(ti, ei), *np.quantile(boot, [0.025, 0.975])


def holm(p):
    order = np.argsort(p)
    adj, running = np.empty(len(p)), 0.0
    for k, i in enumerate(order):
        running = max(running, (len(p) - k) * p[i])
        adj[i] = min(1.0, running)
    return adj


def contrasts(model, r, n_boot, seed=0):
    conds = [c for c in dict.fromkeys(c for c, _ in r) if c != REF
             and all((x, l) in r for x in (c, REF) for l in ("en", "ko"))]
    rows = []
    for cond in conds:
        d = {}
        for col in ("conf", "correct"):
            for lang in ("en", "ko"):
                d[col, lang] = (r[cond, lang][col].to_numpy(float) - r[REF, lang][col].to_numpy(float))
        gap = {l: d["conf", l] - d["correct", l] for l in ("en", "ko")}
        est, se, p = mean_test(gap["ko"] - gap["en"])
        tune = tune_mask(len(gap["en"]))
        risk, lo, hi = risk_did(r, cond, tune, n_boot, np.random.default_rng(seed))
        rows.append(dict(
            model=model, condition=cond,
            gap_change_en=gap["en"].mean(), gap_change_ko=gap["ko"].mean(),
            gap_did=est, gap_lo=est - 1.96 * se, gap_hi=est + 1.96 * se, p=p,
            did_from_confidence=(d["conf", "ko"] - d["conf", "en"]).mean(),
            did_from_accuracy=-(d["correct", "ko"] - d["correct", "en"]).mean(),
            mde80=2.80 * se, n_for_margin=math.ceil(len(gap["en"]) * (2.80 * se / MARGIN) ** 2),
            risk_did=risk, risk_lo=lo, risk_hi=hi))
    return rows


def verdict(row):
    if row["p_holm"] < ALPHA and abs(row["gap_did"]) >= MARGIN:
        return "차이 있음"
    if -MARGIN < row["gap_lo"] and row["gap_hi"] < MARGIN:
        return "의미 있는 차이 없음"
    return "판단 불가(문항 부족)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", nargs="?", default="results/pilot")
    ap.add_argument("--boot", type=int, default=2000)
    args = ap.parse_args()
    runs = load(args.folder)
    if not runs:
        raise SystemExit(f"{args.folder}에 결과가 없습니다. 먼저 run.py를 실행하세요.")

    summary = pd.DataFrame([x for m, r in runs.items() for x in summarize(m, r)])
    out = Path(args.folder)
    summary.to_csv(out / "summary.csv", index=False)
    pd.set_option("display.width", 220, "display.max_columns", 50)
    print("== 조건별 지표 ==")
    print(summary.round(3).to_string(index=False))
    for x in summary.itertuples():
        if x.condition == REF and x.accuracy < 0.35:
            print(f"[주의] {x.model} {x.lang}: bf16 정확도 {x.accuracy:.2f}로 찍기(0.25)에 가깝습니다.")
        if x.option_mass < 0.5:
            print(f"[주의] {x.model} {x.condition} {x.lang}: 확률의 절반 이상이 A~D 밖에 있습니다.")

    con = pd.DataFrame([x for m, r in runs.items() for x in contrasts(m, r, args.boot)])
    if con.empty:
        print("\nbf16과 양자화 결과가 두 언어 모두 있어야 비교할 수 있습니다.")
        return
    con["p_holm"] = holm(con["p"].to_numpy())
    con["verdict"] = con.apply(verdict, axis=1)
    con.to_csv(out / "contrasts.csv", index=False)
    print("\n== 양자화로 생긴 과신 변화: 한국어 - 영어 (단위 %p, 양수 = 한국어가 더 과신) ==")
    for x in con.itertuples():
        print(f"\n{x.model} {x.condition}: {x.verdict}")
        print(f"  차이 {100*x.gap_did:+.1f} [{100*x.gap_lo:+.1f}, {100*x.gap_hi:+.1f}], Holm p={x.p_holm:.3g}"
              f"  (한국어 {100*x.gap_change_ko:+.1f}, 영어 {100*x.gap_change_en:+.1f})")
        print(f"  분해: 확신도 변화 {100*x.did_from_confidence:+.1f}, 정확도 변화 {100*x.did_from_accuracy:+.1f}")
        print(f"  기존 기준 적용 시 오답률 변화의 언어 차이 {100*x.risk_did:+.1f} [{100*x.risk_lo:+.1f}, {100*x.risk_hi:+.1f}]")
        print(f"  검정력 80%로 잡을 수 있는 최소 차이 {100*x.mde80:.1f}%p; {100*MARGIN:.0f}%p를 잡으려면 언어당 약 {x.n_for_margin}문항")


if __name__ == "__main__":
    main()
