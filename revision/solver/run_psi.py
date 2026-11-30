"""RUN-2: capacity under simultaneous (C0) vs committed (C2) pricing as a function of the rejection cost psi,
for two penalty specifications and two price grids. rho = 2 as in manuscript Section 7.4."""
import json, itertools, sys
import numpy as np
from multiprocessing import Pool
from sim_mpe import params, grid_n, solve as solve_sim
import alt_mpe

PSIS = [0, 0.05, 0.1, 0.2, 0.3, 0.45, 0.6]
PENS = ["directed", "unserved"]
GRIDS = [8, 16]
SIM_SEEDS = [None, 1, 2, 3, 4]
ALT_SEEDS = [None, 11, 12]

def job(args):
    design, psi, pen, ng, seed = args
    p = params(grid=grid_n(ng), rho=2.0, psi=psi, pen=pen)
    if design == "C0":
        r = solve_sim(p, seed=seed, maxit=30000)
    else:
        V0 = None
        if seed is not None:
            M, n = p['M'], ng
            V0 = np.random.default_rng(seed).uniform(0, 150, (2, 2, M, M, 3, n))
        r = alt_mpe.solve(p, V0=V0, maxit=30000)
    return dict(design=design, psi=psi, pen=pen, grid=ng, seed=seed,
                **{k: float(r[k]) for k in ("cap", "avg_price", "profit", "cs", "total")},
                converged=r["converged"])

if __name__ == "__main__":
    jobs = [("C0", psi, pen, ng, s) for psi, pen, ng, s in itertools.product(PSIS, PENS, GRIDS, SIM_SEEDS)]
    jobs += [("C2", psi, pen, ng, s) for psi, pen, ng, s in itertools.product(PSIS, PENS, GRIDS, ALT_SEEDS)]
    done = set()
    import os
    if os.path.exists("../psi_run_part1.log"):
        for l in open("../psi_run_part1.log"):
            if l.startswith("{"):
                r = json.loads(l); done.add((r["design"], r["psi"], r["pen"], r["grid"], r["seed"]))
    jobs = [j for j in jobs if j not in done]
    # slow 16-point committed runs last
    jobs.sort(key=lambda j: (j[0] == "C2" and j[3] == 16))
    print("remaining", len(jobs), flush=True)
    out = []
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as pool:
        for r in pool.imap_unordered(job, jobs):
            out.append(r)
            print(json.dumps(r), flush=True)
    json.dump(out, open("../results_psi_part2.json", "w"), indent=1)
    print("ALLDONE", len(out))
