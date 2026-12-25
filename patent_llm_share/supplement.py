"""Additional results for the paper: partly rewritten drafts, held-out generators, location within
application types, and descriptive tables.

  python supplement.py --manifest data/manifest.jsonl --out data/results --reps 100 --jobs 4
"""
import argparse
import concurrent.futures as cf
import json
import multiprocessing as mp
import pathlib
import random

import analyze
import estimate as E
import numpy as np
import pandas as pd

import config as C
import text as T

SHARES = (25, 50, 75)
_D = _A = None


def splice(rew, sources, eras):
    """Drafts in which a random share of the sentences is replaced by sentences of the human source."""
    human = {s["source"]: T._SENT.split(s["passage"]) for s in map(json.loads, open(sources))}
    rows = []
    for q in rew[rew["mode"].isin(C.DRAFT_MODES) & rew.era.isin(eras)].itertuples():
        s = T._SENT.split(T.normalize(q.output))
        for f in SHARES:
            g = random.Random(f"{q.source}|{q.model}|{q.mode}|{f}")
            swap = set(g.sample(range(len(s)), round(f / 100 * len(s))))
            h = iter(human[q.source] * (1 + len(s) // len(human[q.source])))
            rows.append(dict(source=q.source, model=q.model, mode=f"splice{f}", era="splice", finish="stop",
                             output=" ".join(next(h) if i in swap else x for i, x in enumerate(s))))
    return pd.concat([rew, pd.DataFrame(rows)], ignore_index=True)


def location(S, types, controls):
    """US minus non-US difference in the post-release change, within some application types."""
    d = S.D.d
    i = np.flatnonzero((d.main & d.type.isin(types)).to_numpy())
    d = d.iloc[i]
    post, us = d.post.to_numpy(float), (d["loc"] == "US").to_numpy(float)
    cols = [us] + [(d[c] == v).to_numpy(float) for c in controls for v in sorted(d[c].unique())[1:]]
    A = np.c_[pd.get_dummies(d.period).to_numpy(float), np.array(cols).T, np.array(cols).T * post[:, None]]
    w = S.wd[i]
    b = np.linalg.lstsq(A.T @ (A * w[:, None]), A.T @ (w * S.y0[i]), rcond=None)[0]
    return b[-len(cols)]


def quantities(S):
    D, d, o = S.D, S.D.d, {}
    for f in SHARES:
        w = D.gen_weights(S.wm, (D.m["mode"] == f"splice{f}").to_numpy())
        o["partly_human", f"{f}% of sentences human", "response"] = np.average(S.ym, weights=w)
    main, last = d.main & d.post, d.main & (d.period == sorted(d.period[d.main].unique())[-1])
    for lab, g in (("post-release", main), ("latest period", last)):
        for c in ("loc", "size", "cpc", "type"):
            for v in sorted(d[c][g].unique()):
                o["group_level", f"{c}: {v}", lab] = S.mean((g & (d[c] == v)).to_numpy())
        for t in C.ORIGINAL:
            for v in ("US", "nonUS"):
                o["group_level", f"{t} x {v}", lab] = S.mean((g & (d.type == t) & (d["loc"] == v)).to_numpy())
    ctl = ["size", "cpc"]
    o["location", "all originals, size and CPC controlled", "US - nonUS"] = location(S, C.ORIGINAL, ctl)
    o["location", "all originals, size, CPC and type controlled", "US - nonUS"] = location(S, C.ORIGINAL, ctl + ["type"])
    for t in C.ORIGINAL:
        o["location", f"{t} only, size and CPC controlled", "US - nonUS"] = location(S, [t], ctl)
    return o


def _rep(seed):
    rng = np.random.default_rng([20261225, seed])
    return quantities(E.Scores(_D, rng.exponential(size=_D.dc.max() + 1)[_D.dc], rng.exponential(size=_D.mc.max() + 1)[_D.mc]))


def _heldout(model):
    apps, rew, eras = _A
    gens = [g for g in sorted(rew[rew.era.isin(eras)].model.unique()) if g != model]
    return dict(generator=model, response_when_left_out=E.Scores(E.Data(apps, rew, eras=eras, generators=gens)).detection(model))


def main():
    global _D, _A
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--apps", default="data/apps.pkl")
    ap.add_argument("--manifest", default="data/manifest.jsonl")
    ap.add_argument("--sources", default="data/sources.jsonl")
    ap.add_argument("--out", default="data/results")
    ap.add_argument("--reps", type=int, default=100)
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    apps, rew = analyze.load(a.apps, a.manifest)
    eras = analyze.main_eras(rew)
    _A, _D = (apps, rew, eras), E.Data(apps, splice(rew, a.sources, eras), eras=eras)
    point, d = quantities(E.Scores(_D)), _D.d
    fork = mp.get_context("fork")
    with cf.ProcessPoolExecutor(a.jobs, mp_context=fork) as ex:
        B = pd.DataFrame(list(ex.map(_rep, range(a.reps))))
    rows = [(*k, v, *np.nanpercentile(B[k], [2.5, 97.5])) for k, v in point.items()]
    pd.DataFrame(rows, columns=["table", "row", "column", "estimate", "low", "high"]).to_csv(out / "supplement.csv", index=False)
    for c in ("loc", "size", "cpc", "type"):
        print(pd.crosstab(d[c], [d.main & d.post, d.period == "2025H1"], margins=True)[lambda x: x.columns], flush=True)
    d.groupby(["pub", "original"]).size().unstack().to_csv(out / "sample_by_week.csv")
    d[d.main].groupby("period").size().rename("originals").to_csv(out / "sample_by_period.csv")
    pd.crosstab([d["loc"][d.main & d.post]], [d.type[d.main & d.post]]).to_csv(out / "sample_location_type.csv")
    t = rew.groupby("mode").overlap8.describe(percentiles=[.5, .95])
    t.to_csv(out / "overlap.csv")
    with cf.ProcessPoolExecutor(min(a.jobs, 2), mp_context=fork) as ex:       # each builds its own matrices
        pd.DataFrame(list(ex.map(_heldout, sorted(rew[rew.era.isin(eras)].model.unique())))).to_csv(out / "held_out.csv", index=False)


if __name__ == "__main__":
    main()
