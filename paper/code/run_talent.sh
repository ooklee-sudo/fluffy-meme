#!/usr/bin/env bash
# Talent robustness: real-data fits with headcount control and lab trends, then world-T calibration (resumable).
set -uo pipefail
cd "$(dirname "$0")"
for spec in "STAFF=1" "LABTREND=1" "STAFF=1 LABTREND=1"; do
  tag=panel_latentk$( [[ $spec == *STAFF* ]] && echo _staff )$( [[ $spec == *LABTREND* ]] && echo _labtrend )
  [ -f ../data/bayes_${tag}.json ] && continue
  env COMPUTE=latent $spec python3 bayes.py panel 1000 > ../data/log_bayes_${tag}.txt 2>&1
  echo "done $tag"
done
mkdir -p ../data/calib_talent
for rep in 0 1 2 3 4 5; do for v in latent latent_staff latent_trend; do echo "$rep $v"; done; done |
  while read rep v; do [ -f ../data/calib_talent/T_${rep}_${v}.json ] || echo "$rep $v"; done |
  xargs -P 2 -L 1 sh -c 'python3 calib_talent.py worker $0 $1 >> ../data/log_calib_talent.txt 2>&1; echo "fit $0 $1"'
python3 calib_talent.py summary
