#!/usr/bin/env bash
# Assembles the replication package for Zenodo (code, data, configuration, and all result files) and zips it.
# Usage: ./make_replication_zip.sh   (writes replication_package.zip next to this script)
set -euo pipefail
cd "$(dirname "$0")"
OUT=build_replication/llm-maintenance-replication
rm -rf build_replication && mkdir -p "$OUT/experiments" "$OUT/robustness"
# analysis code and pipeline
cp reproduce_all.sh closed_loop.py closed_loop_extra.py escalation_mdp.py hazard_mdp.py hazard_cross.py hazard_verify.py \
   plot_hazard.py partial_effectiveness.py safer_mechanisms.py summarize_real_loop.py make_case_tables.py "$OUT/"
# analysis results (inputs to the tables and figures)
cp results_*.json case_tables.json fig1.png fig_hazard.png "$OUT/"
cp robustness/*.json "$OUT/robustness/"
# experiment code, configuration, data, and per-run results
cp experiments/*.py experiments/*.sh experiments/requirements.txt "$OUT/experiments/"
mkdir -p "$OUT/experiments/data" "$OUT/experiments/results" "$OUT/experiments/results_real_loop"
cp experiments/data/*.json "$OUT/experiments/data/"
find experiments/results -maxdepth 1 -type f ! -name '*smoke*' -exec cp {} "$OUT/experiments/results/" \;
cp experiments/results_real_loop/*.json "$OUT/experiments/results_real_loop/" 2>/dev/null || true
if ls experiments/results_control/*.json >/dev/null 2>&1; then
  mkdir -p "$OUT/experiments/results_control"
  find experiments/results_control -maxdepth 1 -name '*.json' ! -name '*smoke*' -exec cp {} "$OUT/experiments/results_control/" \;
fi
cp replication/README.md replication/LICENSE replication/CITATION.cff replication/requirements-analysis.txt "$OUT/"
find "$OUT" -name '__pycache__' -prune -exec rm -rf {} +
(cd build_replication && rm -f ../replication_package.zip && zip -qr ../replication_package.zip llm-maintenance-replication)
echo "wrote replication_package.zip ($(du -h replication_package.zip | cut -f1), $(find "$OUT" -type f | wc -l) files)"
