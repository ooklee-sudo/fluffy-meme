"""Online Appendix D: test coverage as a durable stock with a sunk build cost.

Coverage A decays at rate delta_A unless rebuilt. Each period the organization picks the coverage in use,
a' (building costs c_b per unit above (1 - delta_A) A, which is sunk), pays maintenance c_a a'^2 / 2 and
chooses the delegated share s. Long-horizon: dynamic program in (K, A). Short-horizon (knowledge-myopic):
values the coverage stock correctly but treats knowledge as fixed.
"""
import json, os, sys
import numpy as np
from dataclasses import replace
from model import P, U, Knext

NK, NA, NS = 51, 51, 51
DELTA_A = 0.2


def setup(p, c_b):
    Kg = np.linspace(0, p.Kmax, NK); Ag = np.linspace(0, 1, NA); Sg = np.linspace(0, 1, NS)
    KK, AA, SS = np.meshgrid(Kg, Ag, Sg, indexing="ij")            # (K, a', s)
    flow = U(p, AA, SS, KK)
    build = c_b * np.maximum(0.0, Ag[None, :] - (1 - DELTA_A) * Ag[:, None])   # (A, a')
    Kn = Knext(p, Kg[:, None], 0.0, Sg[None, :])                    # (K, s), ell = 0
    return Kg, Ag, Sg, flow, build, Kn


def solve_long(p, c_b, tol=1e-7, maxit=3000):
    Kg, Ag, Sg, flow, build, Kn = setup(p, c_b)
    # interpolation weights in K
    idx = np.clip(np.searchsorted(Kg, Kn) - 1, 0, NK - 2); w = (Kn - Kg[idx]) / (Kg[idx + 1] - Kg[idx])
    V = np.zeros((NK, NA))
    for it in range(maxit):
        cont = (1 - w)[:, :, None] * V[idx] + w[:, :, None] * V[idx + 1]   # (K, s, a')
        tot = flow[:, None, :, :] - build[None, :, :, None] + p.rho * np.transpose(cont, (0, 2, 1))[:, None, :, :]
        Vn = tot.reshape(NK, NA, -1).max(axis=2)
        if np.max(np.abs(Vn - V)) < tol:
            V = Vn; break
        V = Vn
    arg = tot.reshape(NK, NA, -1).argmax(axis=2)
    ia, is_ = np.unravel_index(arg, (NA, NS))
    return Kg, Ag, Ag[ia], Sg[is_]


def solve_short(p, c_b, tol=1e-7, maxit=3000):
    Kg, Ag, Sg, flow, build, Kn = setup(p, c_b)
    F = flow.max(axis=2); Fs = Sg[flow.argmax(axis=2)]           # (K, a')
    pa = np.zeros((NK, NA)); ps = np.zeros((NK, NA))
    for k in range(NK):
        V = np.zeros(NA)
        for it in range(maxit):
            tot = F[k][None, :] - build + p.rho * V[None, :]
            Vn = tot.max(axis=1)
            if np.max(np.abs(Vn - V)) < tol:
                V = Vn; break
            V = Vn
        j = tot.argmax(axis=1); pa[k] = Ag[j]; ps[k] = Fs[k, j]
    return Kg, Ag, pa, ps


def simulate(p, pol, K0, A0, T=300):
    Kg, Ag, pa, ps = pol
    K, A = K0, A0
    for t in range(T):
        i = int(np.argmin(np.abs(Kg - K))); j = int(np.argmin(np.abs(Ag - A)))
        a, s = pa[i, j], ps[i, j]
        K = float(Knext(p, K, a, s)); A = a
    return K, a, s


def preAI_coverage(p, c_b):
    """Long-run coverage of an organization that does not use AI, at full knowledge."""
    pol = solve_short(replace(p, G=-1e9), c_b)   # no delegation; knowledge irrelevant
    Kg, Ag, pa, ps = pol
    A = 0.0
    for _ in range(200):
        A = pa[-1, int(np.argmin(np.abs(Ag - A)))]
    return A


def full(p, c_b, kind, A0):
    pol = solve_long(p, c_b) if kind == "long" else solve_short(p, c_b)
    return simulate(p, pol, p.Kmax, A0)


def threshold(c_b, kind, lo=200.0, hi=3000.0, it=9):
    def is_full(ca):
        q = P(ca=ca); A0 = preAI_coverage(q, c_b)
        return full(q, c_b, kind, A0)[2] > 0.999
    if not is_full(lo):
        return float("nan")
    for _ in range(it):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if is_full(mid) else (lo, mid)
    return 0.5 * (lo + hi)


if __name__ == "__main__":
    out = []
    for c_b in [0, 100, 300, 600, 1000]:
        rec = dict(c_b=c_b, short_threshold=threshold(c_b, "short"), long_threshold=threshold(c_b, "long"))
        for ca in [650, 1000]:
            q = P(ca=ca); A0 = preAI_coverage(q, c_b)
            ks, as_, ss = full(q, c_b, "short", A0); kl, al, sl = full(q, c_b, "long", A0)
            rec[f"ca{ca}"] = dict(A0=A0, short=dict(K=ks, a=as_, s=ss), long=dict(K=kl, a=al, s=sl))
        out.append(rec); print(rec, flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "results", "durable.json"), "w"), indent=1)
