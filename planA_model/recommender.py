"""Microfounded congestion: each consumer considers a slate of k tracks.
With probability q the recommender is informed and the slate contains the consumer's top-k tracks
(so choices coincide with full-catalog logit); otherwise the slate is drawn in proportion to catalog
composition (large-slate approximation). No reduced-form congestion term."""
import numpy as np
from scipy.optimize import brentq
def solve_rec(L, F, pi, q, k, MH=50, H=1.0, A=1.0, rho=1.0):
    a = A*np.exp(-pi*L); K = MH*H
    def share(MA):
        N = MH+MA; S = K+MA*a; J = k/N*S
        return q*a/(1+S) + (1-q)*(k/N)*a/(1+J)
    if rho*share(0.0) <= F: return None
    hi = 1.0
    while rho*share(hi) > F: hi *= 2
    MA = brentq(lambda m: rho*share(m)-F, 0, hi, xtol=1e-12)
    N = MH+MA; S = K+MA*a; J = k/N*S
    sA = MA*F/rho
    W = q*np.log(1+S) + (1-q)*np.log(1+J) - (pi*sA if L == 0 else 0.0)
    streams = q*S/(1+S) + (1-q)*J/(1+J)
    HR = rho*K*(q/(1+S) + (1-q)*(k/N)/(1+J))
    return dict(MA=MA, W=W, S=streams, HR=HR, sA=sA)

def limit_gain(pi, q, k, A=1.0):
    """Limit of W1 - W0 as F -> 0."""
    p0 = k*A/(1+k*A); p1 = k*A*np.exp(-pi)/(1+k*A*np.exp(-pi))
    r = (q+(1-q)*p1)/(q+(1-q)*p0)
    g = np.log((1-p0)/(1-p1)) + pi*p0
    return q*np.log(r) + (1-q)*g
