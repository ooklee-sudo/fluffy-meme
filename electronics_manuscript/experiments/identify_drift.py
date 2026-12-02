"""Identifiability of the drift decomposition gamma = eta + lambda * mu_M (reviewer: measured inputs table).

For every run, the staleness increments between evaluations, dS_k = S(t_k) - S(t_{k-1}) (no retrieval, every
3 time units), are regressed on the number of drift events N_k in the same interval:
    dS_k = eta * dt + mu_M * N_k + e_k.
eta (background leak per time unit) is the intercept divided by dt and mu_M (staleness per drift event) the
slope; both are identified because N_k varies across intervals. lambda is the event rate, and the implied
gamma = eta + lambda * mu_M is compared with the OLS slope of S on t. Results: mean and 95% t-interval over
seeds, also without the runs that missed the 95% deployment criterion.

Events are counted in two ways: all drift events, and only the first change of each fact.

Usage: python3 identify_drift.py  (writes results/identifiability.json)
"""
import glob
import json
import math

import numpy as np

import case_study as C

T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776}


def ci(xs):
    xs = np.array(xs, float)
    n = len(xs)
    m = float(xs.mean())
    h = T975.get(n - 1, 1.96) * xs.std(ddof=1) / math.sqrt(n) if n > 1 else float("nan")
    return {"mean": m, "lo": m - h, "hi": m + h, "n": n}


def fit(run, world, first_only=False):
    """first_only: count only the first change of each fact (events that can invalidate a still-correct answer)."""
    t = np.array(run["trajectory"]["t"], float)
    s = np.array(run["trajectory"]["no_retrieval"], float)
    ev = np.array([f["timeline"][1][0] for f in world.dyn if len(f["timeline"]) > 1]) if first_only \
        else np.array([e for e, _ in world.events()])
    n = np.array([((ev > a) & (ev <= b)).sum() for a, b in zip(t[:-1], t[1:])], float)
    ds, dt = np.diff(s), np.diff(t)
    A = np.column_stack([dt, n])
    (eta, mu), res, *_ = np.linalg.lstsq(A, ds, rcond=None)
    lam = len(ev[(ev > 0) & (ev <= t[-1])]) / t[-1]
    cov = np.linalg.inv(A.T @ A) * ((ds - A @ [eta, mu]) ** 2).sum() / (len(ds) - 2)
    return {"eta": float(eta), "mu_M": float(mu), "lambda": float(lam), "gamma_implied": float(eta + lam * mu),
            "gamma_ols": float(run["slope_no_retrieval"][0]), "se_eta": float(math.sqrt(cov[0, 0])), "se_mu": float(math.sqrt(cov[1, 1])),
            "corr_N": float(np.corrcoef(n, ds)[0, 1]), "cv_N": float(n.std() / n.mean())}


def main():
    wiki = C.wikidata_world()
    out = {}
    for f in sorted(glob.glob(str(C.HERE / "results" / "*_seed[0-9].json"))):
        r = json.load(open(f))
        w = C.synthetic_world(r["seed"]) if r["world"] == "synthetic" else wiki
        for mode in ("all", "first"):
            x = fit(r, w, first_only=(mode == "first"))
            x["deploy_ok"] = min(r["deploy_accuracy"].values()) >= 95
            out.setdefault(f"{r['world']}/{r['model']}/{mode}", []).append(x)
    summ = {}
    for k, xs in out.items():
        summ[k] = {q: ci([x[q] for x in xs]) for q in ("eta", "mu_M", "lambda", "gamma_implied", "gamma_ols", "cv_N", "corr_N")}
        ok = [x for x in xs if x["deploy_ok"]]
        summ[k]["n_deploy_ok"] = len(ok)
        if 1 < len(ok) < len(xs):
            summ[k]["mu_M_deploy_ok"] = ci([x["mu_M"] for x in ok])
        s = summ[k]
        print(f"{k:28s} eta {s['eta']['mean']:+.3f} [{s['eta']['lo']:+.3f},{s['eta']['hi']:+.3f}]  mu_M {s['mu_M']['mean']:.3f} "
              f"[{s['mu_M']['lo']:.3f},{s['mu_M']['hi']:.3f}]  lambda {s['lambda']['mean']:.2f}  gamma impl {s['gamma_implied']['mean']:.3f} "
              f"vs OLS {s['gamma_ols']['mean']:.3f}  cvN {s['cv_N']['mean']:.2f} corr {s['corr_N']['mean']:.2f}  ok {len(ok)}")
    json.dump({"runs": out, "summary": summ}, open(C.HERE / "results" / "identifiability.json", "w"), indent=1)


if __name__ == "__main__":
    main()
