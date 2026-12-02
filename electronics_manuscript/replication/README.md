# Replication package: A Stochastic Maintenance-Scheduling Framework for Deployed Large Language Models

Ook Lee and Hannah Park, Department of Information Systems, Hanyang University.

Zenodo: https://doi.org/10.5281/zenodo.24738216 (all versions; resolves to the latest).

This package contains all code, data, configuration, and result files needed to reproduce every number, table,
and figure in the article (Sections 5.5, 7, and 8 and Appendix A). No number in the article is computed outside
the pipeline in `reproduce_all.sh`.

## Contents

```
reproduce_all.sh            single pipeline: runs every step below, in order
experiments/                GPU experiments (Section 8.4, 8.6, Appendix A)
  case_study.py             one case-study run: deployment, staleness trajectories, three mechanisms
                            (all hyperparameters are defined at the top of this file and recorded in each result)
  prompts.py                prompt templates and the generator of fictional names (Table A2)
  build_wikidata_world.py   builds data/wikidata_world.json from Wikidata (uses the cached raw query results)
  dataset_stats.py          consistency checks and statistics of both worlds (Table A1)
  base_accuracy.py          accuracy of the pretrained models before fine-tuning (Table A4)
  run_all.sh, run_jobs.sh   run the 40 case-study runs (4 models x 2 worlds x 5 seeds)
  aggregate.py              means, standard deviations, confidence intervals, Figure 2
  identify_drift.py         decomposition gamma = eta + lambda * mu_M (measured-inputs table)
  real_loop.py              closed loop that retrains the real model at the times each policy selects (Section 8.6)
  control_runs.py           Fisher-information forgetting check and LoRA-with-replay control (Section 8.4, Table 13)
  data/                     wikidata_world.json (435 time-varying facts, 670 changes 2020-2024, 435 static facts)
                            and the raw SPARQL results it is built from (raw_*.json)
  results/                  one JSON file per case-study run, summary.json, dataset_stats.json,
                            base_accuracy.json, identifiability.json, fig_case_study.png
  results_real_loop/        one JSON file per seed of the real closed loop (daily trajectories, every update);
                            *_seed{s}.json: first four policies, *_seed{s}_round3.json: escalation, rent-or-buy,
                            drift alarm, and LoRA with replay (Table 18)
  results_control/          one JSON file per control run (40 runs: 4 models x 2 worlds x 5 seeds)
hazard_mdp.py               drift-hazard MDP of Section 8.3 (Figure 1, hazard tables); plot_hazard.py draws Figure 1
hazard_cross.py             partial maintenance combined with clustered drift (Section 8.3)
hazard_verify.py            independent verification of the relative value iteration (Section 8.3)
partial_effectiveness.py    break-even effectiveness (Section 5.5)
safer_mechanisms.py         measured mechanism profiles with all attributes varying (Section 5.5)
closed_loop.py              closed-loop evaluation in simulation, all policies and baselines (Section 8.5)
closed_loop_extra.py        bursty drift, regime-aware MDP, harmful retrieval (Section 8.5)
summarize_real_loop.py      real closed loop against two simulation predictions (Section 8.6, Table 18)
stats_case_study.py         confidence intervals and paired tests (Tables 11-12)
analyze_control.py          summary of the control runs (Table 13, Fisher test)
escalation_mdp.py           optimal policy with accumulating forgetting (Section 8.6)
make_case_tables.py         writes the rows of the tables of Sections 8.4-8.6 and Appendix A (case_tables.json)
results_*.json, robustness/ outputs of the scripts above; fig1.png and fig_hazard.png are the article's figures
```

## Requirements

* GPU experiments: Python 3.11, `experiments/requirements.txt` (PyTorch 2.4.1 with CUDA 12.4, Transformers 4.46.3,
  PEFT 0.13.2, Accelerate 1.1.1). The article's runs used single NVIDIA RTX A6000, A40, H100, and H200 GPUs; the GPU of
  each run is recorded in its result file. A case-study run takes 15-59 minutes; a real-loop seed about 75 minutes.
  Models are downloaded from the Hugging Face Hub: EleutherAI/pythia-70m, -160m, -410m and Qwen/Qwen2.5-0.5B.
* CPU analyses: `requirements-analysis.txt` (NumPy, SciPy, Matplotlib). The hazard-rate computations take up to about
  an hour each on one CPU core; the closed-loop evaluation about one hour.

## Reproducing the results

```bash
pip install -r experiments/requirements.txt -r requirements-analysis.txt
SKIP_GPU=1 ./reproduce_all.sh   # reuses the stored per-run results of the GPU experiments
./reproduce_all.sh              # also reruns all GPU experiments
```

Single steps can be run on their own, for example
`cd experiments && python3 case_study.py --model qwen2.5-0.5b --world wikidata --seed 0`
or `cd experiments && python3 real_loop.py --seed 0`.

## Data

* **Synthetic world** (generated by `case_study.py`, seeded): 150 fictional companies; 450 dynamic facts
  (chief executive, headquarters, main product) that drift as a Poisson process with rate 3 per day over 60 days,
  and 150 static facts (founding year). Every seed generates its own names and drift sequence.
* **Wikidata world** (`experiments/data/wikidata_world.json`): 435 time-varying facts (heads of government of 135
  sovereign states, chief executive officers of 150 companies, head coaches of 150 football clubs) with their value
  on 1 January 2020 and all 670 changes up to 31 December 2024, and the 435 inception years of the same entities as
  static retention facts; 870 facts in total. Each fact has eight candidate values. The raw query results were
  retrieved from the Wikidata SPARQL endpoint on 30 November 2026 and are included, so the dataset can be rebuilt
  exactly without querying Wikidata.

## Seeds and determinism

Each case-study configuration was run with seeds 0-4, the real closed loop with seeds 0-2. The seed sets the
synthetic world, the indexed and logged subsets, the wrong candidates in deployment notes, the LoRA initialization,
and the order of training examples. GPU computation is not bit-exact across hardware, so reruns can differ from
the stored results in the last digits.

## License

Code: MIT. Data and result files: CC BY 4.0 (Wikidata content: CC0). See `LICENSE`.
