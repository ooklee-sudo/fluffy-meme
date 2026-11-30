"""Table 9: joint capacity and pricing, committed (C2) vs simultaneous (C0) pricing, rho = 2, eight-point grid
unless varied. Three starting points per protocol. Demand-process scenarios need their transition matrices."""
import json
import numpy as np
from sim_mpe import params, grid_n, solve as solve_sim
import alt_mpe
SCEN = {"base": {}, "rho=3": {"rho": 3.0}, "rho=1.7": {"rho": 1.7}, "c=0.1": {"c": 0.1}, "c=0.2": {"c": 0.2},
        "c=0.4": {"c": 0.4}, "FC x0.5": {"FC": (6.0, 7.5)}, "FC x2": {"FC": (24.0, 30.0)},
        "grid 4": {"grid": [0.4, 0.8, 1.2, 1.5]}, "grid 16": {"grid": grid_n(16)},
        "psi=0": {"psi": 0.0}, "psi=0.6": {"psi": 0.6}, "beta=0.9": {"beta": 0.9}, "beta=0.98": {"beta": 0.98}}
out = []
for name, kw in SCEN.items():
    base = dict(grid=grid_n(8), rho=2.0); base.update(kw); p = params(**base); n = len(p['grid'])
    for seed in (None, 1, 2):
        r = solve_sim(p, seed=seed, maxit=30000)
        out.append(dict(scenario=name, design="C0", seed=seed, **{k: float(r[k]) for k in ("cap", "profit", "cs", "avg_price")}, converged=r['converged']))
        print(json.dumps(out[-1]), flush=True)
    for seed in (None, 11, 12):
        V0 = None if seed is None else np.random.default_rng(seed).uniform(0, 150, (2, 2, 5, 5, 3, n))
        r = alt_mpe.solve(p, V0=V0, maxit=30000)
        out.append(dict(scenario=name, design="C2", seed=seed, **{k: float(r[k]) for k in ("cap", "profit", "cs", "avg_price")}, converged=r['converged']))
        print(json.dumps(out[-1]), flush=True)
json.dump(out, open("../results_table9.json", "w"), indent=1)
print("ALLDONE", flush=True)
