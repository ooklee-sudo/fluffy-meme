# Replication files for the CPU results in the manuscript (Tables 3, 7 and 8)

These are the exact code versions and per-seed outputs behind the real-model results reported in the
manuscript (five model pairs × three seeds, run on a CPU). The code at the top of this repository has since
been changed (seed handling, GPU precision, ACT solver), so it does **not** reproduce these numbers exactly;
use the files in this folder instead.

| Folder | Contents | Source commit |
| --- | --- | --- |
| `code_seed0/` | `act_llama.py`, `run_pairs.py` used for seed 0 (no `--seed` option; data subset fixed, adapter initialization unseeded) | `1dc9496` |
| `code_seeds1_2/` | `act_llama.py`, `run_pairs.py` used for seeds 1 and 2 (`--seed` resamples the training, calibration and evaluation rows, reshuffles training order, and reseeds adapter initialization) | `9c2f83b` |
| `results/pairs/` | seed 0 outputs | |
| `results/pairs_seed1/`, `results/pairs_seed2/` | seed 1 and seed 2 outputs | |
| `results/pairs_seeds_summary.json` | summary over the three seeds | |
| `real_options.py`, `act_toy.py` | economic model (Sections 4 and 6) and toy simulation (Appendix B) | |

Settings: CPU (`--preset cpu`, 4 threads), float32; 500 training examples, 200 evaluation examples, 128 calibration prompts, 256 tokens;
LoRA rank 8, alpha 16 on every decoder linear layer; 300 steps, batch size 4, learning rate 5e-4.

## Reproduce

```bash
pip install -r requirements.txt
cd code_seed0 && python run_pairs.py && cd ..
cd code_seeds1_2 && python run_pairs.py --seed 1 && python run_pairs.py --seed 2 && cd ..
```

New outputs are written under `code_seed0/results/` and `code_seeds1_2/results/`, so the reported files in `results/` are not overwritten. Wall-clock cost ratios (C_A/C_N) depend on the machine. Recovery values are not bit-identical across machines.

## Check against Table 7

Seed means recomputed from these files:

| Pair | R_C | R_A | R_A − R_C | Seeds ACT > copy | C_A/C_N |
| --- | --- | --- | --- | --- | --- |
| Pythia +10k | 0.946 ± 0.018 | 0.946 ± 0.019 | −0.000 ± 0.003 | 2 of 3 | 0.324 ± 0.005 |
| Pythia +30k | 0.925 ± 0.038 | 0.938 ± 0.033 | +0.013 ± 0.004 | 3 of 3 | 0.359 ± 0.008 |
| Pythia +70k | 0.459 ± 0.053 | 0.739 ± 0.038 | +0.280 ± 0.028 | 3 of 3 | 0.347 ± 0.021 |
| SmolLM2 instr. | 0.740 ± 0.051 | 0.741 ± 0.044 | +0.001 ± 0.007 | 1 of 3 | 0.604 ± 0.046 |
| Qwen2.5 instr. | 0.683 ± 0.020 | 0.715 ± 0.011 | +0.033 ± 0.014 | 3 of 3 | 0.531 ± 0.047 |
