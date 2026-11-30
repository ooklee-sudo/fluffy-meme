"""Accuracy of each pretrained model before any fine-tuning (chance = 1/8 = 12.5%).

Near-chance accuracy on the synthetic world indicates that its facts are absent from pre-training;
accuracy on the Wikidata world measures how much of the real facts the models already know.

Usage: python3 base_accuracy.py  (writes results/base_accuracy.json)
"""
import json

import torch

import case_study as C


def main():
    device = "cuda" if torch.cuda.is_available() else "cpu"
    out = {}
    for model_key in C.MODELS:
        tok, model = C.load(model_key, device)
        res = {}
        for seed in range(5):
            w = C.synthetic_world(seed)
            res[f"synthetic_seed{seed}"] = {"dynamic": 100 - C.error(model, tok, w, 0, device),
                                            "static": 100 - C.static_error(model, tok, w, device)}
        w = C.wikidata_world()
        res["wikidata_t0"] = {"dynamic": 100 - C.error(model, tok, w, 0, device), "static": 100 - C.static_error(model, tok, w, device)}
        res["wikidata_t60"] = {"dynamic": 100 - C.error(model, tok, w, 60, device)}
        out[model_key] = res
        print(model_key, json.dumps(res), flush=True)
        del model
        torch.cuda.empty_cache() if device == "cuda" else None
    json.dump(out, open(C.HERE / "results" / "base_accuracy.json", "w"), indent=1)


if __name__ == "__main__":
    main()
