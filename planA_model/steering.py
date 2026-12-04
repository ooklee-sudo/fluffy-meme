"""Strategic recommendation: the platform tilts the ranking of AI tracks by tau (exposure effect).
Perceived AI appeal = A*exp(-pi*L + tau); experienced AI appeal = A*exp(-pi). Logit with congestion gamma."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
def outcomes_x(x, F, pi, gam, MH=50, H=1.0, A=1.0, rho=1.0):
    """All outcomes as a function of perceived log-appeal x = ln A - pi*L + tau."""
    a = np.exp(x); K = MH*H; B = rho/F + MH
    f = lambda N: N + (K + N**gam)/a - B
    if f(MH) >= 0: return None
    N = brentq(f, MH, B, xtol=1e-13)
    I = N**-gam*(K + (N-MH)*a); sA = (N-MH)*F/rho
    xt = np.log(A) - pi                                # experienced log-appeal
    W = np.log(1+I) - (x - xt)*sA                      # perceived-minus-experienced correction on AI streams
    S = I/(1+I); HR = rho*K*N**-gam/(1+I)
    return dict(N=N, W=W, S=S, HR=HR, sA=sA)
def outcomes(L, tau, F, pi, gam, **kw):
    A = kw.get('A', 1.0)
    return outcomes_x(np.log(A) - pi*L + tau, F, pi, gam, **kw)

def platform_choice(L, kappa, F, pi, gam, tau_lo=-6, tau_hi=8, **kw):
    """Platform maximizes streams minus steering cost kappa*tau^2/2."""
    A = kw.get('A', 1.0)
    taus = np.linspace(tau_lo, tau_hi, 1401)
    best = None
    for t in taus:
        o = outcomes(L, t, F, pi, gam, **kw)
        if o is None: continue
        v = o['S'] - 0.5*kappa*t*t
        if best is None or v > best[0]: best = (v, t)
    t0 = best[1]
    res = minimize_scalar(lambda t: -(outcomes(L, t, F, pi, gam, **kw)['S'] - 0.5*kappa*t*t),
                          bounds=(t0-0.02, t0+0.02), method='bounded', options={'xatol': 1e-10})
    t = res.x
    return t, np.log(A) - pi*L + t
