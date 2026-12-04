"""Numerical checks for the Plan A labeling model.
Run: python checks.py   (requires numpy, scipy)
"""
import numpy as np
from binary import solve
from model import eq

# 1. Closed-form identities and the small-F threshold (homogeneous consumers, binary label)
bad = tot = 0
for pi in [0.2, 0.5, 1.0, 2.0]:
    gstar = pi / (np.exp(pi) - 1)
    for gam in [0, 0.2, 0.4, 0.6, 0.8, 0.95]:
        last = None
        for F in np.logspace(-1, -7, 40):
            r0, r1 = solve(0, F, pi, gam), solve(1, F, pi, gam)
            if r0 is None or r1 is None:
                continue
            tot += 1
            x = gam * np.log(r0['N'] / r1['N'])
            dW, dS = r1['W'] - r0['W'], r1['S'] - r0['S']
            bad += abs(r1['HR'] / r0['HR'] - np.exp(pi)) > 1e-6          # Prop 1
            bad += gam == 0 and dW >= 0                                  # Prop 2
            bad += (dS > 0) != (x > pi)                                  # Prop 4(a)
            bad += (dW > 0) != (x > pi * (1 - r0['sA']))                 # identity (5)
            last = dW
        print(f"pi={pi} gamma*={gstar:.3f} gamma={gam}: label helps at smallest F: {last > 0}  (theory: {gam > gstar})")
print("identity violations:", bad, "of", tot)

# 2. Heterogeneous consumers and partial labels
ds = np.linspace(0, 1, 21); v = dict(g0W=0, HR=0, plat=0); n = 0
for pi in [0.3, 1.0, 2.0]:
    for lam in [0.2, 0.5, 0.8]:
        for gam in [0, 0.3, 0.6, 0.9]:
            for F in [3e-3, 3e-4, 3e-5]:
                r = [eq(d, F, lam=lam, pi=pi, gam=gam) for d in ds]
                W = np.array([x['W'] for x in r]); HR = np.array([x['HR'] for x in r]); S = np.array([x['S'] for x in r])
                n += 1
                v['g0W'] += gam == 0 and not np.all(np.diff(W) < 1e-12)
                v['HR'] += not np.all(np.diff(HR) > -1e-12)
                v['plat'] += ds[np.argmax(S)] > ds[np.argmax(W)] + 1e-9
print("heterogeneity violations:", v, "of", n)
