# Combining detectors that fail differently: replication package

Code, machine-generated corpora, per-document detector scores and result tables for the article

> Lee O, Jin F. *Combining detectors that fail differently defends screens for machine-written scholarly text against adaptive authors.* Submitted to PeerJ Computer Science (manuscript 154894).

Archived copy: Zenodo, https://doi.org/10.5281/zenodo.23664508 (version 2).

---

## 1. Description

The study tests nine screens for machine-written scientific papers against authors who try to evade them. Some of these authors query the detector's own score. It also proposes a defence that needs no attacked training data and no fitted weights. The package lets a reader:

1. **Check every number, table and figure in the article in a few minutes on a laptop.** It uses the per-document scores in `data_snapshot/`, with no GPU, no API key and no download (Section 5.1).
2. **Rebuild the whole study from scratch.** Every step is included: collecting the human papers, generating the machine papers through the OpenRouter API, the eight attacks, GPU scoring with the zero-shot detectors and RoBERTa, and the evaluation (Section 5.2).

The proposed defence is in `s15_defence.py`. It has three parts:

- **Robust standardization.** Each detector score *s_j* becomes *z_j = (s_j − median_C) / (1.4826 · MAD_C)*, where *C* is a held-out set of 100 human calibration papers (Eq. 1 of the article).
- **Two-sided log-likelihood score.** The score is *|ℓ(x) − median_C ℓ|*, so text that is too improbable is flagged as well as text that is too probable (Eq. 2).
- **Ensembles.** The *mean* ensemble averages the standardized Fast-DetectGPT, RoBERTa, count-screen and two-sided scores (Eq. 3). The *top-2* ensemble averages the two largest of the four. The flagging threshold is the 95th percentile of the ensemble score on *C*.

## 2. Dataset information

### 2.1 Corpora

| Corpus | Source | Size | In this package |
|---|---|---|---|
| Human papers, medicine | Europe PMC open-access full text (XML), 2015–2019 | 330 sampled | Identifiers only (`human_paper_ids.json`) |
| Human papers, computer science | arXiv `cs.*` PDFs, 2015–2019 | 170 sampled | Identifiers only |
| Human papers, economics (field test) | arXiv `econ.*` PDFs, 2017–2019 | 130 sampled | Identifiers only (`human_econ_paper_ids.json`) |
| Machine papers | GPT-4o (`openai/gpt-4o-2024-11-20`), Claude Sonnet 5.5, Llama 3.3 70B Instruct, DeepSeek V4.1 Flash, all via OpenRouter | 245 / 151 / 202 / 190 main-corpus papers, plus economics papers | Full text (`machine_*.jsonl.gz`) |
| Attacked machine papers | Eight attacks on 100 papers per generator | see Section 6 | Scores; texts without human sentences |

474 of the 500 human papers have at least 2,000 tokens after cleaning and form the main corpus. Of these, 200 (186 with at least 2,000 tokens) are fixed as evaluation negatives (`judge_sample.csv`), and 100 more are the calibration set *C* (`cal_ids.json`).

**Human texts are not redistributed.** Many PubMed Central and arXiv papers do not carry licences that permit it. For the same reason, attacked texts that contain sentences copied from human papers are left out: 50% sentence mixing (`attacked2.jsonl`) and the guided-mixing candidates (`bestofk_cands.jsonl`). To rebuild them, re-collect the papers from the identifier lists with `s1_collect_human.py` and `s11_collect_econ.py`, then rerun the attack scripts. Every score computed on these texts is included, so the analysis in Section 5.1 does not need them.

### 2.2 Files in `data_snapshot/`

| File | Content | Columns / fields |
|---|---|---|
| `human_paper_ids.json`, `human_econ_paper_ids.json` | Identifiers of the sampled human papers | id (PMCID or arXiv id), source, year, title |
| `machine_{gpt4o,claude,llama,deepseek}.jsonl.gz` | Generated papers, main corpus | id (`<gen>:<source id>`), source, generator, level (prompt 1–3), text, cost |
| `machine_econ_*.jsonl.gz` | Generated papers, economics field test | same as above |
| `bestofk_rw_cands.jsonl.gz` | Guided-rewrite candidates (4 per paper) | id, kind, k, generator, source, label, text |
| `features.csv` | Count-screen features of the 1,072 main-corpus documents | id, source, generator, label, field, `rate_*`, `disp_*`, `fano_mean_*`, `fano_slope_*` |
| `judge_sample.csv` | Evaluation sample (200 human, 100 per generator) | oid, id, generator |
| `cal_ids.json` | The 100 calibration human papers *C* | list of ids |
| `scores_binoculars.csv` | Zero-shot scores, unattacked main corpus | id, label, generator, loglik, logrank, entropy, binoculars, fastdetect, n_tokens |
| `attacked_binoculars.csv`, `pod_A1_scores.csv`, `pod_A2_scores.csv` | Zero-shot scores of attacked documents, guided-attack candidates, DeepSeek and economics documents | same columns |
| `sup/{rb,tf,sc}_<target>.csv` | Per-document scores of RoBERTa (rb), TF-IDF (tf) and the count screen (sc) for each target generator and for `econ` | id, score |
| **`defence_scores.csv`** | **All detector scores, one row per (target, document)**. Input of `s15_defence.py`. | id, label, group (`eval_neg`/`cal`/`attacked`), field, rb, tf, sc, key, target, loglik, logrank, entropy, binoculars, fd, cond, generator |
| **`defence_results.csv`** | **Every AUC in the article**, with bootstrap intervals and the operating point | target, generator, cond, method, auc, lo, hi, tpr, fpr, n |
| `artifact_control_results.csv` | TF-IDF artifact control (Table 5) | variant (raw/clean/function), protocol, generator, auc |
| `judge_scores.csv`, `*_judge_scores.csv` | Gemini 2.5 Pro (and GPT-4o) judge probabilities | id, judge/cond, p_ai, cost, raw |
| `attack_*_results.csv`, `attacked2_*_results.csv`, `screen_results.json`, `roberta_scores.csv`, `tfidf_scores.csv` | Intermediate results of steps 4–10 | |
| `spend.json` | API cost ledger of the whole study (USD 85.81) | |

All scores are oriented so that **higher means more likely machine-written**. Condition codes (`cond`): `orig` = no attack, `edit1.0` = feature edit, `rewrite` = LLM rewrite, `hybrid1.0` = rewrite + edit, `rewrite2` = rewrite twice, `noise10` = 10% typos, `mix50` = 50% human sentences, `bok_rw` = guided rewrite, `bok_mix` = guided mixing. The milder levels `edit0.25–0.75`, `hybrid0.5`, `mix30` and `noise3` are also included. Method codes (`method`): `sc` count screen, `ll` log-likelihood, `bi` Binoculars, `fd` Fast-DetectGPT, `tf` TF-IDF, `rb` RoBERTa, `dl` two-sided log-likelihood, `de` two-sided entropy, `mean3`/`max3` ensembles of fd, rb and sc, `mean4` mean ensemble (Eq. 3), `max4`, `top2` top-2 ensemble.

## 3. Code information

All scripts are in the top folder. They import `common.py` and read and write the folder `data/` next to them. Every step can resume: it skips documents that are already done.

| Step | Script | What it does | Output (`data/`) |
|---|---|---|---|
| 1 | `s1_collect_human.py` | Samples human papers from Europe PMC (XML) and arXiv (PDF → `pdftotext`), 2015–2019, ≥ 1,500 words | `human.jsonl` |
| 2 | `s2_generate.py` | Writes one machine paper per human paper from its title and abstract: four section requests, one of three prompts | `machine_<gen>.jsonl` |
| – | `make_docs.py` | Builds the main corpus: cleaned first 2,000 tokens; drops shorter documents | `docs.jsonl` (1,072 documents) |
| 3 | `s3_features.py` | Count-screen features: seven events in four 500-token windows, rates and Fano-factor statistics | `features.csv` |
| 4 | `s4_screens.py` | Count screen within and across generators (grouped 5-fold CV) | `screen_results.json` |
| 5–6 | `s5_judges.py`, `s6_judge_baseline_analysis.py` | Draws the evaluation sample; zero-shot LLM judges | `judge_sample.csv`, `judge_scores.csv` |
| 7 | `s7_attacks.py` | Feature edit, LLM rewrite (Llama 3.3 70B), rewrite + edit | `attacked.jsonl` |
| 8 | `s8_attack_eval.py` | Scores attacked papers with the count screen, TF-IDF and the judge; writes GPU input files | `attack_*` |
| 9 | `s9_adaptive.py` | Sentence mixing (30/50%), typo noise (3/10%), rewrite twice | `attacked2.jsonl` |
| 10 | `s10_artifact_control.py` | TF-IDF with structural tokens removed, and with function words only (Table 5) | `artifact_control_results.csv` |
| 11 | `s11_collect_econ.py` | Samples economics papers from arXiv | `human_econ.jsonl` |
| 12 | `s12_bestofk.py` | Candidates for the guided attacks: *K* rewrites and *K* 50% mixes per paper | `bestofk_cands.jsonl` |
| 13 | `s13_ext_build.py` | DeepSeek attacks; economics attacks | `attacked*_ds.jsonl`, `attacked_econ.jsonl` |
| 14 | `s14_prepare.py` | `calib`: picks *C*. `podA`: GPU input. `select`: keeps the candidate with the lowest Fast-DetectGPT score. `sup`: per-target train/test files | `cal_ids.json`, `pod_A.jsonl`, `attacked_bok.jsonl`, `sup/` |
| 14 | `s14_screen.py` | Trains and scores the count screen per target | `sup/sc_<target>.csv` |
| 14 | `s14_assemble.py` | Merges every detector's scores | `defence_scores.csv` |
| **15** | **`s15_defence.py`** | **Standardization, two-sided score, ensembles, AUC with 400 bootstrap resamples, operating point** | **`defence_results.csv`** |
| – | `make_figures.py` | Figures 1 and 2 | `Figure1.png`, `Figure2.png` |
| GPU | `gpu_baselines.py` | Log-likelihood, log-rank, entropy, Binoculars and Fast-DetectGPT with Falcon-7B / Falcon-7B-instruct, first 1,024 tokens | `*_scores.csv` |
| GPU | `ext_train_score.py`, `supervised_baselines.py`, `score_attacked_supervised.py` | TF-IDF and fine-tuned `roberta-base` (2 epochs, AdamW, lr 2e-5, batch 16, weight decay 0.01, 10% warm-up, 512 tokens) | `sup/rb_<target>.csv` etc. |
| GPU | `gpu/*.sh`, `gpu/pod_server.py`, `gpu/create_pod.py`, `RUNPOD.md` | The exact commands run on the rented GPU (RunPod, NVIDIA A40) | |

## 4. Requirements

- **Python** 3.10 or later on Linux or macOS (the study used 3.11 on the GPU and 3.13 on CPU). `common.py` uses `fcntl`, so on Windows use WSL.
- **CPU packages** (`pip install -r requirements.txt`): numpy ≥ 2.0, pandas ≥ 2.2, scipy ≥ 1.13, scikit-learn ≥ 1.5, statsmodels ≥ 0.14, matplotlib (figures only).
- **GPU steps only:** torch 2.4.1, transformers 4.46.3, accelerate, sentencepiece. Falcon-7B and Falcon-7B-instruct in bfloat16 need about 28 GB of GPU memory; the study used one 48 GB NVIDIA A40.
- **Data collection only:** `pdftotext` (poppler-utils) and internet access to Europe PMC and arXiv.
- **Generation, attacks and judges only:** an OpenRouter API key in the environment variable `OPENROUTER_API_KEY`. Never write it into a file. `common.py` records spending in `data/spend.json` and refuses calls above the `--cap-usd` limit. The full study cost about USD 86.

## 5. Usage instructions

### 5.1 Reproduce the article's results from the released scores (CPU, about 5–10 minutes)

```bash
pip install -r requirements.txt
mkdir -p data && cp -r data_snapshot/* data/
python3 s15_defence.py          # recomputes data/defence_results.csv and prints the result tables
python3 make_figures.py         # writes Figure1.png and Figure2.png
```

`s15_defence.py` prints the following:

- **AUC, mean over generators:** AUC per method and attack.
- **Worst case over generators and attacks:** Table 2 and Figure 2a. Mean ensemble 0.79, top-2 ensemble 0.81, Fast-DetectGPT 0.35, RoBERTa 0.53, TF-IDF 0.59, count screen 0.56.
- **TPR at the calibrated 5% threshold** and **FPR on evaluation humans:** Table 3.
- **Economics field:** Table 4.

Each article table maps to rows of `defence_results.csv` as follows:

| Article | Rows / file |
|---|---|
| Table 1 (no attack) | `cond == "orig"` |
| Table 2, Figure 2a (worst case) | minimum `auc` over `cond != "orig"`, `target != "econ"` |
| Table 3 (operating point) | `tpr`, `fpr` |
| Table 4 (economics) | `target == "econ"` |
| Table 5 (artifact control) | `artifact_control_results.csv` (rerun: `python3 s10_artifact_control.py` after rebuilding `docs.jsonl`) |
| Figure 1, Figure 2b | `make_figures.py` |

The bootstrap uses a fixed seed (`numpy.random.default_rng(0)`), so the intervals reproduce exactly.

To load the data in your own code:

```python
import gzip, json, pandas as pd
papers = [json.loads(l) for l in gzip.open("data_snapshot/machine_claude.jsonl.gz", "rt")]
scores = pd.read_csv("data_snapshot/defence_scores.csv")      # one row per (target, document)
results = pd.read_csv("data_snapshot/defence_results.csv")    # one row per (target, generator, attack, method)
```

### 5.2 Rebuild the study from scratch

Run from the package folder, in this order. API steps need `OPENROUTER_API_KEY`; GPU steps run on a machine with a ≥ 40 GB GPU (see `RUNPOD.md`).

```bash
# Data
python3 s1_collect_human.py --pmc 330 --arxiv 220
python3 s2_generate.py --gen gpt4o  --n 245
python3 s2_generate.py --gen claude --n 152
python3 s2_generate.py --gen llama  --n 202
python3 s2_generate.py --gen deepseek --n 200     # 190 papers were completed in the study
python3 make_docs.py
python3 s3_features.py
python3 s4_screens.py
python3 s5_judges.py

# Attacks (100 papers per generator)
python3 s7_attacks.py
python3 s9_adaptive.py
python3 s12_bestofk.py --k 4          # four candidates per paper, as in the article (the script's default is 6)
python3 s11_collect_econ.py --n 130
python3 s2_generate.py --gen <gen> --n 130 --human human_econ.jsonl --tag econ_   # once per generator
python3 s13_ext_build.py ds_attacks
python3 s13_ext_build.py econ_attacks

# Scoring of attacked papers (CPU detectors and judge) and GPU input files; run for both attack files
for A in attacked attacked2; do ATT=$A python3 s8_attack_eval.py local; ATT=$A python3 s8_attack_eval.py pod-docs; done
for A in attacked attacked2; do ATT=$A python3 s8_attack_eval.py judge; done     # Gemini judge on a subset of conditions

# GPU scoring and supervised detectors
python3 s14_prepare.py calib
python3 s14_prepare.py podA
#   on the GPU: gpu/run.sh (docs.jsonl), gpu/run2.sh (attacked_docs.jsonl; repeat with attacked2_docs.jsonl -> attacked2_binoculars.csv),
#   gpu/runA1.sh, gpu/runA2.sh; copy the *.csv outputs to data/
python3 s14_prepare.py select         # attacker keeps the candidate with the lowest Fast-DetectGPT score
python3 s14_prepare.py sup
#   on the GPU: gpu/runB.sh (RoBERTa per target); TF-IDF on CPU:
for t in gpt4o claude llama deepseek econ; do python3 ext_train_score.py --model tfidf --train data/sup/train_$t.jsonl --test data/sup/test_$t.jsonl --out data/sup/tf_$t.csv; done
python3 s14_screen.py
python3 s14_assemble.py

# Defence and figures
python3 s15_defence.py
python3 make_figures.py
```

Notes on the GPU steps:

- `podA` writes one file. In the study it was split into `pod_A1.jsonl` (guided-attack candidates, ids containing `|bok-`) and `pod_A2.jsonl` (DeepSeek and economics documents). The scripts `gpu/runA*.sh` score each part.
- To smoke-test the GPU code on a CPU with small models (the scores are not meaningful): `python3 gpu_baselines.py --data data/docs.jsonl --observer gpt2 --performer distilgpt2 --max-tokens 256 --limit 10`.

A rebuild will not match the released numbers digit for digit. LLM outputs vary at temperature 0.7–1.0, and the hosted model versions change. The random seeds for sampling, attacks and splits are fixed in the scripts.

## 6. Methodology

1. **Sampling.** Human papers from 2015–2019, before LLMs were widely used. PubMed Central XML: tables, figures, display formulas and supplementary material removed. arXiv PDF: `pdftotext`, cut at the last References/Bibliography heading if it falls after 40% of the text, de-hyphenated, line breaks merged. Papers under 1,500 words were replaced by new draws.
2. **Generation.** For each sampled human paper, one generator wrote a paper on the same topic from its title and abstract. It made four requests (introduction, methods, results, discussion) with one of three prompts of increasing detail; the prompts are in `s2_generate.py`.
3. **Preprocessing.** Markdown and bare section titles were removed. Every document was truncated to its first 2,000 whitespace tokens, and shorter documents were excluded. Zero-shot detectors score the first 1,024 model tokens; RoBERTa scores the first 512.
4. **Attacks**, on 100 papers per generator:
   - feature edit: five event counts moved to the human mean
   - LLM rewrite by Llama 3.3 70B
   - rewrite + edit
   - rewrite twice
   - 50% human sentences from the same field, never from evaluation papers
   - 10% typos
   - guided rewrite and guided mixing: of four candidates, the one with the lowest Fast-DetectGPT score is kept
5. **Splits.** 200 human evaluation papers and 100 calibration papers are fixed. For each target generator, the supervised detectors and the count screen are trained on the remaining human papers and on GPT-4o and Claude papers other than the target. Llama (the rewriter), DeepSeek, and every paper whose source is an evaluation paper are excluded from training. This makes each result an out-of-generator test.
6. **Evaluation.** AUC against the evaluation humans, with 95% intervals from 400 bootstrap resamples within each class. Worst-case AUC over four generators and eight attacks. Share flagged at the threshold calibrated on *C*, together with the false-positive rate on the evaluation humans. Ablations: with and without the two-sided component; mean vs top-2. Cross-field test on economics. TF-IDF artifact control.

## 7. Citations

If you use this code or data, please cite the article and the archive:

- Lee O, Jin F. Combining detectors that fail differently defends screens for machine-written scholarly text against adaptive authors. *PeerJ Computer Science* (under review).
- Lee O, Jin F. Replication package. Zenodo. https://doi.org/10.5281/zenodo.23664508

Methods and models used:

- Bao G, Zhao Y, Teng Z, Yang L, Zhang Y. 2024. Fast-DetectGPT: Efficient zero-shot detection of machine-generated text via conditional probability curvature. ICLR.
- Hans A, et al. 2024. Spotting LLMs with Binoculars: Zero-shot detection of machine-generated text. ICML.
- Liu Y, et al. 2019. RoBERTa: A robustly optimized BERT pretraining approach. arXiv:1907.11692.
- Almazrouei E, et al. 2023. The Falcon series of open language models. arXiv:2311.16867.
- Data sources: Europe PMC open-access subset (https://europepmc.org) and arXiv (https://arxiv.org).

## 8. License and contribution guidelines

- **Code:** MIT License (see `LICENSE`).
- **Derived data** (machine-generated texts, features, scores, result tables): Creative Commons Attribution 4.0 International (CC BY 4.0).
- **Human papers:** not included; they remain under their original licences.
- **Model outputs:** subject to the terms of use of their providers.

**Contributing.** Please report problems or questions to the corresponding author, Ook Lee (ooklee@hanyang.ac.kr), Department of Information System, Hanyang University. Proposed corrections are welcome. The archived version on Zenodo is fixed; any corrections will appear as a new Zenodo version.
