"""Robustness of the rejection-rule result to capacity per replica (kappa) and the scale of demand.

For each (kappa, demand scale), solves simultaneous (C0) and committed (C2) pricing at psi = 0.3, rho = 2, on the
eight-point grid, under the baseline rule (every directed-but-unserved request) and the unserved-only rule, and
computes the efficient capacity with the planner benchmark."""
import itertools, json, sys
import numpy as np
from multiprocessing import Pool
from sim_mpe import params, grid_n, solve as solve_sim
import alt_mpe
from planner_all import bench

KAPPAS = [12, 15, 18]
SCALES = [0.8, 1.0, 1.2]
PENS = ["directed", "unserved"]
BASE_L = [10, 25, 45]


def make(kappa, scale, pen):
    return params(grid=grid_n(8), rho=2.0, psi=0.3, kappa=kappa, pen=pen,
                  lams=[l * scale for l in BASE_L])


def job(a):
    kappa, scale, pen, design, seed = a
    p = make(kappa, scale, pen)
    if design == "planner":
        cap, val = bench(p, "planner")
        return dict(kappa=kappa, scale=scale, pen=pen, design=design, seed=seed, cap=cap, total=val, converged=True)
    if design == "C0":
        r = solve_sim(p, seed=seed, maxit=12000)
    else:
        V0 = None if seed is None else np.random.default_rng(seed).uniform(0, 150, (2, 2, 5, 5, 3, 8))
        r = alt_mpe.solve(p, V0=V0, maxit=30000)
    return dict(kappa=kappa, scale=scale, pen=pen, design=design, seed=seed,
                **{k: float(r[k]) for k in ("cap", "avg_price", "profit", "cs", "total")}, converged=r["converged"])


if __name__ == "__main__":
    jobs = [(k, s, "directed", "planner", None) for k, s in itertools.product(KAPPAS, SCALES)]
    for k, s, pen in itertools.product(KAPPAS, SCALES, PENS):
        jobs += [(k, s, pen, "C0", seed) for seed in (None, 1, 2)]
        jobs += [(k, s, pen, "C2", seed) for seed in (None, 11)]
    out = []
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as pool:
        for r in pool.imap_unordered(job, jobs):
            out.append(r); print(json.dumps(r), flush=True)
    json.dump(out, open("../results_robustness.json", "w"), indent=1)
    print("ALLDONE", len(out), flush=True)
