#!/usr/bin/env bash
# Reproduce every number and figure in the paper.
set -euo pipefail
cd "$(dirname "$0")"
bash fetch_data.sh
python3 latent.py
python3 estimate.py
python3 synth.py
python3 panel.py                 # lab panel, two-way fixed effects
python3 bayes.py pooled 1000     # hierarchical Bayesian, industry frontier (~3 min, 4 cores)
python3 bayes.py panel 1000      # hierarchical Bayesian, lab panel (~10 min)
PRIOR=wide python3 bayes.py pooled 1000
PRIOR=wide python3 bayes.py panel 1000
python3 synth_panel.py 40        # panel Monte Carlo (~1 h)
python3 bayes_check.py 600       # Bayesian simulation check (~40 min)
bash fetch_compute.sh            # Epoch Frontier Data Centers hub
python3 compute_data.py          # lab capacity index + training-run records
COMPUTE=latent python3 bayes.py panel 1000   # latent-compute panel (~10 min)
python3 common_accel.py          # measured common acceleration (month effects)
python3 synth_sweep.py 200      # rerun to record the measured acceleration
FIGDIR=../el/figs FIG_PLAIN=1 python3 figs.py fig_el_identification
bash run_calib.sh                # calibration study (~2 h)
for v in swe_to_agentic metr_to_agentic boundary_to_agentic boundary_dropped narrow_agentic narrow_coding; do COMPUTE=latent python3 sensitivity.py worker $v 1000; done   # benchmark-assignment sensitivity
python3 sensitivity.py summary
python3 platform_fetch.py        # Study 2: OpenRouter public statistics (last 30 days; resumable)
python3 adoption.py              # Study 2: matching and regressions
python3 figs.py
