"""Run every analysis and write tables to data/results/.

  python analyze.py --reps 500 --jobs 4

Intervals are 95% percentile intervals from a Bayesian bootstrap that redraws applicants and
source passages and refits everything: human models, machine models, scaling and floors.
"""
import argparse
import concurrent.futures as cf
import json
import multiprocessing as mp
import pathlib

import estimate as E  # sets BLAS threads before numpy loads
import numpy as np
import pandas as pd

import config as C
import generate

_D = None


def load(apps, manifest):
    r = pd.DataFrame([x for x in generate.read(manifest) if not x["mode"].startswith("prep_") and x.get("finish") != "error"])
    r["era"] = [C.GENERATORS.get(m, {}).get("era", e) for m, e in zip(r.model, r.era)]
    return pd.read_pickle(apps), r.drop_duplicates(["source", "model", "mode"], keep="last")


def main_eras(rew):
    """Eras of the main machine model; all of them if none matches (synthetic data)."""
    return [e for e in sorted(rew.era.unique()) if e in C.MAIN_ERAS] or None


def quantities(S, full=True):
    """All point estimates for one set of weights, as {(table, row, column): value}."""
    D, d, o = S.D, S.D.d, {}
    post_main = (d.main & d.post).to_numpy()
    n = d.period[d.main].value_counts()                  # a few originals have decades-old dates
    periods = sorted(n.index[n >= 200])
    last = periods[-1]
    late = (d.main & (d.period == last)).to_numpy()
    o["main", "all post-release", "share"] = S.mean(post_main)
    o["main", f"latest period {last}", "share"] = S.mean(late)
    # Written before the release, published after it: must be zero if topics have not drifted.
    o["main", "placebo: filed before, published after", "share"] = S.mean(
        (d.original & ~d.base & (d.filed <= C.CHATGPT)).to_numpy())
    o["break", "constant null", "month"] = E.kink_date(S, "constant")
    o["break", "linear null", "month"] = E.kink_date(S, "linear")
    if not full:
        return o
    for p in periods:
        o["priority_period", p, "share"] = S.mean((d.main & (d.period == p)).to_numpy())
    for t in sorted(d.type.unique()):
        g = ((d.type == t) & ~d.base).to_numpy()
        o["type", t, "share, published after release"] = S.mean(g)
        o["type", t, "share, earliest date after release"] = S.mean(g & (d.post & (d.earliest <= D.last)).to_numpy())
    for q in sorted(d.fq.unique()):
        o["filing_quarter", q, "all types"] = S.mean((d.fq == q).to_numpy())
        o["filing_quarter", q, "originals"] = S.mean(((d.fq == q) & d.original).to_numpy())
    for w in sorted(d["pub"].unique()):
        o["publication_week", w, "all types"] = S.mean((d["pub"] == w).to_numpy())
        o["publication_week", w, "originals"] = S.mean(((d["pub"] == w) & d.original).to_numpy())
    for (kind, name), v in E.adjusted(S).items():
        o["subgroup", name, kind] = v
    rho = {m: S.rho(m) for m in C.POLISH_MODES}
    for m, v in rho.items():
        o["polish_response", m, "rho"] = v
    top = np.nanmax(list(rho.values()))
    for label, g in (("all post-release", post_main), (f"latest period {last}", late)):
        v = S.mean(g)
        o["polishing", label, "upper bound (no polishing)"] = v
        o["polishing", label, "lower bound (any polishing)"] = max(0, (v - top) / (1 - top))
        for m, r in rho.items():
            o["polishing", label, f"{m} share needed without drafting"] = v / r if r > 0 else np.nan
        for m in ("polish_medium", "polish_heavy"):     # light polishing leaves almost no trace
            if np.isfinite(rho[m]):
                o["polishing", label, f"mixture, {m}: drafted"], o["polishing", label, f"mixture, {m}: polished"] = S.three(g, m)
        o["likelihood", label, "raw"], o["likelihood", label, "calibrated"] = S.naive(g)
    for m in D.gen_names:
        o["detection", m, "response"] = S.detection(m)
    return o


def _rep(a):
    seed, full = a
    rng = np.random.default_rng([20261224, seed])
    wd = rng.exponential(size=_D.dc.max() + 1)[_D.dc]
    wm = rng.exponential(size=_D.mc.max() + 1)[_D.mc]
    return quantities(E.Scores(_D, wd, wm), full)


def bootstrap(D, reps, jobs, full=True):
    global _D
    _D = D
    S = E.Scores(D)
    point = quantities(S, full)
    with cf.ProcessPoolExecutor(jobs, mp_context=mp.get_context("fork")) as ex:
        B = pd.DataFrame(list(ex.map(_rep, [(s, full) for s in range(reps)])))
    rows = []
    for k, v in point.items():
        b = B[k].to_numpy(float) if k in B else np.array([])
        lo, hi = np.nanpercentile(b, [2.5, 97.5]) if np.isfinite(b).any() else (np.nan, np.nan)
        rows.append((*k, v, lo, hi))
    r = pd.DataFrame(rows, columns=["table", "row", "column", "estimate", "low", "high"])
    m = (r.table == "break")
    r[["estimate", "low", "high"]] = r[["estimate", "low", "high"]].astype(object)
    r.loc[m, ["estimate", "low", "high"]] = r.loc[m, ["estimate", "low", "high"]].map(E.month_name)
    return S, r


def specs(D):
    """Robustness checks, all on the current sample."""
    weeks = sorted(D.d["pub"][D.d.base].unique())
    eras = sorted(D.m.era.unique())
    s = {"vocabulary 300 (mostly function words)": dict(vocab=300), "vocabulary 150": dict(vocab=150),
         "second random passage": dict(passage="b"), "strata by location only": dict(cpc_strata=False),
         "topic words kept": dict(topic_ratio=None)}
    s["generators of all eras"] = dict(eras=eras)
    s |= {f"generators of {e} only": dict(eras=[e]) for e in eras}
    s |= {f"without baseline week {w}": dict(drop_week=w) for w in weeks}
    return s


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apps", default="data/apps.pkl")
    ap.add_argument("--manifest", default="data/manifest.jsonl")
    ap.add_argument("--out", default="data/results")
    ap.add_argument("--reps", type=int, default=500)
    ap.add_argument("--robust-reps", type=int, default=200)
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    apps, rew = load(a.apps, a.manifest)

    D = E.Data(apps, rew, eras=main_eras(rew))
    S, r = bootstrap(D, a.reps, a.jobs)
    for t, g in r.groupby("table", sort=False):
        g.drop(columns="table").to_csv(out / f"{t}.csv", index=False)
    breaks = pd.DataFrame([E.sup_test(S, n, m) for n, m in (("linear", C.MIN_SLOPE), ("linear", 0), ("constant", 0))])
    breaks.to_csv(out / "break_test.csv", index=False)
    D.yield_.rename("share of rewrites long enough").to_csv(out / "rewrite_yield.csv")
    D.d.groupby(["type", "base"]).size().unstack(fill_value=0).to_csv(out / "sample_by_type.csv")
    json.dump(dict(documents=len(D.d), too_short=D.n_short, rewrites=len(D.m), vocabulary=len(D.vocab), topic_words_dropped=D.n_topic,
                   latest_supported_priority_date=D.last, main_sample=int(D.d.main.sum()), reps=a.reps),
              open(out / "run.json", "w"), indent=1)
    print(r[r.table.isin(["main", "break", "polishing"])].to_string(index=False), "\n", breaks.to_string(index=False), flush=True)

    rows, det = [], []
    for name, kw in specs(D).items():
        D2 = E.Data(apps, rew, **{"eras": main_eras(rew), **kw})
        S2, r2 = bootstrap(D2, a.robust_reps, a.jobs, full=False)
        t = E.sup_test(S2)
        rows.append(r2.assign(specification=name))
        rows.append(pd.DataFrame([dict(specification=name, table="break", row="p, slope increase above margin", column="p", estimate=t["p"])]))
        if "eras" in kw and len(kw["eras"]) == 1:                    # does a detector built on one era see the others?
            det += [dict(trained_on=kw["eras"][0], generator=g, response=S2.detection(g)) for g in D2.gen_names]
        print("done:", name, flush=True)
    if rows:
        pd.concat(rows)[["specification", "table", "row", "column", "estimate", "low", "high"]].to_csv(out / "robustness.csv", index=False)
        pd.DataFrame(det).to_csv(out / "detection_across_eras.csv", index=False)


if __name__ == "__main__":
    main()
