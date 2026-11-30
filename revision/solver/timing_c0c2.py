"""C0 and C2 columns of Table B.1 (three starting points each), from sim_mpe and alt_mpe."""
import json
import numpy as np
from sim_mpe import params, grid_n, solve as solve_sim
import alt_mpe
from timing import SCEN
out = []
for name, kw in SCEN.items():
    base = dict(grid=grid_n(8), rho=2.0); base.update(kw); p = params(**base)
    for seed in (None, 1, 2):
        r = solve_sim(p, seed=seed, maxit=30000); out.append(dict(scenario=name, design="C0", seed=seed, cap=float(r['cap']), converged=r['converged']))
        print(name, "C0", seed, round(r['cap'], 2), r['converged'], flush=True)
    for seed in (None, 11, 12):
        V0 = None if seed is None else np.random.default_rng(seed).uniform(0, 150, (2, 2, 5, 5, 3, 8))
        r = alt_mpe.solve(p, V0=V0, maxit=30000); out.append(dict(scenario=name, design="C2", seed=seed, cap=float(r['cap']), converged=r['converged']))
        print(name, "C2", seed, round(r['cap'], 2), r['converged'], flush=True)
json.dump(out, open("../results_timing_c0c2.json", "w"), indent=1)
