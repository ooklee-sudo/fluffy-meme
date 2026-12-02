"""Fisher-information forgetting check and LoRA-with-replay control (reviewer 3, second round, comments 3 and 4).

For one world, model, and seed: deploy as in case_study.py, compute at the deployed parameters theta_0 the
gradient g and the diagonal empirical Fisher F of the static-suite loss
    L_s(theta) = mean over static facts of the summed negative log-likelihood of the correct value,
then apply each mechanism after 10 and 30 time units of drift (as in case_study.py):
    edit, LoRA (dynamic facts only), LoRA with replay (dynamic and static facts, as the full fine-tune),
    full fine-tune.
For each update Delta = theta - theta_0 (LoRA adapters merged) we record
    the Fisher prediction of forgetting, G_F = 1/2 sum_i F_i Delta_i^2 (Section 5, (3)), and with the
    first-order term, g . Delta + G_F;
    the measured increase of the static-suite loss, L_s(theta) - L_s(theta_0), and of its error rate;
    the error on the dynamic suite before and after, and the costs under (5) and (6).

Usage: python3 control_runs.py --model pythia-70m --world synthetic --seed 0
"""
import argparse
import copy
import json
import random
import time

import numpy as np
import torch

import case_study as C
import prompts as P


@torch.no_grad()
def answer_gpu(model, tok, queries, device, bs=128):
    """Same scoring as case_study.answer, but the target log-probabilities are gathered on the GPU (memory)."""
    model.eval()
    flat = [(qi, ci, *C.encode(tok, p, " " + c)) for qi, (p, cands) in enumerate(queries) for ci, c in enumerate(cands)]
    scores = np.full((len(queries), C.N_CAND), -1e30)
    for chunk in C.batches(flat, bs):
        L = max(len(x[2]) for x in chunk)
        ids = torch.full((len(chunk), L), tok.pad_token_id)
        att = torch.zeros((len(chunk), L), dtype=torch.long)
        mask = torch.zeros((len(chunk), L - 1))
        for j, (_, _, seq, n_p) in enumerate(chunk):
            ids[j, :len(seq)] = torch.tensor(seq); att[j, :len(seq)] = 1; mask[j, n_p - 1:len(seq) - 1] = 1
        ids, att, mask = ids.to(device), att.to(device), mask.to(device)
        logp = torch.log_softmax(model(input_ids=ids, attention_mask=att).logits.float(), -1)
        s = (logp[:, :-1].gather(2, ids[:, 1:, None]).squeeze(-1) * mask).sum(1).cpu().numpy()
        for j, (qi, ci, _, _) in enumerate(chunk):
            scores[qi, ci] = s[j]
    return scores.argmax(1)


C.answer = answer_gpu


def static_examples(world):
    return [(s["prompt"], s["value"]) for s in world.static]


def nll(model, tok, examples, device, bs=64):
    """Mean over examples of the summed NLL of the target tokens."""
    model.eval()
    tot, n = 0.0, 0
    with torch.no_grad():
        for chunk in C.batches(examples, bs):
            enc = [C.encode(tok, p, " " + v) for p, v in chunk]
            L = max(len(s) for s, _ in enc)
            ids = torch.full((len(enc), L), tok.pad_token_id); att = torch.zeros((len(enc), L), dtype=torch.long)
            mask = torch.zeros((len(enc), L - 1))
            for j, (s, n_p) in enumerate(enc):
                ids[j, :len(s)] = torch.tensor(s); att[j, :len(s)] = 1; mask[j, n_p - 1:len(s) - 1] = 1
            ids, att, mask = ids.to(device), att.to(device), mask.to(device)
            logp = torch.log_softmax(model(input_ids=ids, attention_mask=att).logits.float(), -1)
            lp = logp[:, :-1].gather(2, ids[:, 1:, None]).squeeze(-1)
            tot += float(-(lp * mask).sum()); n += len(enc)
    return tot / n


def grad_fisher(model, tok, examples, device):
    """Mean gradient and diagonal empirical Fisher (mean of squared per-example gradients) of the static loss."""
    model.eval()
    params = [p for p in model.parameters()]
    for p in params:
        p.requires_grad_(True)
    g = [torch.zeros_like(p) for p in params]
    F = [torch.zeros_like(p) for p in params]
    for prompt, value in examples:
        s, n_p = C.encode(tok, prompt, " " + value)
        ids = torch.tensor([s], device=device)
        lab = ids.clone(); lab[0, :n_p] = -100
        out = model(input_ids=ids, labels=lab)
        loss = out.loss * (len(s) - n_p)                 # summed NLL of the target tokens
        model.zero_grad(set_to_none=True)
        loss.backward()
        for gi, Fi, p in zip(g, F, params):
            gi += p.grad.detach()
            Fi += p.grad.detach() ** 2
    n = len(examples)
    return [x / n for x in g], [x / n for x in F]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--world", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--smoke", action="store_true")
    a = ap.parse_args()
    device = "cuda" if torch.cuda.is_available() else "cpu"
    if a.smoke:
        C.EPOCHS.update(deploy_max=10, edit=1, lora=1, full=1)
    t0 = time.time()
    torch.manual_seed(a.seed); random.seed(a.seed); np.random.seed(a.seed)
    rng = random.Random(a.seed)
    world = C.synthetic_world(a.seed) if a.world == "synthetic" else C.wikidata_world()
    if a.smoke:
        world.dyn, world.static = world.dyn[:40], world.static[:15]
    tok, model = C.load(a.model, device)
    hp = C.MODELS[a.model][1]
    p_total = sum(p.numel() for p in model.parameters())
    n_dyn = len(world.dyn)
    covered = set(rng.sample(range(n_dyn), int(round(C.COVERAGE * n_dyn))))       # same draws as case_study.run
    logged = {ev for ev in world.events() if rng.random() < C.LOGGED}

    def deploy_examples():
        ex = []
        for f in world.dyn:
            v = world.value(f, 0)
            ex.append((f["prompt"], v)); ex.append((P.note(f["prompt"], v) + f["prompt"], v))
            alt = rng.choice([c for c in f["cands"] if c != v])
            ex.append((P.note(f["prompt"], alt) + f["prompt"], alt))
        for s in world.static:
            ex.append((s["prompt"], s["value"])); ex.append((P.note(s["prompt"], s["value"]) + s["prompt"], s["value"]))
        return ex
    ep = 0
    while ep < C.EPOCHS["deploy_max"]:
        C.train(model, tok, deploy_examples(), C.EPOCHS["deploy_check"], hp["lr"], device, seed=a.seed + ep)
        ep += C.EPOCHS["deploy_check"]
        acc = dict(dyn=100 - C.error(model, tok, world, 0, device), static=100 - C.static_error(model, tok, world, device))
        if min(acc.values()) >= 95:
            acc["dyn_notes"] = 100 - C.error(model, tok, world, 0, device, notes=set(range(n_dyn)))
        print(f"deploy epoch {ep}: {acc}", flush=True)
        if min(acc.values()) >= 95:
            break
    deployed = copy.deepcopy(model.state_dict())
    stat = static_examples(world)
    L0 = nll(model, tok, stat, device)
    g, F = grad_fisher(model, tok, stat, device)
    theta0 = [p.detach().clone() for p in model.parameters()]
    blocks = C.blocks_of(model)
    mid = len(blocks) // 2
    out = {"model": a.model, "world": a.world, "seed": a.seed, "deploy_epochs": ep, "deploy_accuracy": acc,
           "static_loss_deployed": L0, "grad_norm": float(sum((x ** 2).sum() for x in g) ** 0.5), "updates": []}
    for tau in C.INTERVENTIONS:
        cur = [(f["prompt"], world.value(f, tau)) for f in world.dyn]
        ents = {world.dyn[i]["entity"] for s, i in logged if s <= tau}
        edit_set = [(f["prompt"], world.value(f, tau)) for f in world.dyn if f["entity"] in ents]
        full_set = cur + stat
        model.load_state_dict(deployed)
        before_d, before_s = C.error(model, tok, world, tau, device), C.static_error(model, tok, world, device)
        for m in ("edit", "lora", "lora_replay", "full"):
            model.load_state_dict(deployed)
            for p in model.parameters():
                p.requires_grad_(True)
            if m == "edit":
                for p in model.parameters():
                    p.requires_grad_(False)
                params = list(blocks[mid].mlp.parameters())
                for p in params:
                    p.requires_grad_(True)
                N = sum(p.numel() for p in params)
                D = C.train(model, tok, edit_set, C.EPOCHS["edit"], hp["lr"], device, params=params, seed=a.seed)
                p_b = C.backward_params(model, mid, True); m_model = model
            elif m in ("lora", "lora_replay"):
                from peft import LoraConfig, get_peft_model
                targets = ["query_key_value", "dense"] if hasattr(model, "gpt_neox") else ["q_proj", "k_proj", "v_proj", "o_proj"]
                m_model = get_peft_model(model, LoraConfig(r=16, lora_alpha=32, lora_dropout=0.0, target_modules=targets))
                params = [p for p in m_model.parameters() if p.requires_grad]
                N = sum(p.numel() for p in params)
                data = cur if m == "lora" else full_set
                D = C.train(m_model, tok, data, C.EPOCHS["lora"], hp["lr_lora"], device, params=params, seed=a.seed)
                p_b = C.backward_params(model, 0, False)
            else:
                params = list(model.parameters()); N = p_total
                D = C.train(model, tok, full_set, C.EPOCHS["full"], hp["lr"], device, params=params, seed=a.seed)
                p_b = p_total; m_model = model
            after_d = C.error(m_model, tok, world, tau, device)
            after_s = C.static_error(m_model, tok, world, device)
            L1 = nll(m_model, tok, stat, device)
            if m in ("lora", "lora_replay"):
                model = m_model.merge_and_unload()
                m_model = model
            with torch.no_grad():
                dlt = [p.detach() - q for p, q in zip(m_model.parameters(), theta0)]
                gf = float(sum((Fi * d ** 2).sum() for Fi, d in zip(F, dlt)) / 2)
                lin = float(sum((gi * d).sum() for gi, d in zip(g, dlt)))
                dn = float(sum((d ** 2).sum() for d in dlt) ** 0.5)
            out["updates"].append({"tau": tau, "mechanism": m, "dyn_before": before_d, "dyn_after": after_d,
                                   "static_before": before_s, "static_after": after_s,
                                   "total_before": C.total_error(before_d, before_s, world), "total_after": C.total_error(after_d, after_s, world),
                                   "static_loss_increase": L1 - L0, "fisher_quadratic": gf, "fisher_with_linear": gf + lin,
                                   "delta_norm": dn, "tokens": D, "N_eff": N, "p_b": p_b,
                                   "flop5": D * (2 * p_total + 2 * p_b + 2 * N), "flop6": 6 * N * D})
            print(f"tau {tau} {m}: dyn {before_d:.1f}->{after_d:.1f} static {before_s:.1f}->{after_s:.1f} | dL {L1 - L0:.4f} "
                  f"G_F {gf:.4f} (+lin {gf + lin:.4f}) |D| {dn:.3f}", flush=True)
            model.load_state_dict(deployed)
        full_flop = next(u for u in out["updates"] if u["tau"] == tau and u["mechanism"] == "full")
        for u in out["updates"]:
            if u["tau"] == tau:
                u["cost5"] = 1000 * u["flop5"] / full_flop["flop5"]
                u["cost6"] = 1000 * u["flop6"] / full_flop["flop6"]
    out["runtime_s"] = time.time() - t0
    (C.HERE / "results_control").mkdir(exist_ok=True)
    json.dump(out, open(C.HERE / "results_control" / f"{a.world}_{a.model}_seed{a.seed}{'_smoke' if a.smoke else ''}.json", "w"), indent=1)


if __name__ == "__main__":
    main()
