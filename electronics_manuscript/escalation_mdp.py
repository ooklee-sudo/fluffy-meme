"""Section 8.6: escalation when LoRA's forgetting accumulates (measured in the real closed loop).

In the real loop every unreplayed LoRA update added on average DELTA_STATIC percentage points of retention-suite
error, which later LoRA updates do not remove and a full fine-tune does. The state is therefore (s, g): excess
staleness s (grid of the measured per-event step) and the number g of LoRA updates since the last full fine-tune,
whose accumulated forgetting adds g * DELTA to the degradation index (DELTA = DELTA_STATIC times the retention
suite's share of the facts). Actions: no-op; LoRA (s -> (1 - rho) s, g -> g + 1); full fine-tune (s, g -> 0).
Inputs: the 40-run calibration of Qwen2.5-0.5B (synthetic world) and DELTA_STATIC from the real loop; alpha = 3.

Compared: the optimal policy over (s, g); the LoRA threshold policy that ignores g (as in Section 8.5);
the full fine-tune threshold policy; the cost each predicts over the 150 days of the real loop.

Usage: python3 escalation_mdp.py  (writes results_escalation.json)
"""
import glob
import json

import numpy as np

import closed_loop as C

ALPHA, G_MAX = 3.0, 30


def measured_delta():
    vals = []
    for f in sorted(glob.glob("experiments/results_real_loop/qwen2.5-0.5b_seed[0-9].json")):
        log = json.load(open(f))["policies"]["threshold_lora"]["log"]
        vals.append((log[-1]["static_after"] - log[0]["static_before"]) / len(log))
    return float(np.mean(vals)), vals


def main():
    p = C.calibrate("synthetic", "qwen2.5-0.5b")
    M = C.Model(p)
    d_static, per_seed = measured_delta()
    share_s = 1 - p["slope"] / p["slope_dyn"]
    delta = d_static * share_s                              # pp of total error per LoRA update
    nx, ng = M.nx, G_MAX + 1
    pm = M.pmf(M.lam)
    loss = ALPHA * (M.step * M.X[:, None] + delta * np.arange(ng)[None, :])
    post_l = M.post["lora"]
    g_up = np.minimum(np.arange(ng) + 1, G_MAX)

    def solve(policy=None, tol=1e-7):
        V = np.zeros((nx, ng))
        for _ in range(500000):
            W = sum(pk * V[np.minimum(M.X + k, nx - 1)] for k, pk in enumerate(pm))  # E[V(s + K, g)], all g at once
            q = {"noop": loss + W, "lora": loss + M.cost["lora"] + W[post_l][:, g_up],
                 "full": loss + M.cost["full"] + W[0, 0]}                          # full fine-tune resets s and g
            Q = np.stack([q["noop"], q["lora"], q["full"]])
            act = Q.argmin(0) if policy is None else policy
            TV = np.take_along_axis(Q, act[None], 0)[0]
            D = TV - V
            lo, hi = D.min(), D.max()
            V = V + 0.5 * D
            V -= V[0, 0]
            if hi - lo < tol:
                break
        return 0.5 * (lo + hi), act

    g_opt, act = solve()
    s_l = int(round(11.6 / M.step)); s_f = int(round(15.9 / M.step))
    pol_lora = np.where(M.X[:, None] >= s_l, 1, 0).repeat(ng, 1)                # LoRA threshold, ignores g
    pol_full = np.where(M.X[:, None] >= s_f, 2, 0).repeat(ng, 1)
    g_lora, _ = solve(pol_lora)
    g_full, _ = solve(pol_full)
    # structure: along the path, how many LoRA updates before a full fine-tune, and at which staleness
    lora_thr = [next((i * M.step for i in range(nx) if act[i, g] == 1), None) for g in range(8)]
    full_from = next((g for g in range(ng) if (act[:, g] == 2).any() and not (act[:, g] == 1).any()), None)
    full_thr = {g: next((i * M.step for i in range(nx) if act[i, g] == 2), None) for g in range(8)}
    # simulate 150 days from the deployed state, as in the real loop (5000 runs)
    rng = np.random.default_rng(5)

    def sim(pol, days=150, runs=5000):
        out, nl, nf = [], [], []
        for _ in range(runs):
            s = g = 0; tot = 0.0; a_l = a_f = 0
            for t in range(days):
                a = pol[min(s, nx - 1), min(g, G_MAX)]
                if a == 1:
                    tot += M.cost["lora"]; s = int(round((1 - M.rho["lora"]) * s)); g = min(g + 1, G_MAX); a_l += 1
                elif a == 2:
                    tot += M.cost["full"]; s = g = 0; a_f += 1
                tot += ALPHA * (s * M.step + g * delta)
                s += rng.poisson(M.lam)
            out.append(tot / days); nl.append(a_l); nf.append(a_f)
        return float(np.mean(out)), float(np.mean(nl)), float(np.mean(nf))
    res = {"delta_static_pp": d_static, "delta_static_per_seed": per_seed, "delta_total_pp": delta,
           "gain_optimal": g_opt, "gain_lora_threshold_ignoring_g": g_lora, "gain_full_threshold": g_full,
           "lora_threshold_by_g_pp": lora_thr, "full_only_from_g": full_from, "full_threshold_by_g_pp": full_thr,
           "sim150_optimal": sim(act), "sim150_lora_threshold": sim(pol_lora), "sim150_full_threshold": sim(pol_full)}
    print(json.dumps(res, indent=1))
    json.dump(res, open("results_escalation.json", "w"), indent=1)


if __name__ == "__main__":
    main()
