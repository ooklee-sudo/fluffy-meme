#!/usr/bin/env bash
# Reproduces every number, table, and figure of the paper from the code in this repository, in order.
# Usage: ./reproduce_all.sh            (runs everything, including the GPU experiments)
#        SKIP_GPU=1 ./reproduce_all.sh (reuses the stored per-run result files of the GPU experiments)
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p robustness

# 1. Datasets (Appendix A.1, Table A1); the Wikidata world is rebuilt from the cached raw query results
(cd experiments && python3 build_wikidata_world.py && python3 dataset_stats.py)

# 2. GPU experiments: 40 case-study runs (Section 8.4), base-model accuracy (Table A4), 40 control runs with the
#    LoRA-with-replay control and the Fisher test (Section 8.4, Table 13), real closed loop (Section 8.6, Table 18)
if [ -z "${SKIP_GPU:-}" ]; then
  (cd experiments && ./run_all.sh && python3 base_accuracy.py \
    && for w in synthetic wikidata; do for m in pythia-70m pythia-160m pythia-410m qwen2.5-0.5b; do for s in 0 1 2 3 4; do
         python3 control_runs.py --world "$w" --model "$m" --seed "$s"; done; done; done \
    && for s in 0 1 2; do
         python3 real_loop.py --seed "$s"
         python3 real_loop.py --seed "$s" --tag _round3 --policies escalation,rent_or_buy_lora,drift_alarm_lora,threshold_lora_replay
       done)
fi

# 3. Case-study statistics (Tables 11-13, Figure 2): aggregates, confidence intervals, paired tests, control summary
(cd experiments && python3 aggregate.py && python3 identify_drift.py)
python3 stats_case_study.py
python3 analyze_control.py
cp experiments/results/fig_case_study.png fig1.png

# 4. Drift-hazard MDP (Section 8.3: Tables 8-10, Figure 1, cross check and independent verification)
python3 hazard_mdp.py --out results_hazard.json
for cfg in "30 0.1" "300 0.1" "100 0.05" "100 0.2"; do
  set -- $cfg
  python3 hazard_mdp.py --cr "$1" --lam "$2" --shapes 0.5,2 --out "robustness/cr$1_lam$2.json"
done
python3 plot_hazard.py
python3 hazard_cross.py
python3 hazard_verify.py

# 5. Mechanisms with partial effectiveness (Section 5.5, Table 4) and with all attributes varying
python3 partial_effectiveness.py
python3 safer_mechanisms.py

# 6. Closed-loop evaluation in simulation (Section 8.5) and summary of the real closed loop (Section 8.6)
python3 closed_loop.py
python3 closed_loop_extra.py
python3 escalation_mdp.py
python3 summarize_real_loop.py

# 7. Table rows of Sections 8.4-8.6 and Appendix A, written to case_tables.json
python3 make_case_tables.py
