"""Build test-level tables from the Upworthy Research Archive.

Each test = one clickability_test_id with >=2 arms (packages). Truth = observed CTR.
Usage: python3 -I prep_data.py <exploratory.csv> <confirmatory.csv> <out_dir>
"""
import sys, math, json
import numpy as np, pandas as pd

MIN_IMPR = 1000


def build(path):
    d = pd.read_csv(path, low_memory=False)
    d = d.dropna(subset=["headline", "impressions", "clicks"])
    d = d[d.impressions >= MIN_IMPR].copy()
    d["excerpt"] = d["excerpt"].fillna("")
    tests = []
    for tid, g in d.groupby("clickability_test_id"):
        if len(g) < 2:
            continue
        # headline must differ across arms, otherwise text cannot identify the winner
        if g.headline.nunique() < len(g):
            continue
        arms = [
            dict(headline=r.headline.strip(), excerpt=str(r.excerpt).strip(),
                 impressions=int(r.impressions), clicks=int(r.clicks),
                 ctr=r.clicks / r.impressions)
            for r in g.itertuples()
        ]
        arms.sort(key=lambda a: -a["ctr"])
        a, b = arms[0], arms[1]
        p = (a["clicks"] + b["clicks"]) / (a["impressions"] + b["impressions"])
        se = math.sqrt(p * (1 - p) * (1 / a["impressions"] + 1 / b["impressions"]))
        z = (a["ctr"] - b["ctr"]) / se if se > 0 else 0.0
        # one-sided->two-sided p via normal cdf
        pval = math.erfc(abs(z) / math.sqrt(2))
        tests.append(dict(test_id=tid, test_week=int(g.test_week.iloc[0]), n_arms=len(arms),
                          arms=arms, z_best_vs_second=z, p_best_vs_second=pval,
                          decisive=bool(pval < 0.05)))
    return tests


if __name__ == "__main__":
    ex, co, out = sys.argv[1:4]
    for name, path in [("dev", ex), ("test", co)]:
        t = build(path)
        json.dump(t, open(f"{out}/{name}_tests.json", "w"))
        n = len(t)
        dec = sum(x["decisive"] for x in t)
        arms = np.mean([x["n_arms"] for x in t])
        print(f"{name}: {n} tests, {dec} decisive ({dec/n:.1%}), mean arms {arms:.2f}, weeks {min(x['test_week'] for x in t)}-{max(x['test_week'] for x in t)}")
