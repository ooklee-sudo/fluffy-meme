"""Paired bootstrap (over tests) for the key policy comparisons in analyze.py.
Usage: python3 -I paired.py <dev_tests.json> <test_tests.json> <dev_preds.jsonl> <test_preds.jsonl>
"""
import sys, json
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import analyze as A

rng = np.random.default_rng(1)
dev_t, test_t, dev_p, test_p = sys.argv[1:5]
ds, _ = A.load_preds(dev_p); ts, _ = A.load_preds(test_p)
models = sorted({m for m, _ in ts})
DEV = A.load_tests(dev_t, {i for _, i in ds}); TEST = A.load_tests(test_t, {i for _, i in ts})
ids = sorted(TEST)

def reg(fn):
    return np.array([A.norm_regret(TEST[i], int(np.argmax(fn(i)))) for i in ids])

R = {m: reg(lambda i, m=m: ts[(m, i)]) for m in models}
ens = lambda i: np.mean([A.z(ts[(m, i)]) for m in models], axis=0)
R["ensemble"] = reg(ens)
# bag-of-words baseline (same construction as analyze.py)
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import Ridge
texts, ys = [], []
for t in [x for x in json.load(open(dev_t)) if A.is_eligible(x["test_id"])]:
    c = A.ctrs(t); mu = c.mean()
    for a in t["arms"]:
        texts.append(a["headline"] + " " + a["excerpt"]); ys.append(a["ctr"] / mu - 1)
vec = TfidfVectorizer(ngram_range=(1, 2), min_df=3, sublinear_tf=True); X = vec.fit_transform(texts)
rid = Ridge(alpha=30.0).fit(X, ys)
R["bow"] = reg(lambda i: rid.predict(vec.transform([a["headline"] + " " + a["excerpt"] for a in TEST[i]["arms"]])))
R["mean_model"] = np.mean([R[m] for m in models], axis=0)
dev_exc = {}
for m in models:
    v = [A.excess(DEV[i], int(np.argmax(ds[(m, i)]))) for i in DEV if (m, i) in ds]
    dev_exc[m] = float(np.mean(v))
SEL = max(dev_exc, key=dev_exc.get)                      # chosen on the validation sample
BEST = min(models, key=lambda m: R[m].mean())             # best in hindsight on the held-out tests
print(f"{len(ids)} held-out tests; validation tests {len(DEV)}; dev-selected = {SEL}; hindsight best = {BEST}\n")

def paired(a, b, label):
    d = a - b
    idx = rng.integers(0, len(d), (4000, len(d)))
    bm = d[idx].mean(1)
    print(f"{label:55s} diff {d.mean():+.3f}  95% CI [{np.percentile(bm,2.5):+.3f}, {np.percentile(bm,97.5):+.3f}]")

print("Normalised regret difference (negative = first policy better)")
paired(R["bow"], R[SEL], "BoW - dev-selected model")
paired(R["bow"], R["mean_model"], "BoW - average single model")
paired(R["bow"], R["ensemble"], "BoW - 12-model ensemble")
paired(R[SEL], R["mean_model"], "dev-selected - average model (value of dev selection)")
paired(R["ensemble"], R[SEL], "ensemble - dev-selected model")
paired(R[SEL], R[BEST], "dev-selected - hindsight-best model")

# selective deferral vs random deferral at tau fixed from dev quantile
def gaps(tests, scores):
    out = {}
    for i in tests:
        v = [A.z(scores[(m, i)]) for m in models if (m, i) in scores]
        if len(v) >= len(models) // 2:
            o = np.sort(np.mean(v, axis=0))[::-1]; out[i] = o[0] - o[1]
    return out
gd, gt = gaps(DEV, ds), gaps(TEST, ts)
print("\nSelective deferral vs random deferral (tau from dev quantile), total regret per test")
for q in [0.3, 0.5, 0.7]:
    tau = np.quantile(list(gd.values()), q)
    keep = np.array([gt[i] >= tau for i in ids])
    sel = R["ensemble"] * keep
    # random deferral with same expected defer fraction: regret * keep-rate
    rnd = R["ensemble"] * keep.mean()
    paired(sel, rnd, f"defer~{1-keep.mean():.0%}: selective - random deferral")
