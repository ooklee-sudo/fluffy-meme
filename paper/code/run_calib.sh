#!/usr/bin/env bash
# Calibration study: 16 replications of N, 10 of M, 6 of S, each fitted with stale and latent compute.
# Two fits run in parallel, two chains each. Finished fits are skipped, so the script can be resumed.
set -uo pipefail
cd "$(dirname "$0")"
jobs=()
for spec in N:16 M:10 S:6; do
  dgp=${spec%%:*}; n=${spec##*:}
  for ((r=0; r<n; r++)); do for v in stale latent; do jobs+=("$dgp $r $v"); done; done
done
printf '%s\n' "${jobs[@]}" | xargs -P 2 -L 1 bash -c '
  f=../data/calib/$0_$1_$2.json
  [ -f "$f" ] && exit 0
  XLA_FLAGS=--xla_force_host_platform_device_count=2 python3 calib.py worker $0 $1 $2 >> ../data/log_calib.txt 2>&1 || echo "FAILED $0 $1 $2" >> ../data/log_calib.txt'
python3 calib.py summary
