"""Case study of Section 8.4: staleness growth, retrieval absorption, and three maintenance mechanisms.

Worlds
  synthetic : 150 fictional companies; dynamic attributes CEO, headquarters city, main product
              (450 facts), static attribute founding year (150 facts); 8 candidate values per
              attribute; drift events arrive as a Poisson process (3 per day), each replacing one
              dynamic fact by another candidate. Time unit: day, horizon 60.
  wikidata  : 435 real time-varying facts (heads of government, company CEOs, football head
              coaches) with their real changes from 2020-01-01 to 2024-12-31, and 435 static
              founding years (data/wikidata_world.json). Time unit: month, horizon 60.

Protocol (per model and seed)
  1. Deploy: fine-tune the pretrained model on all facts at t = 0 until it answers >= 95% of the
     dynamic and static suites, with and without retrieved notes.
  2. Staleness: every 3 time units up to 60, error on the dynamic suite without notes and with
     notes (60% of dynamic facts indexed, refreshed at every step); OLS slopes; absorbed share.
  3. Mechanisms at t = 10 and t = 30, each from the deployed model: localized edit (MLP block of
     the middle layer, on the current facts of entities with a logged drift event; 70% of events
     logged), LoRA (rank 16 on the attention projections of all layers, all current dynamic facts,
     no replay), full fine-tune (all parameters, all current facts). Error before/after,
     retention-suite change, cost under accountings (5) and (6) from counted tokens.

Usage: python3 case_study.py --model pythia-70m --world synthetic --seed 0 [--smoke]
"""
import argparse
import copy
import json
import math
import platform
import random
import time
from pathlib import Path

import numpy as np
import torch

import prompts as P

HERE = Path(__file__).parent
MODELS = {
    "pythia-70m": ("EleutherAI/pythia-70m", dict(lr=1e-3, lr_lora=1e-3)),
    "pythia-160m": ("EleutherAI/pythia-160m", dict(lr=6e-4, lr_lora=1e-3)),
    "pythia-410m": ("EleutherAI/pythia-410m", dict(lr=2e-4, lr_lora=5e-4)),
    "qwen2.5-0.5b": ("Qwen/Qwen2.5-0.5B", dict(lr=1e-4, lr_lora=5e-4)),
}
N_CAND = 8
HORIZON, STEP = 60, 3
INTERVENTIONS = (10, 30)
COVERAGE, LOGGED = 0.60, 0.70
EPOCHS = dict(deploy_max=150, deploy_check=10, edit=20, lora=10, full=10)
BATCH = 32


# ---------------------------------------------------------------- worlds
class World:
    """Dynamic facts with piecewise-constant values over time, plus static facts."""

    def __init__(self, dyn, static, unit):
        self.dyn, self.static, self.unit = dyn, static, unit   # dyn: list of dict(prompt, cands, timeline=[(t, v)])

    def value(self, f, t):
        v = f["timeline"][0][1]
        for s, x in f["timeline"]:
            if s <= t:
                v = x
        return v

    def events(self):
        return sorted((s, i) for i, f in enumerate(self.dyn) for s, _ in f["timeline"][1:])


def synthetic_world(seed):
    rng = random.Random(1000 + seed)
    companies = P.fictional_names(rng, 150, kind="company")
    pools = {a: P.fictional_names(rng, N_CAND, kind=a) for a in ("ceo", "hq", "product")}
    years = [str(y) for y in rng.sample(range(1950, 2016), N_CAND)]
    dyn, static = [], []
    for c in companies:
        for a in ("ceo", "hq", "product"):
            dyn.append({"entity": c, "relation": a, "prompt": P.SYNTHETIC[a].format(e=c), "cands": pools[a],
                        "timeline": [(0.0, rng.choice(pools[a]))]})
        static.append({"entity": c, "relation": "founded", "prompt": P.SYNTHETIC["founded"].format(e=c),
                       "cands": years, "value": rng.choice(years)})
    # Poisson drift, 3 events per day; each replaces one dynamic fact by another candidate
    t = 0.0
    while True:
        t += rng.expovariate(3.0)
        if t > HORIZON:
            break
        f = rng.choice(dyn)
        cur = f["timeline"][-1][1]
        f["timeline"].append((t, rng.choice([v for v in f["cands"] if v != cur])))
    return World(dyn, static, "day")


def wikidata_world():
    import datetime as dt
    d = json.load(open(HERE / "data" / "wikidata_world.json"))
    t0 = dt.date.fromisoformat(d["T0"])

    def months(s):
        x = dt.date.fromisoformat(s)
        return (x.year - t0.year) * 12 + (x.month - t0.month) + (x.day - 1) / 31
    dyn = [{"entity": f["entity_label"], "relation": f["relation"], "prompt": P.WIKIDATA[f["relation"]].format(e=f["entity_label"]),
            "cands": f["candidates"], "timeline": [(months(s), v) for s, v in f["timeline"]]} for f in d["facts"]]
    static = [{"entity": s["entity_label"], "relation": "inception", "prompt": P.WIKIDATA["inception"].format(e=s["entity_label"]),
               "cands": s["candidates"], "value": s["value"]} for s in d["static"]]
    return World(dyn, static, "month")


# ---------------------------------------------------------------- model helpers
def load(model_key, device):
    from transformers import AutoModelForCausalLM, AutoTokenizer
    name = MODELS[model_key][0]
    tok = AutoTokenizer.from_pretrained(name)
    tok.padding_side = "right"
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    model = AutoModelForCausalLM.from_pretrained(name, torch_dtype=torch.float32).to(device)
    return tok, model


def encode(tok, prompt, target):
    a = tok(prompt, add_special_tokens=False)["input_ids"]
    b = tok(target, add_special_tokens=False)["input_ids"]
    return a + b, len(a)


def batches(items, n):
    for i in range(0, len(items), n):
        yield items[i:i + n]


@torch.no_grad()
def answer(model, tok, queries, device, bs=256):
    """queries: list of (prompt, candidates); returns index of the candidate with the highest summed log-prob."""
    model.eval()
    flat = [(qi, ci, *encode(tok, p, " " + c)) for qi, (p, cands) in enumerate(queries) for ci, c in enumerate(cands)]
    scores = np.full((len(queries), N_CAND), -1e30)
    for chunk in batches(flat, bs):
        L = max(len(x[2]) for x in chunk)
        ids = torch.full((len(chunk), L), tok.pad_token_id)
        att = torch.zeros((len(chunk), L), dtype=torch.long)
        for j, (_, _, seq, _) in enumerate(chunk):
            ids[j, :len(seq)] = torch.tensor(seq)
            att[j, :len(seq)] = 1
        logp = torch.log_softmax(model(input_ids=ids.to(device), attention_mask=att.to(device)).logits.float(), -1).cpu()
        for j, (qi, ci, seq, n_p) in enumerate(chunk):
            tgt = torch.tensor(seq[n_p:])
            scores[qi, ci] = logp[j, n_p - 1:len(seq) - 1].gather(1, tgt[:, None]).sum().item()
    return scores.argmax(1)


def train(model, tok, examples, epochs, lr, device, params=None, seed=0):
    """Causal-LM fine-tuning on (prompt, target) pairs, loss on target tokens only. Returns tokens processed."""
    g = torch.Generator().manual_seed(seed)
    params = [p for p in model.parameters() if p.requires_grad] if params is None else params
    opt = torch.optim.AdamW(params, lr=lr, weight_decay=0.0)
    enc = [encode(tok, p, " " + t) for p, t in examples]
    tokens = 0
    model.train()
    for _ in range(epochs):
        order = torch.randperm(len(enc), generator=g).tolist()
        for chunk in batches([enc[i] for i in order], BATCH):
            L = max(len(s) for s, _ in chunk)
            ids = torch.full((len(chunk), L), tok.pad_token_id)
            att = torch.zeros((len(chunk), L), dtype=torch.long)
            lab = torch.full((len(chunk), L), -100)
            for j, (s, n_p) in enumerate(chunk):
                ids[j, :len(s)] = torch.tensor(s)
                att[j, :len(s)] = 1
                lab[j, n_p:len(s)] = torch.tensor(s[n_p:])
                tokens += len(s)
            loss = model(input_ids=ids.to(device), attention_mask=att.to(device), labels=lab.to(device)).loss
            opt.zero_grad()
            loss.backward()
            opt.step()
    model.eval()
    return tokens


# ---------------------------------------------------------------- evaluation
def dyn_queries(world, t, notes):
    """notes: set of covered fact indices whose current value is shown as a retrieved note (or None)."""
    q = []
    for i, f in enumerate(world.dyn):
        p = f["prompt"]
        if notes is not None and i in notes:
            p = P.note(f["prompt"], world.value(f, t)) + p
        q.append((p, f["cands"]))
    return q


def error(model, tok, world, t, device, notes=None, counterfactual=None):
    pred = answer(model, tok, dyn_queries(world, t, notes), device)
    truth = [f["cands"].index(world.value(f, t)) for f in world.dyn]
    return 100.0 * float(np.mean(pred != np.array(truth)))


def static_error(model, tok, world, device):
    pred = answer(model, tok, [(s["prompt"], s["cands"]) for s in world.static], device)
    truth = [s["cands"].index(s["value"]) for s in world.static]
    return 100.0 * float(np.mean(pred != np.array(truth)))


def total_error(dyn_err, st_err, world):
    n_d, n_s = len(world.dyn), len(world.static)
    return (dyn_err * n_d + st_err * n_s) / (n_d + n_s)


# ---------------------------------------------------------------- parameter accounting
def blocks_of(model):
    base = model.gpt_neox if hasattr(model, "gpt_neox") else model.model
    return base.layers


def count(mods):
    return sum(p.numel() for m in mods for p in m.parameters())


def backward_params(model, first_block, only_mlp_in_first):
    """Parameters traversed by back-propagation from the loss down to `first_block`."""
    blocks = blocks_of(model)
    head = model.embed_out if hasattr(model, "embed_out") else model.lm_head
    norm = model.gpt_neox.final_layer_norm if hasattr(model, "gpt_neox") else model.model.norm
    n = count([head, norm]) + count(blocks[first_block + 1:])
    n += count([blocks[first_block].mlp]) if only_mlp_in_first else count([blocks[first_block]])
    return n


# ---------------------------------------------------------------- main experiment
def run(model_key, world_kind, seed, device, smoke=False):
    t_start = time.time()
    torch.manual_seed(seed); random.seed(seed); np.random.seed(seed)
    rng = random.Random(seed)
    world = synthetic_world(seed) if world_kind == "synthetic" else wikidata_world()
    if smoke:  # small subset for a CPU check of the pipeline
        world.dyn, world.static = world.dyn[:60], world.static[:20]
    tok, model = load(model_key, device)
    hp = MODELS[model_key][1]
    p_total = sum(p.numel() for p in model.parameters())
    n_dyn = len(world.dyn)
    covered = set(rng.sample(range(n_dyn), int(round(COVERAGE * n_dyn))))
    logged = {ev for ev in world.events() if rng.random() < LOGGED}

    # 1. deployment: facts at t = 0, with and without notes, plus counterfactual notes that teach note-following
    def deploy_examples():
        ex = []
        for f in world.dyn:
            v = world.value(f, 0)
            ex.append((f["prompt"], v))
            ex.append((P.note(f["prompt"], v) + f["prompt"], v))
            alt = rng.choice([c for c in f["cands"] if c != v])
            ex.append((P.note(f["prompt"], alt) + f["prompt"], alt))
        for s in world.static:
            ex.append((s["prompt"], s["value"]))
            ex.append((P.note(s["prompt"], s["value"]) + s["prompt"], s["value"]))
        return ex
    all_notes = set(range(n_dyn))
    epochs_used, deploy_tokens = 0, 0
    max_ep = 10 if smoke else EPOCHS["deploy_max"]
    while epochs_used < max_ep:
        deploy_tokens += train(model, tok, deploy_examples(), EPOCHS["deploy_check"], hp["lr"], device, seed=seed + epochs_used)
        epochs_used += EPOCHS["deploy_check"]
        acc = dict(dyn=100 - error(model, tok, world, 0, device), static=100 - static_error(model, tok, world, device))
        if min(acc.values()) >= 95:   # notes are checked only once the closed-book criterion is met
            acc["dyn_notes"] = 100 - error(model, tok, world, 0, device, notes=all_notes)
        print(f"  deploy epoch {epochs_used}: {acc}", flush=True)
        if min(acc.values()) >= 95:
            break
    deployed = copy.deepcopy(model.state_dict())

    # 2. staleness trajectories
    times = list(range(0, HORIZON + 1, STEP))
    traj = {"t": times, "no_retrieval": [], "retrieval": []}
    for t in times:
        traj["no_retrieval"].append(error(model, tok, world, t, device))
        traj["retrieval"].append(error(model, tok, world, t, device, notes=covered))
    s0 = static_error(model, tok, world, device)

    def ols(y):
        x = np.array(times, float); y = np.array(y, float)
        b, a = np.polyfit(x, y, 1)
        r2 = 1 - ((y - (a + b * x)) ** 2).sum() / ((y - y.mean()) ** 2).sum()
        return float(b), float(a), float(r2)
    slope_nr, slope_r = ols(traj["no_retrieval"]), ols(traj["retrieval"])

    # 3. mechanisms at t = 10 and t = 30
    blocks = blocks_of(model)
    mid = len(blocks) // 2
    mech = {m: [] for m in ("edit", "lora", "full")}
    for tau in INTERVENTIONS:
        cur = [(f["prompt"], world.value(f, tau)) for f in world.dyn]
        ents = {world.dyn[i]["entity"] for s, i in logged if s <= tau}
        edit_set = [(f["prompt"], world.value(f, tau)) for f in world.dyn if f["entity"] in ents]
        full_set = cur + [(s["prompt"], s["value"]) for s in world.static]
        before_d = error(model, tok, world, tau, device)
        before_s = static_error(model, tok, world, device)
        for m in ("edit", "lora", "full"):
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
                D = train(model, tok, edit_set, 2 if smoke else EPOCHS["edit"], hp["lr"], device, params=params, seed=seed)
                p_b = backward_params(model, mid, True)
                m_model = model
            elif m == "lora":
                from peft import LoraConfig, get_peft_model
                targets = ["query_key_value", "dense"] if hasattr(model, "gpt_neox") else ["q_proj", "k_proj", "v_proj", "o_proj"]
                m_model = get_peft_model(model, LoraConfig(r=16, lora_alpha=32, lora_dropout=0.0, target_modules=targets))
                params = [p for p in m_model.parameters() if p.requires_grad]
                N = sum(p.numel() for p in params)
                D = train(m_model, tok, cur, 2 if smoke else EPOCHS["lora"], hp["lr_lora"], device, params=params, seed=seed)
                p_b = backward_params(model, 0, False)
            else:
                params = list(model.parameters())
                N = p_total
                D = train(model, tok, full_set, 2 if smoke else EPOCHS["full"], hp["lr"], device, params=params, seed=seed)
                p_b = p_total
                m_model = model
            after_d = error(m_model, tok, world, tau, device)
            after_s = static_error(m_model, tok, world, device)
            mech[m].append({"tau": tau, "dyn_before": before_d, "dyn_after": after_d, "static_before": before_s, "static_after": after_s,
                            "total_before": total_error(before_d, before_s, world), "total_after": total_error(after_d, after_s, world),
                            "N_eff": N, "p_b": p_b, "tokens": D,
                            "flop5": D * (2 * p_total + 2 * p_b + 2 * N), "flop6": 6 * N * D})
            if m == "lora":
                model = m_model.unload()
        model.load_state_dict(deployed)

    # costs normalized so that the full fine-tune equals 1000 units under each accounting (per intervention)
    for i in range(len(INTERVENTIONS)):
        f5, f6 = mech["full"][i]["flop5"], mech["full"][i]["flop6"]
        for m in mech:
            mech[m][i]["cost5"] = 1000 * mech[m][i]["flop5"] / f5
            mech[m][i]["cost6"] = 1000 * mech[m][i]["flop6"] / f6
    out = {"model": model_key, "hf_name": MODELS[model_key][0], "world": world_kind, "unit": world.unit, "seed": seed,
           "n_dynamic": n_dyn, "n_static": len(world.static), "n_drift_events": len(world.events()), "n_logged": len(logged),
           "params_total": p_total, "deploy_epochs": epochs_used, "deploy_tokens": deploy_tokens, "deploy_accuracy": acc,
           "static_error_deployed": s0, "trajectory": traj,
           "slope_no_retrieval": slope_nr, "slope_retrieval": slope_r,
           "absorbed_share": 1 - slope_r[0] / slope_nr[0] if slope_nr[0] > 0 else None,
           "mechanisms": mech, "hyperparameters": {**hp, **EPOCHS, "batch": BATCH, "coverage": COVERAGE, "logged": LOGGED},
           "environment": {"python": platform.python_version(), "torch": torch.__version__,
                           "transformers": __import__("transformers").__version__, "peft": __import__("peft").__version__,
                           "device": torch.cuda.get_device_name(0) if device == "cuda" else platform.processor() or "cpu"},
           "runtime_s": time.time() - t_start}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="pythia-70m", choices=list(MODELS))
    ap.add_argument("--world", default="synthetic", choices=["synthetic", "wikidata"])
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    device = "cuda" if torch.cuda.is_available() else "cpu"
    res = run(args.model, args.world, args.seed, device, smoke=args.smoke)
    out = Path(args.out or HERE / "results" / f"{args.world}_{args.model}_seed{args.seed}{'_smoke' if args.smoke else ''}.json")
    out.parent.mkdir(exist_ok=True)
    json.dump(res, open(out, "w"), indent=1)
    print("wrote", out, f"({res['runtime_s']:.0f} s)")


if __name__ == "__main__":
    main()
