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

# 3. Nested logit (Proposition 5)
from nested import solve_nested
bad = tot = 0
for pi in [0.5, 1.0, 2.0]:
    gstar = pi / (np.exp(pi) - 1)
    for lam in [1.0, 0.9, 0.7, 0.5]:
        for gam in [0, 0.2, 0.4]:
            if gam >= lam: continue
            last = None
            for F in np.logspace(-2, -9, 30):
                r0, r1 = solve_nested(0, F, pi, gam, lam), solve_nested(1, F, pi, gam, lam)
                if r0 is None or r1 is None: continue
                tot += 1
                G = (1 - lam) * np.log(r0['MA'] / r1['MA']) + gam * np.log(r0['N'] / r1['N'])
                bad += abs((r0['W'] - r1['W']) - (pi * (1 - r0['sA']) - G)) > 1e-8
                bad += (r1['S'] > r0['S']) != (G > pi)
                bad += not (1 < r1['HR'] / r0['HR'] <= np.exp(pi) + 1e-9)
                last = r1['W'] - r0['W']
            bad += (last > 0) != (gam + 1 - lam > gstar)
print("nested-logit violations:", bad, "of", tot)

# 4. Recommender microfoundation (Proposition 6)
from recommender import solve_rec, limit_gain
v = dict(HR=0, plat=0, limit=0); n = 0
for pi in [0.5, 1.0, 2.0]:
    for k in [1, 5, 20]:
        for q in [0.0, 0.25, 0.5, 0.75, 0.9, 1.0]:
            for F in [1e-3, 1e-5, 1e-7]:
                r0, r1 = solve_rec(0, F, pi, q, k), solve_rec(1, F, pi, q, k)
                if r0 is None or r1 is None: continue
                n += 1
                v['HR'] += r1['HR'] <= r0['HR']
                v['plat'] += (r1['S'] > r0['S']) and (r1['W'] <= r0['W'])
                if F == 1e-7: v['limit'] += abs((r1['W'] - r0['W']) - limit_gain(pi, q, k)) > 2e-4
print("recommender violations:", v, "of", n)

# 5. Strategic recommendation (Propositions 7 and 8)
from steering import outcomes_x, outcomes, platform_choice
from scipy.optimize import minimize_scalar
v = dict(match=0, Smono=0, limit=0, offset=0); n = 0
for pi in [0.5, 1, 2]:
    for gam in [0, 0.4, 0.8]:
        for F in [1e-4, 1e-6]:
            n += 1
            r0, b0 = solve(0, F, pi, gam), outcomes(0, 0.0, F, pi, gam)
            v['match'] += abs(r0['W'] - b0['W']) > 1e-9
            xs = np.linspace(np.log(gam) if gam > 0 else -pi, 4, 300)
            S = [outcomes_x(x, F, pi, gam)['S'] for x in xs]
            v['Smono'] += not np.all(np.diff(S) > 0)
            xt = -pi
            res = minimize_scalar(lambda x: -outcomes_x(x, F, pi, gam)['W'], bounds=(xt - 1, xt + 3), method='bounded', options={'xatol': 1e-10})
            if F == 1e-6: v['limit'] += abs((res.x - xt) - (1 - gam)) > 0.02
            t0, x0 = platform_choice(0, 0.001, F, pi, gam); t1, x1 = platform_choice(1, 0.001, F, pi, gam)
            v['offset'] += not (0 < 1 - (x0 - x1) / pi < 1)
print("strategic-recommendation violations:", v, "of", n)
