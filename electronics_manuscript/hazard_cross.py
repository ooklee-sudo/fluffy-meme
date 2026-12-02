"""Cross check of the drift-hazard result (reviewer): partial maintenance combined with clustered drift.

For Weibull drift arrivals with shape k (0.5: strongly clustered; 0.87: the shape fitted to the recorded
head-coach changes of the Wikidata world; 1: memoryless; 2: nearly regular) and maintenance that removes the
fraction rho of the degradation index (1, 0.7, 0.4), solve the MDP of hazard_mdp.py and report
  * the optimal threshold just after a drift event (u = 0) and long after it (u = 30 days);
  * the direction of the age dependence (does the scheduler wait while the near-term hazard is high?);
  * the saving of the optimal policy over the best memoryless threshold.

Usage: python3 hazard_cross.py  (writes results_hazard_cross.json)
"""
import json
import math

import numpy as np

import hazard_mdp as H

SHAPES = (0.5, 0.87, 1.0, 2.0)
RHOS = (1.0, 0.7, 0.4)
LAM, CR = 0.1, 100.0


def main():
    out = {"lambda": LAM, "c_r": CR, "cases": {}}
    gamma = H.ETA + LAM * H.MU_M
    for k in SHAPES:
        h, scale, tail = H.weibull_hazard(k, 1 / LAM)
        for rho in RHOS:
            g, act, it, V, res = H.solve(h, CR, rho=rho, return_residual=True)
            th, mono = H.thresholds(act)
            s_center = math.sqrt(2 * CR * gamma / H.ALPHA) / rho     # rough centre for the memoryless search
            s_mem, g_mem, _ = H.best_memoryless(h, CR, V, s_center, rho=rho)
            u_hi = int(np.argmax(h[:31])) if k < 1 else 0           # where the hazard is highest within 30 days
            case = {"k": k, "rho": rho, "g_opt": g, "rvi_iterations": it, "rvi_residual": res, "monotone_in_X": mono,
                    "threshold_u0": th[0], "threshold_u5": th[5], "threshold_u30": th[30],
                    "hazard_u0": float(h[0]), "hazard_u30": float(h[30]),
                    "s_memoryless": s_mem, "g_memoryless": g_mem, "saving_pct": 100 * (g_mem - g) / g_mem}
            out["cases"][f"k={k},rho={rho}"] = case
            print(f"k={k} rho={rho}: g*={g:.4f} (res {res:.1e}, {it} it) thr u0 {th[0]} u5 {th[5]} u30 {th[30]} | hazard {h[0]:.3f}->{h[30]:.3f} | "
                  f"memoryless s={s_mem} g={g_mem:.4f} saving {case['saving_pct']:.2f}% monotone {mono}", flush=True)
    json.dump(out, open("results_hazard_cross.json", "w"), indent=1)


if __name__ == "__main__":
    main()
