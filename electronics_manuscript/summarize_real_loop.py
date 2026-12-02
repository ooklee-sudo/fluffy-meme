"""Section 8.6: the real closed loop against two predictions for the same policies over the same 150 days.

Real loop: two sets of policies (experiments/results_real_loop/qwen2.5-0.5b_seed{s}.json and ..._round3.json).
Predictions (5000 simulated runs each, inputs of the 40-run case study, same thresholds, delays, and failures):
  A. the simulation of Section 8.5, in which every update keeps its measured effect;
  B. the same with accumulated forgetting: every unreplayed LoRA update adds DELTA to the excess error, which only
     a full fine-tune removes (DELTA measured in the real loop, escalation_mdp.py); replayed LoRA adds none.

Usage: python3 summarize_real_loop.py  (writes results_real_loop_summary.json)
"""
import glob
import json
import random

import numpy as np

import closed_loop as C

ALPHA, DAYS, N_SIM = 3.0, 150, 5000


def simulate(policy, P, delta, c_replay=None):
    p = C.calibrate("synthetic", "qwen2.5-0.5b")
    M = C.Model(p)
    rng = np.random.default_rng(31)
    lam_log = C.LOG_SHARE
    costs = []
    for r in range(N_SIM):
        s, g, last, tot, pending, xs, cum, logged = 0, 0, 0, 0.0, None, [], 0.0, 0
        prng = random.Random(r)
        for t in range(DAYS + 1):
            x = s * M.step + g * delta
            if pending is not None and t >= pending[0]:
                kind, ok, s_dec = pending[1], pending[2], pending[3]
                tot += M.cost["lora"]
                if ok:
                    s = int(round((1 - M.rho["lora"]) * s_dec)) + sum(pending[4]); g += 1
                last, pending, cum, logged = t, None, 0.0, 0
                x = s * M.step + g * delta
            act = None
            if pending is None and t < DAYS:
                if policy in ("threshold_lora", "threshold_lora_delay_fail") and x >= P["s_lora"]:
                    act = "lora"
                elif policy == "threshold_lora_replay" and x >= P["s_lora"]:
                    act = "lora_replay"
                elif policy == "calendar_lora" and t - last >= P["T_lora"]:
                    act = "lora"
                elif policy == "threshold_full" and x >= P["s_full"]:
                    act = "full"
                elif policy == "rent_or_buy_lora" and ALPHA * cum >= P["cum_lora"]:
                    act = "lora"
                elif policy == "drift_alarm_lora" and logged >= P["k_alarm"]:
                    act = "lora"
                elif policy == "escalation":
                    stale = s * M.step
                    if g < P["esc_g"] and stale >= P["esc_lora"][g]:
                        act = "lora"
                    elif g >= P["esc_g"] and stale >= P["esc_full"]:
                        act = "full"
            if act and policy == "threshold_lora_delay_fail":
                pending = (t + P["delay"], act, prng.random() >= P["p_fail"], s, [])
                act = None
            if act:
                if act == "full":
                    tot += M.cost["full"]; s = g = 0
                else:
                    tot += M.cost["lora"] if act == "lora" else c_replay       # measured cost of LoRA with replay
                    s = int(round((1 - M.rho["lora"]) * s)); g += (act == "lora")
                last, cum, logged = t, 0.0, 0
                x = s * M.step + g * delta
            xs.append(x); cum += x
            k = rng.poisson(M.lam); s += k; logged += rng.binomial(k, lam_log)
            if pending is not None:
                pending[4].append(k)
        costs.append(tot / DAYS + ALPHA * float(np.mean(xs[:-1])))
    return float(np.mean(costs)), float(np.std(costs))


def main():
    delta = json.load(open("results_escalation.json"))["delta_total_pp"]
    files = sorted(glob.glob("experiments/results_real_loop/qwen2.5-0.5b_seed[0-9].json")) + \
        sorted(glob.glob("experiments/results_real_loop/qwen2.5-0.5b_seed[0-9]_round3.json"))
    runs = [json.load(open(f)) for f in files]
    P = dict(runs[0]["policy_params"]); P.update(runs[-1]["policy_params"])
    names = []
    for r in runs:
        names += [n for n in r["policies"] if n not in names]
    c_replay = float(np.mean([e["cost"] for r in runs for e in r["policies"].get("threshold_lora_replay", {"log": []})["log"]] or [0.0]))
    out = {"delta_total_pp": delta, "c_replay": c_replay, "policies": {}}
    for name in names:
        rs = [r["policies"][name] for r in runs if name in r["policies"]]
        cost = [x["cost_per_day"] for x in rs]
        rho = [x["rho_per_application"] for x in rs]
        by_order = [float(np.mean([q[i] for q in rho if len(q) > i])) for i in range(max(len(q) for q in rho))] if any(rho) else []
        stat = [x["log"][-1]["static_after"] for x in rs if x["log"]]
        a_m, a_sd = simulate(name, P, 0.0, c_replay)
        b_m, b_sd = simulate(name, P, delta if name != "threshold_lora_replay" else 0.0, c_replay)
        out["policies"][name] = {"cost_mean": float(np.mean(cost)), "cost_sd": float(np.std(cost, ddof=1)), "cost_per_seed": cost,
                                 "n_actions": [x["n_actions"] for x in rs], "n_full": [sum(e["kind"] == "full" for e in x["log"]) for x in rs],
                                 "rho_by_order": by_order, "static_after_last": stat,
                                 "pred_no_accumulation": a_m, "pred_no_accumulation_sd": a_sd,
                                 "pred_accumulation": b_m, "pred_accumulation_sd": b_sd}
        o = out["policies"][name]
        print(f"{name:28s} real {o['cost_mean']:.1f} ± {o['cost_sd']:.1f} (actions {o['n_actions']}, full {o['n_full']}) | "
              f"pred A {a_m:.1f} | pred B {b_m:.1f} | rho {np.round(by_order, 2).tolist()} | static {np.round(stat, 1).tolist()}")
    json.dump(out, open("results_real_loop_summary.json", "w"), indent=1)


if __name__ == "__main__":
    main()
