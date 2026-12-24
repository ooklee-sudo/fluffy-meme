"""Repeat the synthetic experiment and report bias and interval coverage against the known labels.

  python coverage.py --seeds 16 --jobs 4
"""
import argparse
import concurrent.futures as cf
import glob
import os
import tempfile

import estimate as E
import numpy as np
import pandas as pd

import analyze
import generate
import parse
import simulate


def world(seed, peak, polished, per_week, folder, drift=0.15, **spec):
    W = simulate.build(folder, per_week=per_week, peak=peak, polished=polished, seed=seed, drift=drift)
    rows = [r for f in sorted(glob.glob(folder + "/raw/*.zip")) for r in map(parse.parse, parse.documents(f)) if r]
    df = pd.DataFrame(rows)
    df["size"] = np.where(df.org.str.startswith("BIG"), "large", "small")
    df.to_pickle(folder + "/apps.pkl")
    generate.select(argparse.Namespace(apps=folder + "/apps.pkl", n=150, sources=folder + "/s.jsonl"))
    simulate.rewrites(W, folder + "/s.jsonl", folder + "/m.jsonl")
    apps, rew = analyze.load(folder + "/apps.pkl", folder + "/m.jsonl")
    lab = pd.read_csv(folder + "/truth.csv", dtype={"id": str}).set_index("id").label
    D = E.Data(apps, rew, **spec)
    return D, D.d.id.map(lab).to_numpy()


def one(a):
    seed, peak, polished, per_week, reps = a
    with tempfile.TemporaryDirectory() as t:
        D, lab = world(seed, peak, polished, per_week, t)
    S, d = E.Scores(D), D.d
    post = (d.main & d.post).to_numpy()
    late = (d.main & (d.period == d.period[d.main].max())).to_numpy()

    def q(S):
        j = E.adjusted(S)
        return [S.mean(post), S.mean(late), j["joint", "location: US - nonUS"], j["joint", "size: small - large"],
                S.three(post, "polish_medium")[0]]
    est = np.array(q(S))
    B = []
    for r in range(reps):
        g = np.random.default_rng([seed, r])
        B.append(q(E.Scores(D, g.exponential(size=D.dc.max() + 1)[D.dc], g.exponential(size=D.mc.max() + 1)[D.mc])))
    B = np.array(B)
    p = E.sup_test(S, reps=499)["p"]
    drafted = (lab == "D").astype(float)
    S.y0 = drafted                                   # the same regression on the true labels
    j = E.adjusted(S)
    truth = [drafted[post].mean(), drafted[late].mean(), j["joint", "location: US - nonUS"],
             j["joint", "size: small - large"], drafted[post].mean()]
    lo, hi, sd = *np.percentile(B, [2.5, 97.5], axis=0), B.std(0)
    names = ["share, post-release", "share, latest period", "adjusted location", "adjusted size", "mixture, drafted"]
    return pd.DataFrame(dict(seed=seed, quantity=names, truth=truth, estimate=est, lo=lo, hi=hi, sd=sd, p=p))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seeds", type=int, default=16)
    ap.add_argument("--first-seed", type=int, default=100)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--reps", type=int, default=40)
    ap.add_argument("--per-week", type=int, default=400)
    ap.add_argument("--peak", type=float, default=0.10)
    ap.add_argument("--polished", type=float, default=0.0)
    a = ap.parse_args()
    with cf.ProcessPoolExecutor(a.jobs) as ex:
        r = pd.concat(ex.map(one, [(a.first_seed + s, a.peak, a.polished, a.per_week, a.reps) for s in range(a.seeds)]))
    r["bias"] = r.estimate - r.truth
    r["cover_percentile"] = (r.lo <= r.truth) & (r.truth <= r.hi)
    r["cover_normal"] = r.bias.abs() <= 1.96 * r.sd
    t = r.groupby("quantity", sort=False).agg(truth=("truth", "mean"), estimate=("estimate", "mean"), bias=("bias", "mean"),
                                              rmse=("bias", lambda x: np.sqrt((x ** 2).mean())), boot_sd=("sd", "mean"),
                                              cover_percentile=("cover_percentile", "mean"), cover_normal=("cover_normal", "mean"))
    print(t.round(4).to_string())
    print("break test rejects at 5%:", (r.groupby("seed").p.first() < .05).mean())


if __name__ == "__main__":
    main()
