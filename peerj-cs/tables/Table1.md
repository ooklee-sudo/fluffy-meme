**Table 1. AUC without attack (186 evaluation humans, 100 machine papers per generator).**

| Method | Claude | GPT-4o | Llama | DeepSeek |
|:---|---:|---:|---:|---:|
| Count screen | 0.76 | 0.86 | 0.90 | 0.85 |
| Log-likelihood | 0.56 | 0.93 | 0.99 | 0.77 |
| Binoculars | 0.67 | 0.83 | 0.97 | 0.75 |
| Fast-DetectGPT | 0.94 | 1.00 | 1.00 | 0.99 |
| TF-IDF classifier | 0.92 | 0.99 | 1.00 | 1.00 |
| RoBERTa classifier | 0.94 | 0.99 | 0.96 | 0.99 |
| Two-sided log-likelihood\* | 0.46 | 0.78 | 0.97 | 0.54 |
| Ensemble, mean\* | 0.93 | 1.00 | 1.00 | 1.00 |
| Ensemble, top-2\* | 0.90 | 1.00 | 1.00 | 1.00 |
| Gemini 2.5 Pro judge | 0.82 | 0.95 | 0.98 | 0.91 |

\* Proposed components. AUC, area under the receiver operating characteristic curve; TF-IDF, term frequency–inverse document frequency.
