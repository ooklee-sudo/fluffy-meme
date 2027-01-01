#!/bin/bash
# Runs inside a rented GPU pod. Results and logs go to /workspace/out, served on port 8000.
# Usage: cloud.sh MAX_HOURS
cd "$(dirname "$0")"
OUT=/workspace/out
mkdir -p $OUT
(python3 -m http.server 8000 --directory $OUT >/dev/null 2>&1 &)

stop_pod() {
  curl -s "https://api.runpod.io/graphql?api_key=$RUNPOD_API_KEY" -H 'content-type: application/json' \
    -d "{\"query\":\"mutation{podStop(input:{podId:\\\"$RUNPOD_POD_ID\\\"}){id}}\"}" >/dev/null
}
# Spending limit: stop the pod even if everything else hangs.
(sleep $(python3 -c "print(int(float('$1') * 3600))"); echo "TIME LIMIT" >> $OUT/status; stop_pod) &

{
  echo "setup $(date -u +%FT%TZ)" > $OUT/status
  nvidia-smi
  pip install -q --root-user-action=ignore torch==2.11.0 --index-url https://download.pytorch.org/whl/cu128 &&
  pip install -q --root-user-action=ignore -r requirements.txt transformers==4.57.6 accelerate==1.16.0 bitsandbytes==0.51.0
  pip freeze > $OUT/pip-freeze.txt
  nvidia-smi --query-gpu=name,driver_version --format=csv > $OUT/gpu.txt
  git rev-parse HEAD > $OUT/commit.txt
  ALL="Qwen/Qwen3-1.7B kakaocorp/kanana-1.5-2.1b-instruct-2505 Qwen/Qwen3-8B kakaocorp/kanana-1.5-8b-instruct-2505"
  ARGS="--models $ALL --max-tokens 16384 --max-batch 64 --auto-restart"
  # The smoke test uses 200 of the pilot questions, never main-study ones.
  echo "smoke $(date -u +%FT%TZ)" >> $OUT/status
  python run.py $ARGS --n 200 --out $OUT/smoke || { echo "FAILED smoke" >> $OUT/status; false; } &&
  echo "main $(date -u +%FT%TZ)" >> $OUT/status &&
  python run.py $ARGS --main --out $OUT/main &&
  tar czf $OUT/main.tar.gz -C $OUT main && echo "DONE $(date -u +%FT%TZ)" >> $OUT/status ||
  echo "FAILED $(date -u +%FT%TZ)" >> $OUT/status
} >> $OUT/run.log 2>&1
sleep 3600   # time to download the results
stop_pod
sleep infinity
