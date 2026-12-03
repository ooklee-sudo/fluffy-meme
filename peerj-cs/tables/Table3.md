**Table 3. Share flagged at the calibrated 5% threshold (mean over generators) and false-positive rate (FPR) on evaluation humans.**

| Method | FPR (eval. humans) | None | Feature edit | Rewrite twice | 50% human sentences | Guided mixing |
|:---|---:|---:|---:|---:|---:|---:|
| Fast-DetectGPT | 0.031 | 0.91 | 0.86 | 0.96 | 0.53 | 0.32 |
| RoBERTa classifier | 0.061 | 0.90 | 0.82 | 0.95 | 0.27 | 0.21 |
| TF-IDF classifier | 0.043 | 0.88 | 0.87 | 0.81 | 0.17 | 0.18 |
| Count screen | 0.032 | 0.29 | 0.04 | 0.26 | 0.01 | 0.02 |
| Two-sided log-likelihood\* | 0.087 | 0.32 | 0.25 | 0.21 | 0.51 | 0.62 |
| Ensemble, mean\* | 0.045 | 0.89 | 0.80 | 0.95 | 0.55 | 0.39 |
| Ensemble, top-2\* | 0.044 | 0.85 | 0.76 | 0.90 | 0.35 | 0.24 |

\* Proposed components.
