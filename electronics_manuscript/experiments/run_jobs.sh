#!/usr/bin/env bash
# Runs an explicit list of case-study jobs concurrently on one GPU (used to spread the 40 runs over several pods).
# Usage: ./run_jobs.sh world:model:seed [world:model:seed ...]
set -u
cd "$(dirname "$0")"
mkdir -p results logs
for job in "$@"; do
  IFS=: read -r world model seed <<< "$job"
  f="results/${world}_${model}_seed${seed}.json"
  [ -f "$f" ] && continue
  python case_study.py --model "$model" --world "$world" --seed "$seed" > "logs/${world}_${model}_seed${seed}.log" 2>&1 &
done
wait
echo ALL_DONE >> logs/done.txt
