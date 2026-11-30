"""Simultaneous-pricing logit MPE of the capacity game (manuscript Sections 4 and 6; Appendix B).

Re-implemented from the text of the manuscript; the authors' original code is not available.
Vectorized over states. Capacity strategies are warm-started from the previous outer iteration.

Penalty specifications:
  pen="directed": psi * max(0, d_i - K_i)                       (manuscript Eq. 4)
  pen="unserved": psi * max(0, d_i - K_i - max(0, K_j - d_j))   (only requests no host serves)
"""
import itertools
import numpy as np

EULER = 0.5772156649015329


def params(**kw):
    p = dict(kappa=15, lams=[10, 25, 45], P=[[.7, .2, .1], [.2, .6, .2], [.1, .3, .6]],
             grid=[0.4, 0.8, 1.2, 1.5], c=0.3, Pk=2.0, FC=(12.0, 15.0), contr=0.3,
             psi=0.3, beta=0.95, rho=1.0, M=5, pen="directed")
    p.update(kw)
    return p


def grid_n(n, lo=0.4, hi=1.5):
    return list(np.linspace(lo, hi, n))


def allocation(pA, pB, KA, KB, lam):
    if pA < pB:
        d = (lam, 0.0)
    elif pA > pB:
        d = (0.0, lam)
    else:
        d = (lam / 2, lam / 2)
    q = (min(KA, d[0] + max(0, d[1] - KB)), min(KB, d[1] + max(0, d[0] - KA)))
    return d, q


def stage_payoffs(p):
    """U[i][s, own, rival]: stage profit (excl. adjustment cost, incl. holding cost)."""
    M, g, L = p['M'], p['grid'], p['lams']
    S = list(itertools.product(range(M), range(M), range(3)))
    n = len(g)
    U = np.zeros((2, len(S), n, n))
    for si, (a, b, l) in enumerate(S):
        K = (p['kappa'] * a, p['kappa'] * b)
        for x, y in itertools.product(range(n), range(n)):
            d, q = allocation(g[x], g[y], K[0], K[1], L[l])
            for i in range(2):
                j = 1 - i
                over = max(0.0, d[i] - K[i])
                if p['pen'] == "unserved":
                    over = max(0.0, over - max(0.0, K[j] - d[j]))
                own = (g[x], g[y])[i]
                v = (own - p['c']) * q[i] - p['psi'] * over - p['Pk'] * (a, b)[i]
                if i == 0:
                    U[0, si, x, y] = v
                else:
                    U[1, si, y, x] = v
    return S, U


def softmax(v, rho):
    z = (v - v.max(axis=-1, keepdims=True)) / rho
    e = np.exp(z)
    return e / e.sum(axis=-1, keepdims=True)


def lse(v, rho):
    m = v.max(axis=-1)
    return m + rho * np.log(np.exp((v - m[..., None]) / rho).sum(axis=-1))


def qre_batch(A, B, rho, s0, t0, damp, tol, maxit):
    """Logit QRE for a batch of 2-player games. A[n,x,y] row payoff, B[n,y,x] column payoff."""
    s, t = s0.copy(), t0.copy()
    for it in range(maxit):
        fa = np.einsum('nxy,ny->nx', A, t)
        fb = np.einsum('nyx,nx->ny', B, s)
        s2 = (1 - damp) * s + damp * softmax(fa, rho)
        t2 = (1 - damp) * t + damp * softmax(fb, rho)
        err = max(np.abs(s2 - s).max(), np.abs(t2 - t).max())
        s, t = s2, t2
        if err < tol:
            break
    fa = np.einsum('nxy,ny->nx', A, t)
    fb = np.einsum('nyx,nx->ny', B, s)
    return s, t, fa, fb, err


def qre_newton(A, B, rho_path):
    """Track the logit QRE of one 2-player game along a decreasing rho path (McKelvey-Palfrey principal branch).
    Unknowns are log-probabilities; Newton steps with a finite-difference Jacobian."""
    n = A.shape[0]
    def F(z, rho):
        s, t = np.exp(z[:n]), np.exp(z[n:])
        fa, fb = A @ t, B @ s
        la = fa / rho - (fa.max() / rho + np.log(np.exp((fa - fa.max()) / rho).sum()))
        lb = fb / rho - (fb.max() / rho + np.log(np.exp((fb - fb.max()) / rho).sum()))
        return np.concatenate([z[:n] - la, z[n:] - lb])
    z = np.log(np.ones(2 * n) / n)
    for rho in rho_path:
        for _ in range(100):
            f = F(z, rho)
            if np.abs(f).max() < 1e-12: break
            J = np.empty((2 * n, 2 * n)); h = 1e-7
            for k in range(2 * n):
                e = np.zeros(2 * n); e[k] = h; J[:, k] = (F(z + e, rho) - f) / h
            dz = np.linalg.solve(J, -f); tstep = 1.0
            while tstep > 1e-8 and np.abs(F(z + tstep * dz, rho)).max() >= np.abs(f).max(): tstep /= 2
            z = z + tstep * dz
    return np.exp(z[:n]), np.exp(z[n:]), float(np.abs(F(z, rho_path[-1])).max())


def pricing_qre(A, B, rho, tol=1e-9):
    """Logit QRE of the pricing stage in every state. Damped best-response iteration from uniform strategies
    (manuscript Appendix B); in states where it does not converge, Newton continuation in rho from rho = 4
    along the principal branch (McKelvey & Palfrey, 1995)."""
    nS, n = A.shape[0], A.shape[1]
    u = np.ones((nS, n)) / n
    sA, sB, _, _, _ = qre_batch(A, B, rho, u, u, 0.1, 1e-12, 200000)
    resA = np.abs(softmax(np.einsum('nxy,ny->nx', A, sB), rho) - sA).max(1)
    resB = np.abs(softmax(np.einsum('nyx,nx->ny', B, sA), rho) - sB).max(1)
    bad = np.where(np.maximum(resA, resB) > tol)[0]
    path = list(np.round(np.arange(max(4.0, rho), rho - 1e-9, -0.01), 4))
    for k in bad:
        a, b, err = qre_newton(A[k], B[k], path)
        assert err < 1e-9, ("pricing QRE did not converge", k, err)
        sA[k], sB[k] = a, b
    return sA, sB, len(bad)


def solve(p, seed=None, tol=1e-4, maxit=20000, step=0.3, verbose=False):
    M, rho, beta = p['M'], p['rho'], p['beta']
    Pm = np.array(p['P'])
    S, U = stage_payoffs(p)
    nS, n = len(S), len(p['grid'])
    # pricing stage: solved once
    sA, sB, n_fallback = pricing_qre(U[0], U[1], rho)
    fA = np.einsum('nxy,ny->nx', U[0], sB); fB = np.einsum('nyx,nx->ny', U[1], sA)
    perr = float(n_fallback)
    IV = np.stack([lse(fA, rho), lse(fB, rho)])          # (2, nS)
    AC = np.array([[0, p['FC'][i], p['contr'] * p['FC'][i]] for i in range(2)])
    nxt = lambda m, k: max(0, min(M - 1, m + (k == 1) - (k == 2)))
    idx = {s: i for i, s in enumerate(S)}
    # successor index for each (state, kA, kB, lambda')
    succ = np.zeros((nS, 3, 3, 3), dtype=int)
    for si, (a, b, l) in enumerate(S):
        for kA, kB, l2 in itertools.product(range(3), range(3), range(3)):
            succ[si, kA, kB, l2] = idx[(nxt(a, kA), nxt(b, kB), l2)]
    Pl = np.array([Pm[l] for (_, _, l) in S])               # (nS, 3)
    rng = np.random.default_rng(seed)
    if seed is None:
        V = np.zeros((2, nS))
        kA = np.ones((nS, 3)) / 3
        kB = np.ones((nS, 3)) / 3
    else:
        V = rng.uniform(0, 150, (2, nS))
        kA = rng.dirichlet([1, 1, 1], nS)
        kB = rng.dirichlet([1, 1, 1], nS)
    hist = []
    for it in range(maxit):
        W = np.einsum('nabl,nl->inab', V[:, succ], Pl) if False else \
            (V[:, succ] * Pl[None, :, None, None, :]).sum(-1)   # (2, nS, kA, kB)
        A = -AC[0][None, :, None] + beta * W[0]                  # own kA, rival kB
        B = -AC[1][None, :, None] + beta * W[1].transpose(0, 2, 1)  # own kB, rival kA
        kA, kB, gA, gB, kerr = qre_batch(A, B, rho, kA, kB, 0.3, 1e-10, 5000)
        Vn = np.stack([rho * EULER + IV[0] + lse(gA, rho), rho * EULER + IV[1] + lse(gB, rho)])
        diff = np.abs(Vn - V).max()
        V = V + step * (Vn - V)
        hist.append(diff)
        if verbose and it % 100 == 0:
            print(it, diff, kerr, flush=True)
        if diff < tol:
            break
    # ergodic distribution
    T = np.zeros((nS, nS))
    for si in range(nS):
        for a_, b_, l2 in itertools.product(range(3), range(3), range(3)):
            T[si, succ[si, a_, b_, l2]] += kA[si, a_] * kB[si, b_] * Pl[si, l2]
    w, vecs = np.linalg.eig(T.T)
    pi = np.real(vecs[:, np.argmin(np.abs(w - 1))]); pi = pi / pi.sum()
    g = np.array(p['grid'])
    rev = q_tot = cs = prof = cap = mA = mB = 0.0
    pbar = g[-1]
    for si, (a, b, l) in enumerate(S):
        K = (p['kappa'] * a, p['kappa'] * b)
        for x, y in itertools.product(range(n), range(n)):
            pr = pi[si] * sA[si, x] * sB[si, y]
            _, q = allocation(g[x], g[y], K[0], K[1], p['lams'][l])
            rev += pr * (g[x] * q[0] + g[y] * q[1]); q_tot += pr * (q[0] + q[1])
            cs += pr * ((pbar - g[x]) * q[0] + (pbar - g[y]) * q[1])
            prof += pr * (U[0, si, x, y] + U[1, si, y, x])
        prof -= pi[si] * (kA[si] @ AC[0] + kB[si] @ AC[1])
        cap += pi[si] * p['kappa'] * (a + b); mA += pi[si] * a; mB += pi[si] * b
    return dict(avg_price=rev / q_tot, profit=prof, cs=cs, total=prof + cs, cap=cap,
                nodes=(mA, mB), converged=bool(diff < tol), iters=it + 1, last_diff=float(diff),
                pricing_fallback_states=perr, sigK=(kA, kB), V=V)


if __name__ == "__main__":
    import time, sys
    t = time.time()
    r = solve(params(), verbose=True)
    print({k: v for k, v in r.items() if k not in ('sigK', 'V')}, round(time.time() - t, 1), "s")
