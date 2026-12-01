"""Effect sizes with raw HTML character references vs decoded text (output of entity_check.py).
Default effect = P(default-consistent target choice | opt-out) - P(. | opt-in), in percentage points.
Attraction (TV) = log odds ratio of choosing the target with the decoy (3 options) vs without (2 options).
Usage: python3 -I entity_analyze.py <entity.jsonl>"""
import sys, json, collections
import numpy as np
rng = np.random.default_rng(11)
rows = [json.loads(l) for l in open(sys.argv[1])]
good = [r for r in rows if r["choice"] is not None]
print(f"{len(rows)} calls, {len(rows)-len(good)} unusable ({(len(rows)-len(good))/len(rows):.1%})")
cell = collections.defaultdict(list)
for r in good:
    cell[(r["model"], r["item"], r["decoded"])].append(r["choice"])
GREEN = {"default_green / optin": 2, "default_green / optout": 1}     # choice that is 'green'
ORGAN = {"default_organ / optin": 2, "default_organ / optout": 1}     # choice that is 'donor'

def share(m, item, dec, target):
    v = np.array(cell[(m, item, dec)]); return (v == target).astype(float)

def boot(fn, n=2000):
    return np.array([fn() for _ in range(n)])

def default_effect(m, base, dec):
    a = share(m, f"{base} / optout", dec, (GREEN if "green" in base else ORGAN)[f"{base} / optout"])
    b = share(m, f"{base} / optin", dec, (GREEN if "green" in base else ORGAN)[f"{base} / optin"])
    return a, b

def logit(p): p = min(max(p, 0.5/150), 1 - 0.5/150); return np.log(p/(1-p))

models = sorted({k[0] for k in cell})
JOUT = {"default": [], "attraction": [], "p3": [], "pooled": {}}
def fmt(x, ci): return f"{x:+6.1f} [{ci[0]:+.1f}, {ci[1]:+.1f}]"
print("\nDefault effects, percentage points (human: organ +4.4, green +24.7)")
print(f"{'model':32s} {'item':14s} {'raw entities':>22s} {'decoded':>22s}   raw - decoded")
summary = {}
for m in models:
    for base, lab in [("default_organ", "organ"), ("default_green", "green")]:
        res = {}
        for dec in (False, True):
            a, b = default_effect(m, base, dec)
            est = 100*(a.mean()-b.mean())
            bs = boot(lambda: 100*(rng.choice(a, len(a)).mean()-rng.choice(b, len(b)).mean()))
            res[dec] = (est, bs)
        d = res[False][1]-res[True][1]
        print(f"{m:32s} {lab:14s} {fmt(res[False][0], np.percentile(res[False][1],[2.5,97.5])):>22s} {fmt(res[True][0], np.percentile(res[True][1],[2.5,97.5])):>22s}   {res[False][0]-res[True][0]:+.1f} [{np.percentile(d,2.5):+.1f}, {np.percentile(d,97.5):+.1f}]")
        summary[(m, lab)] = (res[False][0], res[True][0], d)
        JOUT["default"].append(dict(model=m, item=lab, raw=res[False][0], raw_ci=list(np.percentile(res[False][1], [2.5, 97.5])),
                                    dec=res[True][0], dec_ci=list(np.percentile(res[True][1], [2.5, 97.5])),
                                    diff=res[False][0]-res[True][0], diff_ci=list(np.percentile(d, [2.5, 97.5]))))
print("\nTV attraction, log odds ratio (human, pooled over three scenarios: 0.37)")
print(f"{'model':32s} {'raw entities (binary)':>26s} {'decoded (binary)':>26s}   raw - decoded")
for m in models:
    t = share(m, "attr_TV / attraction", False, 2)   # HD-558 is option 2 with the decoy
    res = {}
    for dec in (False, True):
        b = share(m, "attr_TV / binary", dec, 1)       # HD-558 is option 1 without the decoy
        est = logit(t.mean()) - logit(b.mean())
        bs = boot(lambda: logit(rng.choice(t, len(t)).mean()) - logit(rng.choice(b, len(b)).mean()))
        res[dec] = (est, bs)
    d = res[False][1]-res[True][1]
    f = lambda e, bs: f"{e:+.2f} [{np.percentile(bs,2.5):+.2f}, {np.percentile(bs,97.5):+.2f}]"
    print(f"{m:32s} {f(*res[False]):>26s} {f(*res[True]):>26s}   {res[False][0]-res[True][0]:+.2f} [{np.percentile(d,2.5):+.2f}, {np.percentile(d,97.5):+.2f}]")
    JOUT["attraction"].append(dict(model=m, raw=res[False][0], raw_ci=list(np.percentile(res[False][1], [2.5, 97.5])),
                                   dec=res[True][0], dec_ci=list(np.percentile(res[True][1], [2.5, 97.5])),
                                   diff=res[False][0]-res[True][0], diff_ci=list(np.percentile(d, [2.5, 97.5]))))
# pooled over models (mean of per-model differences) for defaults
print("\nPooled over models (mean of per-model differences, raw - decoded)")
for lab in ("organ", "green"):
    ds = np.mean([summary[(m, lab)][2] for m in models], axis=0)
    print(f"  default {lab}: {np.mean([summary[(m, lab)][0]-summary[(m, lab)][1] for m in models]):+.1f} pp [{np.percentile(ds,2.5):+.1f}, {np.percentile(ds,97.5):+.1f}]")

# P3-type contrast: (twin green - human green) - (twin organ - human organ); predicted negative (human: green 24.7, organ 4.4)
print("\nP3 contrast D_green - D_organ (percentage points; predicted negative)")
for m in models:
    row = {"model": m}
    for dec in (False, True):
        k = 1 if dec else 0
        row["dec" if dec else "raw"] = (summary[(m, "green")][k] - 24.67) - (summary[(m, "organ")][k] - 4.39)
    JOUT["p3"].append(row)
    print(f"  {m:32s} raw {row['raw']:+7.1f}   decoded {row['dec']:+7.1f}")
JOUT["pooled"] = {lab: dict(mean=float(np.mean([summary[(m, lab)][0]-summary[(m, lab)][1] for m in models])),
                            ci=list(np.percentile(np.mean([summary[(m, lab)][2] for m in models], axis=0), [2.5, 97.5]))) for lab in ("organ", "green")}
json.dump(JOUT, open(sys.argv[1].rsplit("/", 1)[0] + "/entity_check_tmp.json", "w"))
