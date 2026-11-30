"""Alternating-move (committed-price) logit MPE with capacity (manuscript Section 7.1, Eqs. 7-8; Appendix B).

Re-implemented from the manuscript text. State seen by the mover: (m_A, m_B, lambda, p_r), where p_r is the
rival's committed price. Unknowns V[i][s][m_A, m_B, lambda, p_r]: value to firm i when firm s is about to move
(4 arrays; 2,400 unknowns with the 8-point grid, as in the manuscript).
"""
import itertools
import numpy as np
from sim_mpe import params, stage_payoffs, EULER, allocation


def solve(p, tol=1e-9, step=0.5, maxit=200000, V0=None, verbose=False):
    M, rho, beta = p['M'], p['rho'], p['beta']
    Pm = np.array(p['P'])
    g = np.array(p['grid']); n = len(g)
    S, U = stage_payoffs(p)
    # U4[i][a,b,l,own,rival]
    U4 = U.reshape(2, M, M, 3, n, n)
    AC = np.array([[0, p['FC'][i], p['contr'] * p['FC'][i]] for i in range(2)])
    nxt = lambda m, k: max(0, min(M - 1, m + (k == 1) - (k == 2)))
    # mprime[q][k] -> index arrays mapping (a,b) to next (a',b') when mover q takes k
    A_idx, B_idx = np.meshgrid(np.arange(M), np.arange(M), indexing='ij')
    mp = {}
    for q in range(2):
        for k in range(3):
            if q == 0:
                mp[q, k] = (np.vectorize(lambda a: nxt(a, k))(A_idx), B_idx)
            else:
                mp[q, k] = (A_idx, np.vectorize(lambda b: nxt(b, k))(B_idx))
    V = np.zeros((2, 2, M, M, 3, n)) if V0 is None else V0.copy()

    def policy(V):
        out = {}
        for q in range(2):
            r = 1 - q
            EVq = np.einsum('abmx,lm->ablx', V[q, r], Pm)   # mover's continuation, next mover r
            EVr = np.einsum('abmx,lm->ablx', V[r, r], Pm)   # rival's continuation
            # v[a,b,l,pr,x,k]
            fq = U4[q].transpose(0, 1, 2, 4, 3)            # [a,b,l,pr(rival),x(own)] for mover q
            fr = U4[r]                                     # [a,b,l,own=pr, rival=x]
            v = np.empty((M, M, 3, n, n, 3)); w = np.empty_like(v)
            for k in range(3):
                ia, ib = mp[q, k]
                v[..., k] = fq - AC[q][k] + beta * EVq[ia, ib][:, :, :, None, :]
                w[..., k] = fr + beta * EVr[ia, ib][:, :, :, None, :]
            vv = v.reshape(M, M, 3, n, 3 * n)
            m = vv.max(-1, keepdims=True)
            e = np.exp((vv - m) / rho)
            sig = e / e.sum(-1, keepdims=True)
            Vqq = rho * EULER + m[..., 0] + rho * np.log(e.sum(-1))
            Vrq = (sig * w.reshape(M, M, 3, n, 3 * n)).sum(-1)
            out[q] = (sig.reshape(M, M, 3, n, n, 3), Vqq, Vrq)
        return out

    for it in range(maxit):
        out = policy(V)
        Vn = np.empty_like(V)
        for q in range(2):
            sig, Vqq, Vrq = out[q]
            Vn[q, q] = Vqq; Vn[1 - q, q] = Vrq
        diff = np.abs(Vn - V).max()
        V = V + step * (Vn - V)
        if verbose and it % 500 == 0:
            print(it, diff, flush=True)
        if diff < tol:
            break
    out = policy(V)
    # ergodic distribution over (mover, a, b, l, pr)
    dims = (2, M, M, 3, n)
    N = int(np.prod(dims))
    T = np.zeros((N, N))
    rav = lambda *t: np.ravel_multi_index(t, dims)
    flowstats = np.zeros((N, 5))  # price*q, q, cs, profit, AC
    pbar = g[-1]
    for q in range(2):
        r = 1 - q
        sig = out[q][0]
        for a, b, l, pr in itertools.product(range(M), range(M), range(3), range(n)):
            si = rav(q, a, b, l, pr)
            K = (p['kappa'] * a, p['kappa'] * b)
            for x, k in itertools.product(range(n), range(3)):
                pk = sig[a, b, l, pr, x, k]
                if pk < 1e-300:
                    continue
                prices = (g[x], g[pr]) if q == 0 else (g[pr], g[x])
                _, qq = allocation(prices[0], prices[1], K[0], K[1], p['lams'][l])
                own_idx = (x, pr) if q == 0 else (pr, x)
                prof = U4[0, a, b, l, own_idx[0], own_idx[1]] + U4[1, a, b, l, own_idx[1], own_idx[0]]
                flowstats[si] += pk * np.array([prices[0] * qq[0] + prices[1] * qq[1], qq[0] + qq[1],
                                                (pbar - prices[0]) * qq[0] + (pbar - prices[1]) * qq[1],
                                                prof, AC[q][k]])
                a2, b2 = (nxt(a, k), b) if q == 0 else (a, nxt(b, k))
                for l2 in range(3):
                    T[si, rav(r, a2, b2, l2, x)] += pk * Pm[l, l2]
    pi = np.ones(N) / N
    for _ in range(5000):
        pi = pi @ T
    capv = np.array([p['kappa'] * (a + b) for (q, a, b, l, pr) in itertools.product(*map(range, dims))])
    f = pi @ flowstats
    return dict(avg_price=f[0] / f[1], profit=f[3] - f[4], cs=f[2], total=f[3] - f[4] + f[2],
                cap=float(pi @ capv), converged=bool(diff < tol), iters=it + 1, last_diff=float(diff), V=V)


if __name__ == "__main__":
    import time
    from sim_mpe import grid_n
    t = time.time()
    r = solve(params(grid=grid_n(8), rho=2.0), verbose=True)
    print({k: v for k, v in r.items() if k != 'V'}, round(time.time() - t, 1), "s")
