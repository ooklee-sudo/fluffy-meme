"""Monopoly owner on the Appendix F parameter grid, with every cell accounted for.

Reconstruction of the Section 5 / Section 7.6 / Appendix F analysis from the formulas in the
manuscript (static limit sigma = g = 0):

  v_hat(mu)   = C_N (rho + mu) / (1 - R)                  retrain iff v >= v_hat
  m(mu, v)    = min{ (1-R) v mu / (rho (rho+mu)),  mu C_N / rho }
  E[m](mu)    = mu/rho * [ (1-R)/(rho+mu) * E[v; v < v_hat] + C_N * P(v >= v_hat) ]
  owner       = psi mu - c mu^2 / 2 + theta n (b mu - E[m])
  planner     = same with theta = 1

Two units of analysis, reported separately so that the counts add up:

  * points    (rho, b, psi, c, theta, R): 3*5*4*3*3*5 = 2,700 per distribution (the paper's 'cells').
                Used for the over-release criterion of Proposition 3(b).
  * intervals (rho, b, psi, c, theta, [R_k, R_k+1]): 3*5*4*3*3*4 = 2,160 per distribution.
                Used for the slope d mu_V / dR of Proposition 4(a). An interval is valid
                iff both endpoints are valid points.

A point is valid iff owner and planner objectives are concave on the whole intensity grid and
both maximizers are interior. Every point and interval is classified; nothing is dropped.

Usage:  python revision/grid_monopoly.py            # writes revision/results/
        python revision/grid_monopoly.py --check    # only reproduce Table 5
"""
import argparse
import itertools
import json
import math
import os

import numpy as np
from scipy import stats
from scipy.optimize import minimize_scalar

C_N = 1.0
N_FIRMS = 1.0
MU_MAX = 40.0                      # upper end of the intensity grid (closest match to the paper's valid counts)
MU_GRID = np.linspace(0.0, MU_MAX, 8001)
CONCAVITY_TOL = 1e-9               # allowed positive second difference (rounding)
ZERO_SLOPE = 1e-6                  # |d mu / dR| below this counts as zero (Appendix F)
TIE_TOL = 1e-6                     # |mu_V - mu_P| below this is an exact tie

GRID = dict(rho=[0.05, 0.10, 0.20], b=[2, 4, 7, 10, 14], psi=[0, 3, 6, 9],
            c=[1, 2, 4], theta=[0.25, 0.5, 0.75], R=[0.1, 0.3, 0.5, 0.7, 0.8])


# --- value distributions, all with mean 20 -------------------------------------------------
class Dist:
    """F with cdf and partial expectation E[v; v < x]."""

    def __init__(self, name, frozen, lower=0.0):
        self.name, self.d, self.lower = name, frozen, lower

    def cdf(self, x):
        return self.d.cdf(x)

    def partial_mean(self, x):
        if x <= self.lower:
            return 0.0
        return self.d.expect(lambda v: v, lb=self.lower, ub=x)


def make_dists():
    out = [Dist("Uniform [0,40]", stats.uniform(0, 40)),
           Dist("Exponential", stats.expon(scale=20)),
           Dist("Gamma, shape 3", stats.gamma(3, scale=20 / 3))]
    for s in (0.5, 1.0):
        d = Dist(f"Lognormal, s = {s}", stats.lognorm(s, scale=20 * math.exp(-s * s / 2)))
        d.sd = s
        out.append(d)
    alpha = 2.5
    xm = 20 * (alpha - 1) / alpha                      # = 12
    out.append(Dist("Pareto, tail index 2.5", stats.pareto(alpha, scale=xm), lower=xm))
    return out


# Partial expectations E[v; v < x] in closed form, vectorized over x.
def partial_mean_closed(dist, x):
    x = np.asarray(x, float)
    n = dist.name
    if n.startswith("Uniform"):
        x = np.clip(x, 0.0, 40.0)
        return x * x / 80.0
    if n.startswith("Exponential"):
        s = 20.0
        x = np.maximum(x, 0.0)
        return s - (x + s) * np.exp(-x / s)
    if n.startswith("Gamma"):
        k, s = 3.0, 20 / 3
        return k * s * stats.gamma.cdf(x, k + 1, scale=s)
    if n.startswith("Lognormal"):
        sd = dist.sd
        m = math.log(20.0) - sd * sd / 2
        z = (np.log(np.maximum(x, 1e-300)) - m - sd * sd) / sd
        return 20.0 * stats.norm.cdf(z)
    if n.startswith("Pareto"):
        a, xm = 2.5, dist.lower
        xx = np.maximum(x, xm)
        return a * xm / (a - 1) * (1 - (xm / xx) ** (a - 1))
    raise ValueError(n)


def expected_burden(mu, R, rho, dist):
    mu = np.atleast_1d(np.asarray(mu, float))
    vhat = C_N * (rho + mu) / (1 - R)
    pm = partial_mean_closed(dist, vhat)
    surv = 1.0 - dist.cdf(vhat)
    return mu / rho * ((1 - R) / (rho + mu) * pm + C_N * surv)


def objective(mu, p, theta, dist):
    Em = expected_burden(mu, p["R"], p["rho"], dist)
    return p["psi"] * mu - 0.5 * p["c"] * mu ** 2 + theta * N_FIRMS * (p["b"] * mu - Em)


def solve(p, theta, dist):
    """Return (mu*, status) with status in {ok, nonconcave, corner_zero, corner_top}."""
    vals = objective(MU_GRID, p, theta, dist)
    d2 = np.diff(vals, 2)
    scale = max(1.0, float(np.max(np.abs(vals))))
    if np.any(d2 > CONCAVITY_TOL * scale):
        return None, "nonconcave"
    i = int(np.argmax(vals))
    if i == 0:
        return 0.0, "corner_zero"
    if i == len(MU_GRID) - 1:
        return MU_MAX, "corner_top"
    lo, hi = MU_GRID[i - 1], MU_GRID[i + 1]
    r = minimize_scalar(lambda m: -objective(m, p, theta, dist)[0], bounds=(lo, hi),
                        method="bounded", options={"xatol": 1e-12})
    return float(r.x), "ok"


def run(R_values, out_dir):
    dists = make_dists()
    keys = ["rho", "b", "psi", "c", "theta"]
    combos = list(itertools.product(*[GRID[k] for k in keys]))
    report = {"mu_grid": [0.0, MU_MAX, len(MU_GRID)], "R": R_values, "distributions": []}
    for dist in dists:
        points = {}
        for combo in combos:
            base = dict(zip(keys, combo))
            for R in R_values:
                p = dict(base, R=R)
                muV, sV = solve(p, base["theta"], dist)
                muP, sP = solve(p, 1.0, dist)
                valid = sV == "ok" and sP == "ok"
                rec = {"muV": muV, "muP": muP, "statusV": sV, "statusP": sP, "valid": valid}
                if valid:
                    # Proposition 3(b) criterion: E[s_mu(mu_V)] < 0 with s = b mu - m
                    h = 1e-6
                    ds = (N_FIRMS * p["b"] - (expected_burden(muV + h, R, p["rho"], dist)[0]
                                              - expected_burden(muV - h, R, p["rho"], dist)[0]) / (2 * h))
                    rec["Es_mu"] = float(ds)
                    rec["over_release_direct"] = muV > muP + TIE_TOL
                    rec["tie"] = abs(muV - muP) <= TIE_TOL
                    rec["criterion_agrees"] = (ds < 0) == rec["over_release_direct"] or rec["tie"]
                    vhat = C_N * (p["rho"] + muV) / (1 - R)
                    rec["mass_transfer"] = float(dist.cdf(vhat))
                points[combo + (R,)] = rec

        # ---- point-level accounting
        P = list(points.values())
        n_pts = len(P)
        valid_pts = [r for r in P if r["valid"]]
        excl = {}
        for r in P:
            if not r["valid"]:
                reason = r["statusV"] if r["statusV"] != "ok" else r["statusP"]
                reason = ("owner_" if r["statusV"] != "ok" else "planner_") + reason
                excl[reason] = excl.get(reason, 0) + 1
        over = sum(r["over_release_direct"] for r in valid_pts)
        ties = sum(r["tie"] for r in valid_pts)
        agree = sum(r["criterion_agrees"] for r in valid_pts)

        # ---- interval-level accounting
        iv = {"total": 0, "valid": 0, "positive": 0, "zero": 0, "negative": 0,
              "excluded_one_endpoint_invalid": 0, "excluded_both_endpoints_invalid": 0,
              "zero_with_degenerate_support": 0, "min_positive_slope": None}
        for combo in combos:
            for R0, R1 in zip(R_values[:-1], R_values[1:]):
                iv["total"] += 1
                a, b_ = points[combo + (R0,)], points[combo + (R1,)]
                nvalid = a["valid"] + b_["valid"]
                if nvalid < 2:
                    key = "excluded_both_endpoints_invalid" if nvalid == 0 else "excluded_one_endpoint_invalid"
                    iv[key] += 1
                    continue
                iv["valid"] += 1
                slope = (b_["muV"] - a["muV"]) / (R1 - R0)
                if abs(slope) < ZERO_SLOPE:
                    iv["zero"] += 1
                    degenerate = max(a["mass_transfer"], b_["mass_transfer"]) <= 1e-6 or \
                        min(a["mass_transfer"], b_["mass_transfer"]) >= 1 - 1e-6
                    iv["zero_with_degenerate_support"] += degenerate
                elif slope > 0:
                    iv["positive"] += 1
                    m = iv["min_positive_slope"]
                    iv["min_positive_slope"] = slope if m is None else min(m, slope)
                else:
                    iv["negative"] += 1
        assert iv["positive"] + iv["zero"] + iv["negative"] == iv["valid"]
        assert iv["valid"] + iv["excluded_one_endpoint_invalid"] + iv["excluded_both_endpoints_invalid"] == iv["total"]
        assert len(valid_pts) + sum(excl.values()) == n_pts

        row = {"distribution": dist.name,
               "points": {"total": n_pts, "valid": len(valid_pts), "excluded": excl,
                          "over_release": over, "over_release_share": over / max(1, len(valid_pts)),
                          "ties": ties, "criterion_agrees": agree},
               "intervals": iv}
        report["distributions"].append(row)
        print(json.dumps(row, default=lambda o: o.item()))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "grid_F1.json"), "w") as f:
        json.dump(report, f, indent=2, default=lambda o: o.item())
    write_markdown(report, os.path.join(out_dir, "grid_F1.md"))
    return report


def write_markdown(rep, path):
    L = ["# Table F.1 (rebuilt): every cell accounted for", "",
         f"Intensity grid: mu in [0, {rep['mu_grid'][1]}] with {rep['mu_grid'][2]} points. "
         f"R grid: {rep['R']}.", "",
         "## Panel A. Points (Proposition 3(b))", "",
         "| Distribution | Points | Valid | Excl.: owner nonconcave | Excl.: planner nonconcave | Excl.: corner | Over-release share | Ties | Criterion agrees |",
         "|---|---|---|---|---|---|---|---|---|"]
    for r in rep["distributions"]:
        p, e = r["points"], r["points"]["excluded"]
        corner = sum(v for k, v in e.items() if "corner" in k)
        L.append(f"| {r['distribution']} | {p['total']} | {p['valid']} | {e.get('owner_nonconcave', 0)} | "
                 f"{e.get('planner_nonconcave', 0)} | {corner} | {p['over_release_share']:.2f} | {p['ties']} | "
                 f"{p['criterion_agrees']} of {p['valid']} |")
    L += ["", "## Panel B. R-intervals (Proposition 4(a))", "",
          "| Distribution | Intervals | Excl.: an endpoint invalid | Valid | d mu_V/dR > 0 | Zero | of which degenerate | Negative |",
          "|---|---|---|---|---|---|---|---|"]
    for r in rep["distributions"]:
        i = r["intervals"]
        ex = i["excluded_one_endpoint_invalid"] + i["excluded_both_endpoints_invalid"]
        L.append(f"| {r['distribution']} | {i['total']} | {ex} | {i['valid']} | {i['positive']} | {i['zero']} | "
                 f"{i['zero_with_degenerate_support']} | {i['negative']} |")
    L += ["", "Identities that hold in every row: Valid = Positive + Zero + Negative; "
          "Intervals = Valid + Excluded; Points = Valid + Excluded."]
    with open(path, "w") as f:
        f.write("\n".join(L) + "\n")


def check_table5():
    """Table 5 of the manuscript: rho=0.10, C_N=1, U[0,40], b=7, psi=6, c=2, theta=0.5."""
    d = make_dists()[0]
    paper = {0.3: (2.48, 1.84), 0.5: (2.58, 2.02), 0.7: (2.86, 2.61), 0.8: (3.30, 4.08)}
    ok = True
    for R, (v, pl) in paper.items():
        p = dict(rho=0.10, b=7, psi=6, c=2, R=R)
        muV, _ = solve(p, 0.5, d)
        muP, _ = solve(p, 1.0, d)
        vhat = C_N * (0.10 + muV) / (1 - R)
        match = round(muV, 2) == v and round(muP, 2) == pl
        ok &= match
        print(f"R={R}: mu_V={muV:.3f} (paper {v}), mu_P={muP:.3f} (paper {pl}), "
              f"retrain boundary at mu_V={vhat:.2f}  {'OK' if match else 'MISMATCH'}")
    return ok


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "results"))
    a = ap.parse_args()
    if not check_table5():
        raise SystemExit("Table 5 not reproduced")
    if not a.check:
        run(GRID["R"], a.out)
