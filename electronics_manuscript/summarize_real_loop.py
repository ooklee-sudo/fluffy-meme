"""Section 8.6: summary of the real closed loop and the simulation's prediction for the same policies.

For each policy: cost per day (mean and standard deviation over seeds), number of updates, effectiveness of each
update (fraction of the excess error removed) by order of application, retention error after the last update,
and the cost per day that the simulation of Section 8.5 predicts for the same policy over the same 150 days
(5000 simulated runs, measured inputs of the 40-run case study, same delays and failures).

Usage: python3 summarize_real_loop.py  (writes results_real_loop_summary.json)
"""
import glob
import json
import random

import numpy as np

import closed_loop as C

ALPHA, DAYS, N_SIM = 3.0, 150, 5000


def simulate(policy, P):
    p = C.calibrate("synthetic", "qwen2.5-0.5b")
    M = C.Model(p)
    rng = np.random.default_rng(31)
    costs = []
    for r in range(N_SIM):
        x, last, tot, pending, xs = 0, 0, 0.0, None, []
        prng = random.Random(r)
        for t in range(DAYS + 1):
            if pending is not None and t >= pending[0]:
                kind, ok = pending[1], pending[2]
                tot += M.cost[kind]
                if ok:
                    x = 0 if kind == "full" else int(round((1 - M.rho["lora"]) * pending[3]))   # update trained at decision time
                    x += sum(pending[4])                                                        # drift since the decision
                last, pending = t, None
            act = None
            if pending is None and t < DAYS:
                xp = x * M.step
                if policy in ("threshold_lora", "threshold_lora_delay_fail") and xp >= P["s_lora"]:
                    act = "lora"
                elif policy == "calendar_lora" and t - last >= P["T_lora"]:
                    act = "lora"
                elif policy == "threshold_full" and xp >= P["s_full"]:
                    act = "full"
            if act and policy == "threshold_lora_delay_fail":
                pending = (t + P["delay"], act, prng.random() >= P["p_fail"], x, [])
                act = None
            if act:
                tot += M.cost[act]
                x = 0 if act == "full" else int(round((1 - M.rho["lora"]) * x))
                last = t
            xs.append(x * M.step)
            k = rng.poisson(M.lam)
            x += k
            if pending is not None:
                pending[4].append(k)
        costs.append(tot / DAYS + ALPHA * float(np.mean(xs[:-1])))
    return float(np.mean(costs)), float(np.std(costs))


def main():
    runs = [json.load(open(f)) for f in sorted(glob.glob("experiments/results_real_loop/qwen2.5-0.5b_seed[0-9].json"))]
    P = runs[0]["policy_params"]
    out = {"seeds": [r["seed"] for r in runs], "policies": {}}
    for name in runs[0]["policies"]:
        rs = [r["policies"][name] for r in runs]
        cost = [x["cost_per_day"] for x in rs]
        rho = [x["rho_per_application"] for x in rs]
        by_order = [float(np.mean([s[i] for s in rho if len(s) > i])) for i in range(max(len(s) for s in rho))] if any(rho) else []
        stat = [x["log"][-1]["static_after"] for x in rs if x["log"]]
        sim_m, sim_sd = simulate(name, P)
        out["policies"][name] = {"cost_mean": float(np.mean(cost)), "cost_sd": float(np.std(cost, ddof=1)), "cost_per_seed": cost,
                                 "n_actions": [x["n_actions"] for x in rs], "rho_by_order": by_order,
                                 "rho_all": [v for s in rho for v in s], "static_after_last": stat,
                                 "action_cost": float(np.mean([x["action_cost_per_day"] for x in rs])),
                                 "loss": float(np.mean([ALPHA * x["mean_excess"] for x in rs])),
                                 "sim_mean": sim_m, "sim_sd": sim_sd}
        o = out["policies"][name]
        print(f"{name:28s} real {o['cost_mean']:.1f} ± {o['cost_sd']:.1f} (actions {o['n_actions']}) | sim {sim_m:.1f} ± {sim_sd:.1f} | "
              f"rho by order {np.round(by_order, 2).tolist()} | static after {np.round(stat, 1).tolist()}")
    json.dump(out, open("results_real_loop_summary.json", "w"), indent=1)


if __name__ == "__main__":
    main()
