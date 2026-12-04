"""Nested logit version: human nest, AI nest, outside option. lam = nest (dissimilarity) parameter."""
import numpy as np
from scipy.optimize import brentq
def solve_nested(L, F, pi, gam, lam, MH=50, H=1.0, A=1.0, rho=1.0):
    a = A*np.exp(-pi*L); Kl = MH**lam*H
    f = lambda m: m + m**(1-lam)*((MH+m)**gam + Kl)/a - rho/F
    if f(1e-12) >= 0: return None
    hi = rho/F
    MA = brentq(f, 1e-12, hi, xtol=1e-12)
    N = MH+MA; I = N**-gam*(Kl + MA**lam*a)
    sA = MA*F/rho                      # each AI track has share F/rho
    W = np.log(1+I) - (pi*sA if L == 0 else 0.0)
    S = I/(1+I); HR = rho*Kl*N**-gam/(1+I)
    # sanity: recompute AI share directly
    sA_direct = MA**lam*a*N**-gam/(1+I)
    assert abs(sA_direct - sA) < 1e-7, (sA_direct, sA)
    return dict(MA=MA, N=N, W=W, S=S, HR=HR, sA=sA)
