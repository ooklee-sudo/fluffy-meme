#!/usr/bin/env bash
# Reproduce every number and figure in the paper.
set -euo pipefail
cd "$(dirname "$0")"
bash fetch_data.sh
python3 latent.py
python3 estimate.py
python3 synth.py
python3 figs.py
