"""Table 8: committed (alternating-move) versus simultaneous pricing at fixed capacities.

Committed pricing: value functions V[i, s, lambda, p_r] (value to host i when host s is about to move and the
rival's committed price is p_r); 2 x 2 x 3 x 8 = 96 unknowns on the eight-point grid. Solved by damped value
iteration at rho = 4 and then by Newton continuation in rho (finite-difference Jacobian, backtracking line search,
step bisection on failure), as described in Appendix B of the manuscript.
Simultaneous pricing: static logit QRE in each demand regime.
"""
import itertools, json, sys
import numpy as np
from sim_mpe import params, grid_n, allocation, qre_batch, qre_newton, pricing_qre, EULER


def stage(p, mA, mB):
    """U[i, l, own, rival] stage profit incl. holding cost, at fixed capacities."""
    g = p['grid']; n = len(g); U = np.zeros((2, 3, n, n)); K = (p['kappa'] * mA, p['kappa'] * mB)
    for l, x, y in itertools.product(range(3), range(n), range(n)):
        d, q = allocation(g[x], g[y], K[0], K[1], p['lams'][l])
        for i in range(2):
            j = 1 - i; over = max(0.0, d[i] - K[i])
            if p['pen'] == "unserved":
                over = max(0.0, over - max(0.0, K[j] - d[j]))
            own = (g[x], g[y])[i]
            v = (own - p['c']) * q[i] - p['psi'] * over - p['Pk'] * (mA, mB)[i]
            if i == 0: U[0, l, x, y] = v
            else: U[1, l, y, x] = v
    return U


def bellman(V, U, Pm, beta, rho):
    """Return T(V) and the movers' choice probabilities."""
    Vn = np.empty_like(V); sig = {}
    for q in range(2):
        r = 1 - q
        EVq = Pm @ V[q, r]          # [l, x]: mover's continuation when its price x becomes the committed price
        EVr = Pm @ V[r, r]
        v = U[q].transpose(0, 2, 1) + beta * EVq[:, None, :]      # [l, pr, x]
        w = U[r] + beta * EVr[:, None, :]                          # [l, pr(own of r), x(rival)]
        m = v.max(-1, keepdims=True); e = np.exp((v - m) / rho); s = e / e.sum(-1, keepdims=True)
        Vn[q, q] = rho * EULER + m[..., 0] + rho * np.log(e.sum(-1))
        Vn[r, q] = (s * w).sum(-1)
        sig[q] = s
    return Vn, sig


def newton(V, U, Pm, beta, rho, tol=1e-10, maxit=60):
    F = lambda X: bellman(X.reshape(V.shape), U, Pm, beta, rho)[0].ravel() - X
    x = V.ravel().copy(); fx = F(x)
    for _ in range(maxit):
        if np.abs(fx).max() < tol:
            return x.reshape(V.shape), True
        h = 1e-6; J = np.empty((x.size, x.size))
        for k in range(x.size):
            e = np.zeros_like(x); e[k] = h; J[:, k] = (F(x + e) - fx) / h
        try:
            dx = np.linalg.solve(J, -fx)
        except np.linalg.LinAlgError:
            return x.reshape(V.shape), False
        t = 1.0
        while t > 1e-6:
            xn = x + t * dx; fn = F(xn)
            if np.abs(fn).max() < np.abs(fx).max(): break
            t /= 2
        else:
            return x.reshape(V.shape), False
        x, fx = xn, fn
    return x.reshape(V.shape), np.abs(fx).max() < tol


def stats_committed(V, U, p, mA, mB, rho):
    Pm = np.array(p['P']); g = np.array(p['grid']); n = len(g); pbar = g[-1]
    _, sig = bellman(V, U, Pm, p['beta'], rho)
    dims = (2, 3, n); N = 2 * 3 * n; T = np.zeros((N, N)); flow = np.zeros((N, 4))
    K = (p['kappa'] * mA, p['kappa'] * mB)
    for q, l, pr in itertools.product(range(2), range(3), range(n)):
        si = np.ravel_multi_index((q, l, pr), dims)
        for x in range(n):
            pk = sig[q][l, pr, x]
            prices = (g[x], g[pr]) if q == 0 else (g[pr], g[x])
            idx = (x, pr) if q == 0 else (pr, x)
            _, qq = allocation(prices[0], prices[1], K[0], K[1], p['lams'][l])
            flow[si] += pk * np.array([prices[0] * qq[0] + prices[1] * qq[1], qq[0] + qq[1],
                                       (pbar - prices[0]) * qq[0] + (pbar - prices[1]) * qq[1],
                                       U[0, l, idx[0], idx[1]] + U[1, l, idx[1], idx[0]]])
            for l2 in range(3):
                T[si, np.ravel_multi_index((1 - q, l2, x), dims)] += pk * Pm[l, l2]
    pi = np.ones(N) / N
    for _ in range(20000): pi = pi @ T
    f = pi @ flow
    return dict(avg_price=f[0] / f[1], profit=f[3], cs=f[2])


def committed_path(p, mA, mB, rhos):
    """Damped value iteration at rhos[0], then Newton continuation through rhos."""
    Pm = np.array(p['P']); U = stage(p, mA, mB); n = len(p['grid'])
    V = np.zeros((2, 2, 3, n)); rho0 = rhos[0]
    for _ in range(200000):
        Vn, _ = bellman(V, U, Pm, p['beta'], rho0)
        if np.abs(Vn - V).max() < 1e-12: V = Vn; break
        V = V + 0.5 * (Vn - V)
    out = {}; cur = rho0
    for target in rhos:
        step = cur - target; ok = True
        while cur > target + 1e-12:
            nxt = max(target, cur - step)
            Vt, ok = newton(V, U, Pm, p['beta'], nxt)
            if ok:
                V, cur = Vt, nxt
            else:
                step /= 2
                if step < 1e-3: break
        if abs(cur - target) < 1e-9:
            out[target] = stats_committed(V, U, p, mA, mB, target)
        else:
            out[target] = dict(stalled_at=cur)
            break
    return out


def simultaneous(p, mA, mB, rho):
    U = stage(p, mA, mB); n = len(p['grid']); g = np.array(p['grid']); pbar = g[-1]
    Pm = np.array(p['P']); w, vecs = np.linalg.eig(Pm.T)
    piL = np.real(vecs[:, np.argmin(abs(w - 1))]); piL /= piL.sum()
    sA, sB, _ = pricing_qre(U[0], U[1], rho)
    K = (p['kappa'] * mA, p['kappa'] * mB); rev = qt = cs = prof = 0.0
    for l, x, y in itertools.product(range(3), range(n), range(n)):
        pr = piL[l] * sA[l, x] * sB[l, y]
        _, q = allocation(g[x], g[y], K[0], K[1], p['lams'][l])
        rev += pr * (g[x] * q[0] + g[y] * q[1]); qt += pr * (q[0] + q[1])
        cs += pr * ((pbar - g[x]) * q[0] + (pbar - g[y]) * q[1]); prof += pr * (U[0, l, x, y] + U[1, l, y, x])
    return dict(avg_price=rev / qt, profit=prof, cs=cs)


if __name__ == "__main__":
    p = params(grid=grid_n(8))
    rhos = sorted(set([4.0] + list(np.round(np.arange(3.9, 0.95, -0.1), 2)) + [1.0]
                      + list(np.round(np.arange(0.95, 0.09, -0.05), 2))), reverse=True)
    res = {}
    for mA, mB in [(1, 1), (2, 2), (3, 3), (1, 3)]:
        c = committed_path(p, mA, mB, rhos)
        for rho in (1.0, 0.1):
            if rho in c and 'avg_price' in c[rho]:
                s = simultaneous(p, mA, mB, rho)
                res[f"{mA},{mB},{rho}"] = dict(committed=c[rho], simultaneous=s)
                print(mA, mB, rho, "committed", {k: round(v, 2) for k, v in c[rho].items()},
                      "simult", {k: round(v, 2) for k, v in s.items()}, flush=True)
            else:
                print(mA, mB, rho, "committed did not reach this rho:", c.get(rho, c), flush=True)
    json.dump(res, open("../results_fixed_cap.json", "w"), indent=1)
