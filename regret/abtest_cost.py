"""Realistic cost model: human A/B tests are noisy and consume traffic.

For each test with arms p_a (true CTR := observed CTR on decisive tests) and total traffic N:
  * choose a set S of arms to test with humans (all arms, or the top-m arms by a screening signal)
  * spend a fraction rho of N on the test, split equally over S (n = rho*N/|S| impressions per arm);
    clicks ~ Binomial(n, p_a); commit the remaining (1-rho)*N to the observed winner
  * rho = 0 means no human test: promote the screening signal's top arm directly.
Loss (clicks) = rho*N * mean_{a in S}(p* - p_a) + (1-rho)*N * (p* - p_chosen), normalised by the loss of
promoting a random arm to all N impressions: N * (p* - mean p). 1 = random, 0 = oracle.

Usage: python3 -I abtest_cost.py <dev_tests.json> <test_tests.json> <dev_preds.jsonl> <test_preds.jsonl> <out_json> [shrink]
  shrink (default 1.0): multiply each arm's deviation from the test mean by this factor (sensitivity to winner's curse).
"""
import sys, json
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import analyze as A

rng = np.random.default_rng(3)
R = 300
NS = [5_000, 20_000, 100_000, 500_000]
RHOS = [0.0, 0.02, 0.05, 0.1, 0.2, 0.4]


def signals(DEV, TEST, ds, ts, dev_t):
    models = sorted({m for m, _ in ts})
    sig = {}
    sig["ensemble"] = {i: np.mean([A.z(ts[(m, i)]) for m in models], axis=0) for i in TEST}
    sig["dev_selected(qwen3.8)"] = {i: ts[("qwen/qwen3.8-flash", i)] for i in TEST}
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import Ridge
    texts, ys = [], []
    for t in [x for x in json.load(open(dev_t)) if A.is_eligible(x["test_id"])]:
        c = A.ctrs(t); mu = c.mean()
        for a in t["arms"]:
            texts.append(a["headline"] + " " + a["excerpt"]); ys.append(a["ctr"] / mu - 1)
    vec = TfidfVectorizer(ngram_range=(1, 2), min_df=3, sublinear_tf=True)
    rid = Ridge(alpha=30.0).fit(vec.fit_transform(texts), ys)
    sig["bag_of_words"] = {i: rid.predict(vec.transform([a["headline"] + " " + a["excerpt"] for a in TEST[i]["arms"]]))
                           for i in TEST}
    sig["random"] = {i: rng.random(len(TEST[i]["arms"])) for i in TEST}
    sig["none(test all arms)"] = None
    return sig


def loss_for_test(p, order, m, N, rho):
    """Normalised loss for one test; order = arms ranked by the signal (None = all arms)."""
    k = len(p); pstar = p.max(); d = pstar - p.mean()
    if d <= 0:
        return 0.0
    S = np.arange(k) if order is None else order[:min(m, k)]
    if rho == 0.0:
        if order is None:      # no test and no signal -> random promotion
            return 1.0
        return (pstar - p[order[0]]) / d
    ps = p[S]; n = max(int(round(rho * N / len(S))), 1)
    clicks = rng.binomial(n, ps, size=(R, len(S))) + rng.random((R, len(S))) * 1e-6
    chosen = ps[clicks.argmax(1)]
    explore = rho * np.mean(pstar - ps)
    exploit = (1 - rho) * np.mean(pstar - chosen)
    return (explore + exploit) / d


def main():
    dev_t, test_t, dev_p, test_p, out = sys.argv[1:6]
    shrink = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
    ds, _ = A.load_preds(dev_p); ts, _ = A.load_preds(test_p)
    DEV = A.load_tests(dev_t, {i for _, i in ds}); TEST = A.load_tests(test_t, {i for _, i in ts})
    min_arms = int(__import__("os").environ.get("MIN_ARMS", "2"))
    ids = sorted(i for i in TEST if len(TEST[i]["arms"]) >= min_arms)
    print(f"tests with >= {min_arms} arms: {len(ids)}")
    sig = signals(DEV, TEST, ds, ts, dev_t)
    P = {}
    for i in ids:
        c = A.ctrs(TEST[i]); P[i] = c.mean() + shrink * (c - c.mean())
    policies = []  # (label, signal, m)
    policies.append(("none(test all arms)", "none(test all arms)", None))
    for s in ["ensemble", "dev_selected(qwen3.8)", "bag_of_words", "random"]:
        for m in (1, 2, 3):
            if m == 1:
                policies.append((f"{s} -> promote top-1", s, 1))
            else:
                policies.append((f"{s} -> test top-{m}", s, m))
    res = {}
    for N in NS:
        res[N] = {}
        for label, s, m in policies:
            best = None
            for rho in RHOS:
                if m == 1 and rho > 0:
                    continue  # top-1 means no human test
                if m is None and rho == 0:
                    continue
                L = np.array([loss_for_test(P[i], None if sig[s] is None else np.argsort(-sig[s][i]), m, N, rho)
                              for i in ids])
                if best is None or L.mean() < best[0].mean():
                    best = (L, rho)
            res[N][label] = best
    # report
    print(f"shrink={shrink}, min_arms={min_arms}; normalised loss (random=1, oracle=0), best traffic share rho per policy\n")
    out_json = {}
    for N in NS:
        print(f"== N = {N:,} impressions per test")
        rows = sorted(res[N].items(), key=lambda kv: kv[1][0].mean())
        base = res[N]["none(test all arms)"][0]
        out_json[N] = {}
        for label, (L, rho) in rows:
            d = L - base
            bm = d[rng.integers(0, len(d), (2000, len(d)))].mean(1)
            print(f"  {label:36s} loss {L.mean():.3f}  rho*={rho:<4}  vs human-only: {d.mean():+.3f} [{np.percentile(bm,2.5):+.3f},{np.percentile(bm,97.5):+.3f}]")
            out_json[N][label] = dict(loss=float(L.mean()), rho=rho, diff_vs_human_only=float(d.mean()),
                                      lo=float(np.percentile(bm, 2.5)), hi=float(np.percentile(bm, 97.5)))
        print()
    json.dump(out_json, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
