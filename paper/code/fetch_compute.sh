#!/usr/bin/env bash
# Epoch AI Frontier Data Centers hub (CC BY 4.0): site list with users, and dated capacity timelines.
set -euo pipefail
cd "$(dirname "$0")/../data/raw" && mkdir -p clusters && cd clusters
curl -sSfL -o data_centers.csv https://epoch.ai/data/data_centers/data_centers.csv
curl -sSfL -o data_center_timelines.csv https://epoch.ai/data/data_centers/data_center_timelines.csv
