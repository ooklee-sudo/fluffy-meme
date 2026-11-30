"""RUN-0: joint-profit and planner (efficient) benchmarks for each scenario of Table 6 (no payoff shocks)."""
import itertools, json
import numpy as np
from sim_mpe import params, grid_n, allocation
from run_starts import SCEN

def bench(p, obj):
    M, L, g = p['M'], p['lams'], p['grid']; Pm = np.array(p['P']); beta = p['beta']; pbar = g[-1]
    S = list(itertools.product(range(M), range(M), range(3)))
    def flow(a, b, l):
        K = (p['kappa'] * a, p['kappa'] * b); best = -1e18
        for x, y in itertools.product(g, g):
            d, q = allocation(x, y, K[0], K[1], L[l])
            if obj == "joint":
                over = [max(0, d[i] - K[i]) for i in range(2)]
                if p['pen'] == "unserved":
                    over = [max(0, over[i] - max(0, K[1-i] - d[1-i])) for i in range(2)]
                v = (x - p['c']) * q[0] + (y - p['c']) * q[1] - p['psi'] * sum(over)
            else:
                v = (pbar - p['c']) * (q[0] + q[1])
            best = max(best, v)
        return best - p['Pk'] * (a + b)
    F = {s: flow(*s) for s in S}
    AC = [[0, p['FC'][i], p['contr'] * p['FC'][i]] for i in range(2)]
    nxt = lambda m, k: max(0, min(M - 1, m + (k == 1) - (k == 2)))
    V = np.zeros((M, M, 3)); pol = {}
    for _ in range(20000):
        Vn = np.empty_like(V)
        for (a, b, l) in S:
            vals = {(kA, kB): F[(a, b, l)] - AC[0][kA] - AC[1][kB] + beta * Pm[l] @ V[nxt(a, kA), nxt(b, kB)]
                    for kA, kB in itertools.product(range(3), range(3))}
            arg = max(vals, key=vals.get); pol[(a, b, l)] = arg; Vn[a, b, l] = vals[arg]
        if np.abs(Vn - V).max() < 1e-10: V = Vn; break
        V = Vn
    idx = {s: i for i, s in enumerate(S)}; T = np.zeros((len(S), len(S)))
    for (a, b, l) in S:
        kA, kB = pol[(a, b, l)]
        for l2 in range(3): T[idx[(a, b, l)], idx[(nxt(a, kA), nxt(b, kB), l2)]] += Pm[l, l2]
    pi = np.zeros(len(S)); pi[idx[(0, 0, 1)]] = 1
    for _ in range(20000): pi = pi @ T
    cap = sum(pi[idx[s]] * p['kappa'] * (s[0] + s[1]) for s in S)
    val = sum(pi[idx[s]] * (F[s] - AC[0][pol[s][0]] - AC[1][pol[s][1]]) for s in S)
    return cap, val

if __name__ == "__main__":
    out = {}
    for name, kw in SCEN.items():
        p = params(**kw)
        cj, vj = bench(p, "joint"); cp, vp = bench(p, "planner")
        out[name] = dict(joint_cap=cj, joint_profit=vj, planner_cap=cp, planner_surplus=vp)
        print(f"{name:22s} joint cap {cj:5.1f} profit {vj:6.2f} | planner cap {cp:5.1f} surplus {vp:6.2f}", flush=True)
    json.dump(out, open("../results_planner.json", "w"), indent=1)
