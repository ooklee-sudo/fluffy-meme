#!/bin/bash
# Runs inside a rented GPU pod. Results and logs go to /workspace/out, served on port 8000.
# Usage: cloud.sh MAX_HOURS [main|ext]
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
  if [ "$2" = ext ]; then REQ=requirements-ext.txt; else REQ=requirements.txt; fi
  if [ "$2" = ext ]; then
    pip install -q --root-user-action=ignore torch==2.14.1 --index-url https://download.pytorch.org/whl/cu130
  else
    pip install -q --root-user-action=ignore torch==2.11.0 --index-url https://download.pytorch.org/whl/cu128
  fi &&
  pip install -q --root-user-action=ignore -r $REQ
  pip freeze > $OUT/pip-freeze.txt
  nvidia-smi --query-gpu=name,driver_version --format=csv > $OUT/gpu.txt
  git rev-parse HEAD > $OUT/commit.txt
  if [ "$2" = ext ]; then
    NAME=ext
    ARGS="--models microsoft/Phi-4-mini-instruct HuggingFaceTB/SmolLM3-3B skt/A.X-4.0-Light ibm-granite/granite-3.3-8b-instruct
      --conditions bf16 nf4 gptq4 awq4 --langs en ko ja ar sw --exclude-pilot --seed 1
      --cache /root/cache --max-tokens 16384 --max-batch 64 --auto-restart"
    SMOKE="--n 16"; FULL="--n 3000"
  else
    NAME=main
    ARGS="--models Qwen/Qwen3-1.7B kakaocorp/kanana-1.5-2.1b-instruct-2505 Qwen/Qwen3-8B kakaocorp/kanana-1.5-8b-instruct-2505
      --max-tokens 16384 --max-batch 64 --auto-restart"
    SMOKE="--n 200"; FULL="--main"   # 200 of the pilot questions, never main-study ones
  fi
  # The smoke test checks that everything runs; its outputs are not analyzed.
  echo "smoke $(date -u +%FT%TZ)" >> $OUT/status
  python run.py $ARGS $SMOKE --out $OUT/smoke &&
  echo "$NAME $(date -u +%FT%TZ)" >> $OUT/status &&
  python run.py $ARGS $FULL --out $OUT/$NAME &&
  tar czf $OUT/$NAME.tar.gz -C $OUT $NAME && echo "DONE $(date -u +%FT%TZ)" >> $OUT/status ||
  echo "FAILED $(date -u +%FT%TZ)" >> $OUT/status
} >> $OUT/run.log 2>&1
sleep 3600   # time to download the results
stop_pod
sleep infinity
