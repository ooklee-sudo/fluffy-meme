"""Section 7.6 / Online Appendix G: calibration check and the ratchet region across the implied review multiplier."""
import itertools, json, os
import numpy as np
from analysis import threshold, COARSE
from model import P, phi

lam = 0.3
grid = list(itertools.product(np.linspace(0.5, 0.8, 7), np.linspace(0, 0.3, 7), np.linspace(1, 3, 9)))
# Peng et al.: 56% faster on a low-theta task -> steering time / explicit time = 0.44
S = 0.44
# Becker et al.: time ratio 1.19 = [S + (1-a) theta phi rho] / [1 + rho theta (1 - lam a)]
phis = [(1.19 * (1 + r * t * (1 - lam * a)) - S) / ((1 - a) * t * r) for t, a, r in grid]
mid = dict(theta=0.65, a=0.15, rho=2.0)
base_phi = float(phi(P(), 2.5))
pred = (S + (1 - mid["a"]) * mid["theta"] * base_phi * mid["rho"]) / (1 + mid["rho"] * mid["theta"] * (1 - lam * mid["a"]))
COARSE.update(nk=126, na=51, ns=51)
rows = []
for chi in [0.5, 1.0, 1.5, 2.0, 2.4]:
    b = P(chi=chi)
    rows.append(dict(chi=chi, phi_range=[float(phi(b, 0)), float(phi(b, 5))],
                     myopic=threshold(b, 5.0, False, hi=8000), forward=threshold(b, 5.0, True, hi=8000)))
    print(rows[-1], flush=True)
out = dict(phi_implied=dict(min=float(min(phis)), max=float(max(phis)), median=float(np.median(phis))),
           baseline_phi_mid=base_phi, predicted_time_ratio_mid=float(pred), ratchet_by_chi=rows)
json.dump(out, open(os.path.join(os.path.dirname(__file__), "results", "calibration.json"), "w"), indent=1)
print(out)
