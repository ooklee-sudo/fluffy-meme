#!/usr/bin/env bash
# Download the Epoch AI Benchmarking Hub data (CC BY 4.0) into data/raw/.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p data/raw
curl -sSL -o data/raw/benchmark_data.zip https://epoch.ai/data/benchmark_data.zip
curl -sSL -o data/raw/all_ai_models.csv https://epoch.ai/data/all_ai_models.csv
(cd data/raw && unzip -o -q benchmark_data.zip)
echo "downloaded to data/raw"
