**Table 2. Worst case under attack: AUC without attack → lowest AUC over eight attacks (attack that produced it).**

| Method | Claude | GPT-4o | Llama | DeepSeek |
|:---|:---|:---|:---|:---|
| Count screen | 0.76 → 0.56 (50% human sentences) | 0.86 → 0.64 (guided mixing) | 0.90 → 0.64 (guided mixing) | 0.85 → 0.68 (50% human sentences) |
| Log-likelihood | 0.56 → 0.03 (guided mixing) | 0.93 → 0.08 (guided mixing) | 0.99 → 0.17 (guided mixing) | 0.77 → 0.08 (50% human sentences) |
| Binoculars | 0.67 → 0.28 (guided mixing) | 0.83 → 0.39 (guided mixing) | 0.97 → 0.47 (guided mixing) | 0.75 → 0.45 (50% human sentences) |
| Fast-DetectGPT | 0.94 → 0.35 (guided mixing) | 1.00 → 0.80 (guided mixing) | 1.00 → 0.95 (guided mixing) | 0.99 → 0.76 (50% human sentences) |
| TF-IDF classifier | 0.92 → 0.59 (guided mixing) | 0.99 → 0.74 (50% human sentences) | 1.00 → 0.79 (guided mixing) | 1.00 → 0.89 (50% human sentences) |
| RoBERTa classifier | 0.94 → 0.53 (50% human sentences) | 0.99 → 0.84 (50% human sentences) | 0.96 → 0.76 (guided mixing) | 0.99 → 0.87 (50% human sentences) |
| Two-sided log-likelihood\* | 0.46 → 0.45 (guided rewrite) | 0.78 → 0.34 (10% typos) | 0.97 → 0.66 (50% human sentences) | 0.54 → 0.48 (feature edit) |
| Ensemble, mean\* | 0.93 → 0.79 (guided mixing) | 1.00 → 0.93 (guided mixing) | 1.00 → 0.89 (guided mixing) | 1.00 → 0.95 (50% human sentences) |
| Ensemble, top-2\* | 0.90 → 0.81 (50% human sentences) | 1.00 → 0.86 (guided mixing) | 1.00 → 0.85 (guided mixing) | 1.00 → 0.93 (50% human sentences) |

\* Proposed components.
