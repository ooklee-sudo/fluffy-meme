"""Decision-regret evaluation of twin-based screening policies on Upworthy A/B tests.

Truth     : observed CTR of each arm (restricted to 'decisive' tests: best vs second-best p<.05).
Decision  : for each test choose one arm to promote, or defer to a human A/B test (assumed to find
            the true winner at cost c).
Regret    : (best CTR - chosen CTR) / (best CTR - mean CTR)  -> 0 = oracle, 1 = random pick (per test,
            then averaged).  Human-test cost c is expressed in the same normalised unit
            (c=0.25: one human test costs a quarter of the average loss of picking at random).

Usage: python3 -I analyze.py <dev_tests.json> <test_tests.json> <dev_preds.jsonl> <test_preds.jsonl> <out_dir>
"""
import sys, json, collections
import numpy as np

rng = np.random.default_rng(0)

# Optional registered-eligibility filter (C2 exclusion rules): path to a JSON list of eligible test ids.
_E = __import__("os").environ.get("ELIGIBLE_IDS")
ELIG = set(json.load(open(_E))) if _E else None


def is_eligible(tid):
    return ELIG is None or tid in ELIG


# ---------------------------------------------------------------- data
def load_tests(path, ids=None):
    t = [x for x in json.load(open(path)) if x["decisive"] and is_eligible(x["test_id"])]
    if ids is not None:
        t = [x for x in t if x["test_id"] in ids]
    return {x["test_id"]: x for x in t}


def load_preds(path):
    raw = collections.defaultdict(list)
    n_all = collections.Counter()
    n_bad = collections.Counter()
    for line in open(path):
        r = json.loads(line)
        n_all[r["model"]] += 1
        if r["pred"] is None:
            n_bad[r["model"]] += 1
            continue
        raw[(r["model"], r["test_id"])].append(np.array(r["pred"], float))
    score = {k: np.mean(v, axis=0) for k, v in raw.items()}
    unusable = {m: n_bad[m] / n_all[m] for m in n_all}
    return score, unusable


def ctrs(t):
    return np.array([a["ctr"] for a in t["arms"]])


def norm_regret(t, i):
    c = ctrs(t)
    d = c.max() - c.mean()
    return (c.max() - c[i]) / d if d > 0 else 0.0


def excess(t, i):
    return float(ctrs(t).argmax() == i) - 1.0 / len(t["arms"])


def z(s):
    sd = s.std()
    return (s - s.mean()) / (sd if sd > 1e-9 else 1.0)


# ---------------------------------------------------------------- bootstrap helpers
def boot_ci(x, n=2000):
    x = np.asarray(x, float)
    if len(x) == 0:
        return (np.nan, np.nan)
    idx = rng.integers(0, len(x), (n, len(x)))
    m = x[idx].mean(1)
    return float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))


# ---------------------------------------------------------------- policies
def choice_from_score(tests, score):
    out = {}
    for tid, t in tests.items():
        s = score(tid)
        if s is not None:
            out[tid] = int(np.argmax(s))
    return out


def evaluate(tests, choice):
    ids = [i for i in choice if i in tests]
    reg = np.array([norm_regret(tests[i], choice[i]) for i in ids])
    exc = np.array([excess(tests[i], choice[i]) for i in ids])
    return ids, reg, exc


def main():
    dev_t, test_t, dev_p, test_p, out = sys.argv[1:6]
    dev_scores, dev_bad = load_preds(dev_p)
    test_scores, test_bad = load_preds(test_p)
    models = sorted({m for m, _ in test_scores})
    dev_ids = {i for _, i in dev_scores}
    test_ids = {i for _, i in test_scores}
    DEV, TEST = load_tests(dev_t, dev_ids), load_tests(test_t, test_ids)
    overlap = set(DEV) & set(TEST)
    if overlap and "--allow-overlap" not in sys.argv:
        raise SystemExit(f"dev/test overlap: {len(overlap)} tests (pass --allow-overlap only for debugging)")
    print(f"dev decisive tests {len(DEV)}, test decisive tests {len(TEST)}, models {len(models)}")
    res = {"n_dev": len(DEV), "n_test": len(TEST), "models": {}}

    # random-pick reference (analytic)
    print(f"random pick: normalised regret = 1.000, excess agreement = 0 by construction")

    # ---- per-model naive twin on test + validation on dev (Step 3)
    rows = []
    for m in models:
        d_ch = choice_from_score(DEV, lambda i: dev_scores.get((m, i)))
        t_ch = choice_from_score(TEST, lambda i: test_scores.get((m, i)))
        _, dreg, dexc = evaluate(DEV, d_ch)
        _, treg, texc = evaluate(TEST, t_ch)
        dlo, dhi = boot_ci(dexc)
        tlo, thi = boot_ci(texc)
        rows.append(dict(model=m, dev_excess=float(dexc.mean()), dev_lo=dlo, dev_hi=dhi,
                         test_excess=float(texc.mean()), test_lo=tlo, test_hi=thi,
                         test_regret=float(treg.mean()), dev_regret=float(dreg.mean()),
                         unusable=test_bad.get(m, 0), n=len(treg)))
    res["models"] = rows
    print("\nmodel                                dev_exc [CI]            test_exc [CI]          test_regret unusable")
    for r in rows:
        print(f"{r['model']:34s} {r['dev_excess']:+.3f} [{r['dev_lo']:+.3f},{r['dev_hi']:+.3f}]  "
              f"{r['test_excess']:+.3f} [{r['test_lo']:+.3f},{r['test_hi']:+.3f}]  {r['test_regret']:.3f}  {r['unusable']:.1%}")

    # ---- predictive validity of the validation battery (dev -> test)
    from scipy.stats import spearmanr
    dv = np.array([r["dev_excess"] for r in rows]); tv = np.array([r["test_excess"] for r in rows])
    rho, p = spearmanr(dv, tv)
    trust = np.array([r["dev_lo"] > 0 for r in rows])
    good = np.array([r["test_lo"] > 0 for r in rows])
    res["battery"] = dict(spearman=float(rho), p=float(p),
                          trusted=int(trust.sum()), n=len(rows),
                          false_trust=int((trust & ~good).sum()), false_reject=int((~trust & good).sum()))
    print(f"\nValidation battery (dev {len(DEV)} tests) -> deployment (test {len(TEST)} tests)")
    print(f"  Spearman(dev excess, test excess) = {rho:.2f} (p={p:.3f}, {len(rows)} models)")
    print(f"  gate 'dev CI lower bound > 0': trusted {trust.sum()}/{len(rows)}; "
          f"false-trust {res['battery']['false_trust']}, false-reject {res['battery']['false_reject']}")

    # ---- ensemble
    def ens(tests, scores):
        def f(i):
            v = [z(scores[(m, i)]) for m in models if (m, i) in scores]
            return np.mean(v, axis=0) if len(v) >= len(models) // 2 else None
        return f
    ens_dev, ens_test = ens(DEV, dev_scores), ens(TEST, test_scores)
    e_ch = choice_from_score(TEST, ens_test)
    _, ereg, eexc = evaluate(TEST, e_ch)
    print(f"\nensemble of {len(models)} models: test excess {eexc.mean():+.3f} CI {boot_ci(eexc)}, regret {ereg.mean():.3f}")
    res["ensemble"] = dict(test_excess=float(eexc.mean()), test_regret=float(ereg.mean()))

    # ---- non-LLM baselines trained on ALL dev tests (not just decisive)
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import Ridge
    all_dev = [x for x in json.load(open(dev_t))]  # includes non-decisive
    texts, ys = [], []
    for t in [x for x in all_dev if is_eligible(x["test_id"])]:
        c = ctrs(t); m_ = c.mean()
        for a in t["arms"]:
            texts.append(a["headline"] + " " + a["excerpt"]); ys.append(a["ctr"] / m_ - 1)
    vec = TfidfVectorizer(ngram_range=(1, 2), min_df=3, sublinear_tf=True)
    X = vec.fit_transform(texts)
    rid = Ridge(alpha=30.0).fit(X, ys)

    def bow(i):
        t = TEST[i]
        return rid.predict(vec.transform([a["headline"] + " " + a["excerpt"] for a in t["arms"]]))
    b_ch = choice_from_score(TEST, bow)
    _, breg, bexc = evaluate(TEST, b_ch)
    print(f"bag-of-words ridge trained on {sum(is_eligible(x["test_id"]) for x in all_dev)} dev tests: excess {bexc.mean():+.3f} CI {boot_ci(bexc)}, regret {breg.mean():.3f}")
    res["bow"] = dict(test_excess=float(bexc.mean()), test_regret=float(breg.mean()))

    def short(i):
        return -np.array([len(a["headline"]) for a in TEST[i]["arms"]], float)
    s_ch = choice_from_score(TEST, short)
    _, sreg, sexc = evaluate(TEST, s_ch)
    print(f"shortest-headline heuristic: excess {sexc.mean():+.3f}, regret {sreg.mean():.3f}")
    res["short"] = dict(test_excess=float(sexc.mean()), test_regret=float(sreg.mean()))

    # ---- selective prediction (confidence = top-1 minus top-2 score gap), tau tuned on dev
    def gaps(tests, scorefn):
        g = {}
        for i in tests:
            s = scorefn(i)
            if s is None:
                continue
            o = np.sort(s)[::-1]
            g[i] = float(o[0] - o[1])
        return g
    sel = {}
    for name, fn_dev, fn_test in [("ensemble", ens_dev, ens_test)]:
        gd, gt = gaps(DEV, fn_dev), gaps(TEST, fn_test)
        ch_d = choice_from_score(DEV, fn_dev); ch_t = choice_from_score(TEST, fn_test)
        qs = np.linspace(0, 0.9, 10)  # fraction deferred
        curve = []
        for q in qs:
            tau = np.quantile(list(gd.values()), q)
            ids = [i for i in ch_t if i in gt]
            kept = [i for i in ids if gt[i] >= tau]
            reg_kept = np.array([norm_regret(TEST[i], ch_t[i]) for i in kept])
            n = len(ids)
            defer_frac = 1 - len(kept) / n
            curve.append(dict(q=float(q), defer=defer_frac, regret_trusted=float(reg_kept.mean()),
                              regret_total=float(reg_kept.sum() / n)))
        sel[name] = curve
    res["selective"] = sel
    print("\nselective ensemble: defer fraction -> (mean regret among trusted, regret per test counting deferred as 0)")
    for c in sel["ensemble"]:
        print(f"  defer {c['defer']:.2f}: trusted regret {c['regret_trusted']:.3f}, total regret/test {c['regret_total']:.3f}")

    # ---- cost-weighted policy comparison: J(c) = regret + c * deferred fraction
    cs = [0.05, 0.1, 0.25, 0.5, 0.75, 1.0]
    best_model_dev = max(rows, key=lambda r: r["dev_excess"])["model"]
    avg_model_regret = float(np.mean([r["test_regret"] for r in rows]))
    bm = [r for r in rows if r["model"] == best_model_dev][0]
    oracle_model = min(rows, key=lambda r: r["test_regret"])
    table = []
    for c in cs:
        # selective: choose defer fraction minimising dev-tuned cost -> evaluated on test; tuned on dev curve
        gd, gt = gaps(DEV, ens_dev), gaps(TEST, ens_test)
        ch_d = choice_from_score(DEV, ens_dev); ch_t = choice_from_score(TEST, ens_test)
        best = None
        for q in np.linspace(0, 1.0, 21):
            tau = np.quantile(list(gd.values()), q) if q < 1 else np.inf
            idsd = [i for i in ch_d if i in gd]
            costd = np.mean([c if gd[i] < tau else norm_regret(DEV[i], ch_d[i]) for i in idsd])
            if best is None or costd < best[0]:
                best = (costd, tau, q)
        tau = best[1]
        idst = [i for i in ch_t if i in gt]
        cost_sel = float(np.mean([c if gt[i] < tau else norm_regret(TEST[i], ch_t[i]) for i in idst]))
        defer_sel = float(np.mean([gt[i] < tau for i in idst]))
        # model-level gate (Step 3): trust best-on-dev model only if its dev CI excludes 0, else defer all
        gate_trusts = bm["dev_lo"] > 0
        cost_gate = bm["test_regret"] if gate_trusts else c
        table.append(dict(c=c, all_human=c, random_pick=1.0,
                          naive_mean_model=avg_model_regret, naive_best_dev_model=bm["test_regret"],
                          naive_ensemble=float(ereg.mean()), bow=float(breg.mean()),
                          protocol_model_gate=cost_gate, protocol_selective=cost_sel,
                          selective_defer_frac=defer_sel,
                          oracle_model_hindsight=oracle_model["test_regret"]))
    res["cost_table"] = table
    print(f"\nbest model on dev: {best_model_dev} (dev CI lower bound {bm['dev_lo']:+.3f}); "
          f"best in hindsight: {oracle_model['model']}")
    print("Expected cost per test (regret + c x deferral), lower is better")
    keys = ["all_human", "random_pick", "naive_mean_model", "naive_best_dev_model", "naive_ensemble", "bow",
            "protocol_model_gate", "protocol_selective"]
    print("  c     " + " ".join(f"{k[:14]:>14s}" for k in keys) + "   defer%")
    for r in table:
        print(f"  {r['c']:.2f}  " + " ".join(f"{r[k]:14.3f}" for k in keys) + f"   {r['selective_defer_frac']:.0%}")

    # ---- staleness: validate old version, deploy new version
    pairs = [("openai/gpt-5.6-luna", "openai/gpt-6-luna"),
             ("deepseek/deepseek-v4-flash-0731", "deepseek/deepseek-v4.1-flash"),
             ("qwen/qwen3.7-flash", "qwen/qwen3.8-flash")]
    st = []
    M = {r["model"]: r for r in rows}
    print("\nStaleness (validate old version on dev, deploy new version on test):")
    for old, new in pairs:
        if old in M and new in M:
            stale_trust = M[old]["dev_lo"] > 0
            new_ok = M[new]["test_lo"] > 0
            st.append(dict(old=old, new=new, old_dev_excess=M[old]["dev_excess"], new_dev_excess=M[new]["dev_excess"],
                           old_test_excess=M[old]["test_excess"], new_test_excess=M[new]["test_excess"],
                           stale_gate_trusts=bool(stale_trust), new_version_valid=bool(new_ok)))
            print(f"  {old} -> {new}: old dev {M[old]['dev_excess']:+.3f}, new dev {M[new]['dev_excess']:+.3f}; "
                  f"old test {M[old]['test_excess']:+.3f}, new test {M[new]['test_excess']:+.3f}")
    res["staleness"] = st

    json.dump(res, open(f"{out}/regret_summary.json", "w"), indent=1)

    # ---- figure
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(6.2, 4.2))
    cur = sel["ensemble"]
    ax.plot([c["defer"] for c in cur], [c["regret_total"] for c in cur], "o-", label="Ensemble twin, confidence-gated deferral")
    ax.plot([0, 1], [float(ereg.mean()), 0], "k--", lw=1, label="Random deferral (same ensemble)")
    ax.scatter([0] * len(rows), [r["test_regret"] for r in rows], c="tab:gray", s=18, label="Single models, naive (each dot a model)")
    ax.scatter([0], [float(breg.mean())], c="tab:red", marker="s", label="Bag-of-words (dev-trained)")
    ax.set_xlabel("Share of tests deferred to a human A/B test")
    ax.set_ylabel("Normalised regret per test\n(1 = random pick)")
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(f"{out}/regret_frontier.png", dpi=200)


if __name__ == "__main__":
    main()
