"""Sensitivity of the optimal policy to labor in the retraining cost C_N (robustness for Section 6).

Measured C_A/C_N counts compute time only. A real retrain also needs labeled data and revalidation
labor. Let m = (full retraining cost) / (retraining compute). ACT needs no labeled data, so in the base
case its cost stays compute only and C_A/C_N falls to (measured ratio) / m. In the conservative case
ACT also bears a share s of the non-compute labor (revalidation), so C_A/C_N = (ratio + s (m - 1)) / m.

Usage:
  python sensitivity_cn.py                         # measured inputs from the paper (Table 7)
  python sensitivity_cn.py --summary results/pairs_summary.json   # inputs from run_pairs.py
"""
import argparse
import json

from real_options import Params, act_region, gamma, v_star

PAPER = {  # Table 7 seed means: R_C, R_A, C_A/C_N (compute only)
    "Pythia +10k": (0.946, 0.946, 0.324),
    "Pythia +30k": (0.925, 0.938, 0.359),
    "Pythia +70k": (0.459, 0.739, 0.347),
    "SmolLM2 instr.": (0.740, 0.741, 0.604),
    "Qwen2.5 instr.": (0.683, 0.715, 0.531),
}


def load(path):
    s = json.load(open(path))
    out = {}
    for name, r in s["pairs"].items():
        out[name] = (r["R_C_mean"], r["R_A_mean"], r["C_A_over_C_N_mean"])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--summary", help="pairs_summary.json from run_pairs.py (else Table 7 values)")
    ap.add_argument("--m", type=float, nargs="+", default=[1, 2, 3, 5, 10])
    ap.add_argument("--share", type=float, nargs="+", default=[0.0, 0.25],
                    help="share of non-compute labor ACT also bears (0 = compute only)")
    ap.add_argument("--out", default="results/sensitivity_cn.json")
    a = ap.parse_args()
    inputs = load(a.summary) if a.summary else PAPER
    rows = []
    print(f"{'pair':<16} {'s':>5} {'m':>5} {'CA/CN':>7} {'Gamma':>7} {'ACT region (v in units of C_N)':>32}")
    for name, (rc, ra, ratio) in inputs.items():
        if not (rc < 1 and ra < 1):  # retraining did not beat copy/transfer: recovery is not interpretable
            print(f"{name:<16} skipped: R_C={rc:.3f}, R_A={ra:.3f} (retraining did not beat the stale adapter)")
            continue
        p0 = Params(C_A=0.0)
        G = gamma(ra, rc, p0) if ra > rc else 0.0
        for s in a.share:
            for m in a.m:
                ca = (ratio + s * (m - 1)) / m
                p = Params(C_A=ca)
                reg = act_region(rc, ra, p) if (ra > rc and ca < G) else None
                rows.append({"pair": name, "share": s, "m": m, "R_C": rc, "R_A": ra, "C_A_over_C_N": ca,
                             "Gamma": G, "act_lo": reg[0] if reg else None, "act_hi": reg[1] if reg else None,
                             "v_star_C": v_star(rc, p), "act_optimal": reg is not None})
                rs = f"[{reg[0]:.2f}, {reg[1]:.2f})" if reg else "empty (copy, then retrain)"
                print(f"{name:<16} {s:5.2f} {m:5.1f} {ca:7.3f} {G:7.3f} {rs:>32}")
    json.dump({"params": vars(Params()), "rows": rows}, open(a.out, "w"), indent=2)
    print(f"saved {a.out}")


if __name__ == "__main__":
    main()
