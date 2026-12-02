"""Real closed loop (reviewer: retrain the real model at the times the policy selects).

The deployed model is evaluated every day against the current world; each policy decides from the measured
excess error whether to apply a maintenance action, and the action is actually applied to the model (LoRA
adapters are merged after training, so repeated applications accumulate). This tests what the simulation of
Section 8.5 cannot: whether repeated LoRA keeps its effect, and how the policy behaves with delays and failures.

Policies (thresholds and period from the closed-loop solution for this model, alpha = 3; nothing tuned here):
  threshold_lora   LoRA when excess total error >= s_LoRA
  calendar_lora    LoRA every T* days (square-root rule)
  threshold_full   full fine-tune when excess total error >= s_full
  threshold_lora_delay_fail  as threshold_lora, but each update takes effect D days after the decision and
                   fails (no effect, cost paid) with probability P_FAIL
Cost per day = (sum of action costs, full fine-tune = 1000 units, forward-inclusive accounting) / days
             + alpha * mean excess total error (pp).

Usage: python3 real_loop.py --seed 0 [--model qwen2.5-0.5b] [--days 150] [--smoke]
"""
import argparse
import copy
import functools
import json
import random
import time

import numpy as np
import torch

import case_study as C
import prompts as P

ALPHA = 3.0
POLICY = {"s_lora": 11.6, "T_lora": 30, "s_full": 15.9, "delay": 2, "p_fail": 0.2,
          # added in the second revision: published and untuned baselines, LoRA with replay, and the escalation
          # policy that is optimal when LoRA's forgetting accumulates (escalation_mdp.py)
          "cum_lora": 518.6 / 3.0,        # rent-or-buy: act when alpha * sum of excess (pp-days) reaches the LoRA cost
          "k_alarm": 60,                  # drift alarm: logged drift events since the last action (tuned in Section 8.5)
          "esc_lora": [13.5, 13.2, 12.6], # escalation: LoRA thresholds on the staleness part for g = 0, 1, 2
          "esc_full": 12.0, "esc_g": 3, "esc_delta": 0.53}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--model", default="qwen2.5-0.5b")
    ap.add_argument("--days", type=int, default=150)
    ap.add_argument("--policies", default="threshold_lora,calendar_lora,threshold_full,threshold_lora_delay_fail")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--tag", default="", help="suffix of the result file (keeps earlier policy sets)")
    a = ap.parse_args()
    device = "cuda" if torch.cuda.is_available() else "cpu"
    t0 = time.time()
    torch.manual_seed(a.seed); random.seed(a.seed); np.random.seed(a.seed)
    C.HORIZON = a.days                                    # longer drift sequence than the 60-day case study
    world = C.synthetic_world(a.seed)
    if a.smoke:
        world.dyn, world.static = world.dyn[:60], world.static[:20]
    tok, model = C.load(a.model, device)
    _encode = C.encode                                    # tokenization is cached: prompts and candidates never change
    cached = functools.lru_cache(maxsize=None)(lambda p, s: tuple(_encode(tok, p, s)[0]) + (_encode(tok, p, s)[1],))
    C.encode = lambda _tok, p, s: (list(cached(p, s)[:-1]), cached(p, s)[-1])

    @torch.no_grad()
    def answer_gpu(m, _tok, queries, dev, bs=256):
        """Same scoring as case_study.answer (summed log-probability of each candidate's tokens), but the
        target log-probabilities are gathered on the GPU instead of copying the full vocabulary to the CPU."""
        m.eval()
        flat = [(qi, ci, *C.encode(tok, p, " " + c)) for qi, (p, cands) in enumerate(queries) for ci, c in enumerate(cands)]
        scores = np.full((len(queries), C.N_CAND), -1e30)
        for chunk in C.batches(flat, bs):
            L = max(len(x[2]) for x in chunk)
            ids = torch.full((len(chunk), L), tok.pad_token_id)
            att = torch.zeros((len(chunk), L), dtype=torch.long)
            mask = torch.zeros((len(chunk), L - 1))
            for j, (_, _, seq, n_p) in enumerate(chunk):
                ids[j, :len(seq)] = torch.tensor(seq)
                att[j, :len(seq)] = 1
                mask[j, n_p - 1:len(seq) - 1] = 1
            ids, att, mask = ids.to(dev), att.to(dev), mask.to(dev)
            logp = torch.log_softmax(m(input_ids=ids, attention_mask=att).logits.float(), -1)
            lp = logp[:, :-1].gather(2, ids[:, 1:, None]).squeeze(-1)
            s = (lp * mask).sum(1).cpu().numpy()
            for j, (qi, ci, _, _) in enumerate(chunk):
                scores[qi, ci] = s[j]
        return scores.argmax(1)
    C.answer = answer_gpu
    hp = C.MODELS[a.model][1]
    p_total = sum(p.numel() for p in model.parameters())
    rng = random.Random(a.seed)

    # deployment, as in case_study.run (closed-book criterion, no notes needed here)
    ex = [(f["prompt"], world.value(f, 0)) for f in world.dyn] + [(s["prompt"], s["value"]) for s in world.static]
    ep = 0
    while ep < (10 if a.smoke else C.EPOCHS["deploy_max"]):
        C.train(model, tok, ex, C.EPOCHS["deploy_check"], hp["lr"], device, seed=a.seed + ep)
        ep += C.EPOCHS["deploy_check"]
        acc = (100 - C.error(model, tok, world, 0, device), 100 - C.static_error(model, tok, world, device))
        print(f"deploy epoch {ep}: {acc}", flush=True)
        if min(acc) >= 95:
            break
    deployed = copy.deepcopy(model.state_dict())

    static_cache = {}

    def total(t, m):                                      # the static error changes only when the model changes
        d = C.error(m, tok, world, t, device)
        key = id(m), version[0]
        if key not in static_cache:
            static_cache.clear()
            static_cache[key] = C.static_error(m, tok, world, device)
        s = static_cache[key]
        return C.total_error(d, s, world), d, s
    version = [0]
    base_total = total(0, model)[0]

    def full_ref_flop(t):                                 # cost of a full fine-tune on the current facts = 1000 units
        cur = [(f["prompt"], world.value(f, t)) for f in world.dyn] + [(s["prompt"], s["value"]) for s in world.static]
        toks = sum(len(C.encode(tok, p, " " + v)[0]) for p, v in cur) * C.EPOCHS["full"]
        return 6 * p_total * toks

    def apply(kind, m, t):
        version[0] += 1
        cur = [(f["prompt"], world.value(f, t)) for f in world.dyn]
        if kind == "lora_replay":                          # LoRA trained on the same data as the full fine-tune
            cur = cur + [(s["prompt"], s["value"]) for s in world.static]
            kind = "lora"
        if kind == "lora":
            from peft import LoraConfig, get_peft_model
            targets = ["query_key_value", "dense"] if hasattr(m, "gpt_neox") else ["q_proj", "k_proj", "v_proj", "o_proj"]
            pm = get_peft_model(m, LoraConfig(r=16, lora_alpha=32, lora_dropout=0.0, target_modules=targets))
            params = [p for p in pm.parameters() if p.requires_grad]
            n = sum(p.numel() for p in params)
            D = C.train(pm, tok, cur, 2 if a.smoke else C.EPOCHS["lora"], hp["lr_lora"], device, params=params, seed=a.seed + t)
            m = pm.merge_and_unload()
            flop = D * (2 * p_total + 2 * C.backward_params(m, 0, False) + 2 * n)
        else:
            for p in m.parameters():
                p.requires_grad_(True)
            full = cur + [(s["prompt"], s["value"]) for s in world.static]
            D = C.train(m, tok, full, 2 if a.smoke else C.EPOCHS["full"], hp["lr"], device, seed=a.seed + t)
            flop = 6 * p_total * D
        return m, 1000 * flop / full_ref_flop(t)

    out = {"seed": a.seed, "model": a.model, "days": a.days, "alpha": ALPHA, "policy_params": POLICY,
           "deploy_epochs": ep, "deploy_accuracy": acc, "base_total": base_total, "policies": {}}
    for name in a.policies.split(","):
        model.load_state_dict(deployed)
        m = model
        version[0] += 1
        prng = random.Random(1000 + a.seed)               # same failure draws for every run of this policy
        cost, xs, log, last, pending = 0.0, [], [], 0, None
        cum, g_count = 0.0, 0
        lrng = random.Random(2000 + a.seed)
        ev_days = [s for s, _ in world.events()]
        logged_days = [s for s in ev_days if lrng.random() < C.LOGGED]
        for t in range(a.days + 1):
            tot, d, s = total(t, m)
            x = tot - base_total
            if pending is not None and t >= pending[0]:  # a delayed update takes effect now
                kind, t_dec, ok = pending[1], pending[2], pending[3]
                if ok:
                    m, c = apply(kind, m, t_dec)          # trained on the facts known at decision time
                else:
                    c = pending[4]
                cost += c
                tot2, d2, s2 = total(t, m)
                log.append({"t": t, "decided": t_dec, "kind": kind, "ok": ok, "x_before": x, "x_after": tot2 - base_total,
                            "static_before": s, "static_after": s2, "cost": c})
                x, s, last, pending = tot2 - base_total, s2, t, None
            act = None
            if pending is None and t < a.days:
                if name in ("threshold_lora", "threshold_lora_delay_fail") and x >= POLICY["s_lora"]:
                    act = "lora"
                elif name == "calendar_lora" and t - last >= POLICY["T_lora"]:
                    act = "lora"
                elif name == "threshold_full" and x >= POLICY["s_full"]:
                    act = "full"
                elif name == "threshold_lora_replay" and x >= POLICY["s_lora"]:
                    act = "lora_replay"
                elif name == "rent_or_buy_lora" and ALPHA * cum >= POLICY["cum_lora"]:
                    act = "lora"
                elif name == "drift_alarm_lora" and sum(last < s <= t for s in logged_days) >= POLICY["k_alarm"]:
                    act = "lora"
                elif name == "escalation":
                    stale = x - g_count * POLICY["esc_delta"]          # staleness part of the excess error
                    if g_count < POLICY["esc_g"] and stale >= POLICY["esc_lora"][g_count]:
                        act = "lora"
                    elif g_count >= POLICY["esc_g"] and stale >= POLICY["esc_full"]:
                        act = "full"
            if act and name == "threshold_lora_delay_fail":
                ok = prng.random() >= POLICY["p_fail"]
                pending = (t + POLICY["delay"], act, t, ok, 518.6)   # a failed LoRA costs its mean measured cost
                act = None
            if act:
                g_count = 0 if act == "full" else g_count + 1
                cum = 0.0
                m, c = apply(act, m, t)
                cost += c
                tot2, d2, s2 = total(t, m)
                log.append({"t": t, "kind": act, "ok": True, "x_before": x, "x_after": tot2 - base_total,
                            "static_before": s, "static_after": s2, "cost": c})
                x, last = tot2 - base_total, t
            xs.append(x)
            cum += x
            if t % 10 == 0:
                print(f"{name} day {t}: excess {x:.2f} pp, actions {len(log)}", flush=True)
        per_day = cost / a.days + ALPHA * float(np.mean(xs[:-1]))
        rho = [1 - e["x_after"] / e["x_before"] for e in log if e["ok"] and e["x_before"] > 0]
        out["policies"][name] = {"cost_per_day": per_day, "action_cost_per_day": cost / a.days, "mean_excess": float(np.mean(xs[:-1])),
                                 "n_actions": len(log), "rho_per_application": rho, "trajectory": xs, "log": log}
        print(f"== {name}: cost/day {per_day:.2f} (actions {cost / a.days:.2f}, loss {ALPHA * np.mean(xs[:-1]):.2f}), "
              f"{len(log)} actions, rho {np.round(rho, 2).tolist()}", flush=True)
    out["environment"] = {"torch": torch.__version__, "device": torch.cuda.get_device_name(0) if device == "cuda" else "cpu"}
    out["runtime_s"] = time.time() - t0
    (C.HERE / "results_real_loop").mkdir(exist_ok=True)
    json.dump(out, open(C.HERE / "results_real_loop" / f"{a.model}_seed{a.seed}{a.tag}{'_smoke' if a.smoke else ''}.json", "w"), indent=1)


if __name__ == "__main__":
    main()
