"""Persona vs no-persona on the same held-out tests (paired bootstrap over tests).
Usage: python3 -I persona_compare.py <test_tests.json> <nopersona_preds.jsonl> <persona_preds.jsonl>"""
import sys, json
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import analyze as A

rng = np.random.default_rng(5)
test_t, np_p, p_p = sys.argv[1:4]
nps, np_bad = A.load_preds(np_p); ps, p_bad = A.load_preds(p_p)
models = sorted({m for m, _ in ps})
TEST = A.load_tests(test_t, {i for _, i in ps})
ids = sorted(i for i in TEST if all((m, i) in ps and (m, i) in nps for m in models))
print(f"{len(ids)} tests, {len(models)} models (same tests, same models, same draws)\n")

def per_test(scores, m):
    reg = np.array([A.norm_regret(TEST[i], int(np.argmax(scores[(m, i)]))) for i in ids])
    exc = np.array([A.excess(TEST[i], int(np.argmax(scores[(m, i)]))) for i in ids])
    return reg, exc

def ci(d):
    b = d[rng.integers(0, len(d), (3000, len(d)))].mean(1)
    return np.percentile(b, 2.5), np.percentile(b, 97.5)

print(f"{'model':34s} {'no-persona exc':>15s} {'persona exc':>12s} {'no-pers regret':>15s} {'pers regret':>12s}   regret diff (persona - no-persona) [95% CI]")
allreg_np, allreg_p, allexc_np, allexc_p = [], [], [], []
for m in models:
    rn, en = per_test(nps, m); rp, ep = per_test(ps, m)
    allreg_np.append(rn); allreg_p.append(rp); allexc_np.append(en); allexc_p.append(ep)
    d = rp - rn; lo, hi = ci(d)
    print(f"{m:34s} {en.mean():+15.3f} {ep.mean():+12.3f} {rn.mean():15.3f} {rp.mean():12.3f}   {d.mean():+.3f} [{lo:+.3f},{hi:+.3f}]")
rn, rp = np.mean(allreg_np, 0), np.mean(allreg_p, 0)
en, ep = np.mean(allexc_np, 0), np.mean(allexc_p, 0)
print(f"\npooled over {len(models)} models: excess no-persona {en.mean():+.3f}, persona {ep.mean():+.3f}")
d = ep - en; lo, hi = ci(d)
print(f"  excess agreement, persona - no-persona: {d.mean():+.3f} [{lo:+.3f},{hi:+.3f}]  (paper: persona worse by ~0.089)")
d = rp - rn; lo, hi = ci(d)
print(f"  normalised regret, persona - no-persona: {d.mean():+.3f} [{lo:+.3f},{hi:+.3f}]")
# persona ensemble vs no-persona ensemble
def ens(scores):
    return {i: np.mean([A.z(scores[(m, i)]) for m in models], axis=0) for i in ids}
Pn, Pp = ens(nps), ens(ps)
rn = np.array([A.norm_regret(TEST[i], int(np.argmax(Pn[i]))) for i in ids]); rp = np.array([A.norm_regret(TEST[i], int(np.argmax(Pp[i]))) for i in ids])
en = np.array([A.excess(TEST[i], int(np.argmax(Pn[i]))) for i in ids]); ep = np.array([A.excess(TEST[i], int(np.argmax(Pp[i]))) for i in ids])
d = rp - rn; lo, hi = ci(d)
print(f"\nensemble of the {len(models)} models: no-persona excess {en.mean():+.3f} regret {rn.mean():.3f}; persona excess {ep.mean():+.3f} regret {rp.mean():.3f}; regret diff {d.mean():+.3f} [{lo:+.3f},{hi:+.3f}]")
print(f"unusable share: persona {np.mean([p_bad.get(m,0) for m in models]):.2%}, no-persona {np.mean([np_bad.get(m,0) for m in models]):.2%}")
