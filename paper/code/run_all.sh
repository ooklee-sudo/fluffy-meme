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
python3 figs.py
