#!/usr/bin/env bash
# Runs the full case study: models x 2 worlds x 5 seeds (one queue per model, in parallel).
# Usage: [SEEDS="0 1 2 3 4"] ./run_all.sh [model ...]   (default: all four models, seeds 0-4)
set -u
cd "$(dirname "$0")"
mkdir -p results logs
MODELS="${*:-pythia-70m pythia-160m pythia-410m qwen2.5-0.5b}"
for model in $MODELS; do
  (
    for seed in ${SEEDS:-0 1 2 3 4}; do
      for world in synthetic wikidata; do
        f="results/${world}_${model}_seed${seed}.json"
        [ -f "$f" ] && continue
        python case_study.py --model "$model" --world "$world" --seed "$seed" >> "logs/${model}.log" 2>&1
      done
    done
  ) &
done
wait
echo ALL_DONE >> logs/done.txt
