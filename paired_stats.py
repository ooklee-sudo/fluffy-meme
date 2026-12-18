"""Per-pair seed summaries and paired tests of R_A - R_C (Section 7, Table 7).

summarize(rows) takes the per-seed JSON dicts written by act_llama.py and returns the summary that
run_pairs.py saves as results/pairs_summary.json. It can also be run on its own:
  python paired_stats.py results/pairs/*.json
"""
import json
import statistics as st
import sys
from collections import defaultdict

from scipy import stats


def ms(x):
    return (st.mean(x), st.stdev(x) if len(x) > 1 else 0.0)


def paired(a, b):
    """Paired t-test and Wilcoxon signed-rank test of a - b (two-sided)."""
    d = [x - y for x, y in zip(a, b)]
    out = {"n": len(d), "mean_diff": st.mean(d), "sd_diff": st.stdev(d) if len(d) > 1 else 0.0,
           "wins": sum(x > 0 for x in d)}
    if len(d) > 1 and out["sd_diff"] > 0:
        out["t"], out["p_t"] = map(float, stats.ttest_rel(a, b))
        out["p_wilcoxon"] = float(stats.wilcoxon(d).pvalue) if any(d) else 1.0
    return out


def summarize(rows):
    by = defaultdict(list)
    for r in rows:
        by[r["pair"]].append(r)
    pairs, recov = {}, []
    for name, rs in by.items():
        rc = [r["recovery"][0]["R_C"] for r in rs]
        ra = [r["recovery"][0]["R_A"] for r in rs]
        ca = [r["C_A_over_C_N"] for r in rs]
        p = {"seeds": [r.get("seed") for r in rs],
             "R_C_mean": ms(rc)[0], "R_C_sd": ms(rc)[1], "R_A_mean": ms(ra)[0], "R_A_sd": ms(ra)[1],
             "C_A_over_C_N_mean": ms(ca)[0], "C_A_over_C_N_sd": ms(ca)[1],
             "test_R_A_minus_R_C": paired(ra, rc)}
        if all("em" in r["none"] for r in rs):  # GSM8K answer accuracy (exact match of the final number)
            for cond in ("none", "copy", "act", "retrain"):
                p[f"em_{cond}_mean"], p[f"em_{cond}_sd"] = ms([r[cond]["em"] for r in rs])
            p["test_em_act_minus_copy"] = paired([r["act"]["em"] for r in rs], [r["copy"]["em"] for r in rs])
            gap = p["em_retrain_mean"] - p["em_none_mean"]
            p["em_recovery_reliable"] = gap > 0.02  # recovery on EM is meaningless when retraining adds ~nothing
            if p["em_recovery_reliable"]:
                p["R_C_em"] = (p["em_copy_mean"] - p["em_none_mean"]) / gap
                p["R_A_em"] = (p["em_act_mean"] - p["em_none_mean"]) / gap
        p["retrain_beats_copy_all_seeds"] = all(r["retrain"]["nll"] < r["copy"]["nll"] for r in rs)
        if not p["retrain_beats_copy_all_seeds"]:
            print(f"WARNING {name}: retraining did not beat copying on every seed (R > 1); check training")
        pairs[name] = p
        recov.append({"drift": name, "metric": "nll", "R_C": p["R_C_mean"], "R_A": p["R_A_mean"]})
    hdr = f"{'pair':<20} {'n':>3} {'R_C':>14} {'R_A':>14} {'R_A-R_C':>9} {'wins':>5} {'p(t)':>7} {'p(W)':>7} {'C_A/C_N':>8}"
    print(hdr)
    for name, p in pairs.items():
        t = p["test_R_A_minus_R_C"]
        print(f"{name:<20} {t['n']:>3} {p['R_C_mean']:7.3f}±{p['R_C_sd']:.3f} {p['R_A_mean']:7.3f}±{p['R_A_sd']:.3f} "
              f"{t['mean_diff']:+9.3f} {t['wins']:>2}/{t['n']:<2} {t.get('p_t', float('nan')):7.3g} "
              f"{t.get('p_wilcoxon', float('nan')):7.3g} {p['C_A_over_C_N_mean']:8.3f}")
        if "em_none_mean" in p:
            e = p["test_em_act_minus_copy"]
            print(f"{'':<20} EM none {p['em_none_mean']:.3f} copy {p['em_copy_mean']:.3f} act {p['em_act_mean']:.3f} "
                  f"retrain {p['em_retrain_mean']:.3f} | act-copy {e['mean_diff']:+.3f} p(t)={e.get('p_t', float('nan')):.3g}")
    return {"recovery": recov, "C_A_over_C_N": st.median(p["C_A_over_C_N_mean"] for p in pairs.values()),
            "pairs": pairs}


if __name__ == "__main__":
    s = summarize([json.load(open(f)) for f in sys.argv[1:]])
    json.dump(s, open("results/pairs_summary.json", "w"), indent=2, default=float)
