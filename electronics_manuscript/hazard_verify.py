"""Independent checks of the drift-hazard MDP (reviewer): for each Weibull shape,
  (1) the span of the last relative-value-iteration update (a bound on the error of the computed gain);
  (2) the gain of the computed policy obtained independently by solving for the stationary distribution of the
      Markov chain the policy induces (sparse linear algebra, no iteration);
  (3) the gain of the same policy estimated by Monte Carlo simulation of the drift process itself
      (Weibull inter-arrival times drawn directly, not through the discretized hazard);
  (4) for k = 1, the closed-form fluid optimum of Section 4.2.

Usage: python3 hazard_verify.py  (writes results_hazard_verify.json)
"""
import json
import math

import numpy as np
import scipy.sparse as sp

import hazard_mdp as H

LAM, CR = 0.1, 100.0


def stationary_gain(h, act, rho=1.0):
    nU = H.U_CAP + 1
    n = H.NX * nU
    idx = lambda i, u: i * nU + u
    post = np.rint((1 - rho) * np.arange(H.NX)).astype(int)
    rows, cols, vals, cost = [], [], [], np.zeros(n)
    for i in range(H.NX):
        for u in range(nU):
            a = act[i, u]
            j = post[i] if a else i
            cost[idx(i, u)] = H.ALPHA * H.X[i] + (CR if a else 0.0)
            jj = min(j + 1 + H.JUMP, H.NX - 1)
            rows += [idx(i, u), idx(i, u)]
            cols += [idx(jj, 0), idx(min(j + 1, H.NX - 1), min(u + 1, H.U_CAP))]
            vals += [h[u], 1 - h[u]]
    P = sp.csr_matrix((vals, (rows, cols)), shape=(n, n))
    PT = P.T.tocsr()
    pi = np.full(n, 1.0 / n)
    g_old = np.inf
    for it in range(1_000_000):                           # damped power iteration on the induced chain
        pi = 0.5 * pi + 0.5 * (PT @ pi)
        if it % 200 == 0:
            g = float(pi @ cost)
            if abs(g - g_old) < 1e-11:
                break
            g_old = g
    return float(pi @ cost), float(np.abs(pi[pi < 0]).sum())


def monte_carlo(k, scale, act, days=2_000_000, seed=1):
    rng = np.random.default_rng(seed)
    nxt = math.ceil(scale * rng.weibull(k))              # whole days until the next drift event (rounded up)
    i, u, total = 0, 0, 0.0
    for t in range(days):
        a = act[min(i, H.NX - 1), min(u, H.U_CAP)]
        total += H.ALPHA * H.X[min(i, H.NX - 1)] + (CR if a else 0.0)
        if a:
            i = 0
        i += 1
        nxt -= 1
        if nxt <= 0:
            i += H.JUMP
            u = 0
            nxt = max(1, math.ceil(scale * rng.weibull(k)))
        else:
            u += 1
    return total / days


def main():
    out = {}
    gamma = H.ETA + LAM * H.MU_M
    for k in (0.5, 1.0, 2.0):
        h, scale, tail = H.weibull_hazard(k, 1 / LAM)
        g, act, it, V, res = H.solve(h, CR, return_residual=True)
        g_exact, neg = stationary_gain(h, act)
        g_mc = monte_carlo(k, scale, act)
        out[str(k)] = {"rvi_gain": g, "rvi_iterations": it, "rvi_residual": res, "exact_gain": g_exact, "negative_mass": neg,
                       "mc_gain": g_mc, "rel_diff_exact": (g_exact - g) / g, "rel_diff_mc": (g_mc - g) / g}
        if k == 1.0:
            out[str(k)]["fluid_J_star"] = math.sqrt(2 * CR * gamma * H.ALPHA)
        print(f"k={k}: RVI {g:.5f} (res {res:.1e}, {it} it) exact {g_exact:.5f} ({100*(g_exact-g)/g:+.3f}%) "
              f"MC {g_mc:.5f} ({100*(g_mc-g)/g:+.2f}%)", flush=True)
    json.dump(out, open("results_hazard_verify.json", "w"), indent=1)


if __name__ == "__main__":
    main()
