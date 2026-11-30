"""Table B.1: timing experiment. Simultaneous pricing every period; capacity adjusted in alternation (C1: A in
phase 0, B in phase 1) or by both hosts every second period (C1s: both in phase 0, neither in phase 1).
Damped value iteration (step 0.3, tolerance 1e-7), three starting points (zero values; two random draws)."""
import itertools, json, sys
import numpy as np
from sim_mpe import params, grid_n, stage_payoffs, pricing_qre, qre_batch, lse, softmax, EULER


def solve(p, design, seed=None, tol=1e-7, step=0.3, maxit=100000):
    M, rho, beta = p['M'], p['rho'], p['beta']; Pm = np.array(p['P'])
    S, U = stage_payoffs(p); nS = len(S)
    sA, sB, _ = pricing_qre(U[0], U[1], rho)
    fA = np.einsum('nxy,ny->nx', U[0], sB); fB = np.einsum('nyx,nx->ny', U[1], sA)
    IV = np.stack([lse(fA, rho), lse(fB, rho)]) + rho * EULER          # (2, nS)
    AC = np.array([[0, p['FC'][i], p['contr'] * p['FC'][i]] for i in range(2)])
    nxt = lambda m, k: max(0, min(M - 1, m + (k == 1) - (k == 2)))
    idx = {s: i for i, s in enumerate(S)}
    succ = np.zeros((nS, 3, 3, 3), dtype=int)
    for si, (a, b, l) in enumerate(S):
        for kA, kB, l2 in itertools.product(range(3), range(3), range(3)):
            succ[si, kA, kB, l2] = idx[(nxt(a, kA), nxt(b, kB), l2)]
    Pl = np.array([Pm[l] for (_, _, l) in S])
    rng = np.random.default_rng(seed)
    V = np.zeros((2, 2, nS)) if seed is None else rng.uniform(0, 150, (2, 2, nS))   # [host, phase, state]
    kA = np.ones((nS, 3)) / 3; kB = np.ones((nS, 3)) / 3
    for it in range(maxit):
        Vn = np.empty_like(V)
        # continuation into the other phase: W[i, phase_next][n, kA, kB]
        W = {ph: (V[:, ph][:, succ] * Pl[None, :, None, None, :]).sum(-1) for ph in (0, 1)}
        if design == "C1":
            # phase 0: A moves (B holds), next phase 1
            gA = -AC[0][None, :] + beta * W[1][0][:, :, 0]
            pA = softmax(gA, rho)
            Vn[0, 0] = IV[0] + lse(gA, rho)
            Vn[1, 0] = IV[1] + (pA * beta * W[1][1][:, :, 0]).sum(-1)
            # phase 1: B moves (A holds), next phase 0
            gB = -AC[1][None, :] + beta * W[0][1][:, 0, :]
            pB = softmax(gB, rho)
            Vn[1, 1] = IV[1] + lse(gB, rho)
            Vn[0, 1] = IV[0] + (pB * beta * W[0][0][:, 0, :]).sum(-1)
            pol = (pA, pB)
        else:
            # C1s phase 0: both move simultaneously, next phase 1
            A = -AC[0][None, :, None] + beta * W[1][0]
            B = -AC[1][None, :, None] + beta * W[1][1].transpose(0, 2, 1)
            kA, kB, gA, gB, _ = qre_batch(A, B, rho, kA, kB, 0.3, 1e-10, 5000)
            Vn[0, 0] = IV[0] + lse(gA, rho); Vn[1, 0] = IV[1] + lse(gB, rho)
            # phase 1: nobody moves, next phase 0
            Vn[0, 1] = IV[0] + beta * W[0][0][:, 0, 0]; Vn[1, 1] = IV[1] + beta * W[0][1][:, 0, 0]
            pol = (kA, kB)
        diff = np.abs(Vn - V).max(); V = V + step * (Vn - V)
        if diff < tol: break
    # ergodic distribution over (phase, state)
    N = 2 * nS; T = np.zeros((N, N))
    for si in range(nS):
        for l2 in range(3):
            if design == "C1":
                for k in range(3):
                    T[si, nS + succ[si, k, 0, l2]] += pol[0][si, k] * Pl[si, l2]
                    T[nS + si, succ[si, 0, k, l2]] += pol[1][si, k] * Pl[si, l2]
            else:
                for a_, b_ in itertools.product(range(3), range(3)):
                    T[si, nS + succ[si, a_, b_, l2]] += pol[0][si, a_] * pol[1][si, b_] * Pl[si, l2]
                T[nS + si, succ[si, 0, 0, l2]] += Pl[si, l2]
    pi = np.ones(N) / N
    for _ in range(20000): pi = pi @ T
    capv = np.array([p['kappa'] * (a + b) for (a, b, l) in S] * 2)
    return dict(cap=float(pi @ capv), converged=bool(diff < tol), iters=it + 1)


SCEN = {"base (rho=2)": {}, "rho=3": {"rho": 3.0}, "c=0.4": {"c": 0.4}, "FC x2": {"FC": (24.0, 30.0)},
        "beta=0.9": {"beta": 0.9}}

if __name__ == "__main__":
    out = []
    for name, kw in SCEN.items():
        base = dict(grid=grid_n(8), rho=2.0); base.update(kw); p = params(**base)
        for design in ("C1", "C1s"):
            caps = []
            for seed in (None, 21, 22):
                r = solve(p, design, seed); caps.append(r['cap'])
                out.append(dict(scenario=name, design=design, seed=seed, **r))
                print(name, design, seed, round(r['cap'], 2), r['converged'], r['iters'], flush=True)
    json.dump(out, open("../results_timing.json", "w"), indent=1)
