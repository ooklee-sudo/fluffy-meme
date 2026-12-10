#!/usr/bin/env bash
# Reproduces every result of the revised manuscript from one codebase.
# Steps 1 and 3 need network access; step 3 needs an OpenRouter key in OPENROUTER_API_KEY only if the rating tables in results/llm are deleted.
set -e
export DATA_DIR=${DATA_DIR:-$PWD/data}
# 1. public data (Study 4)
if [ ! -f "$DATA_DIR/bsky_tid.parquet" ]; then
  mkdir -p "$DATA_DIR" && (cd "$DATA_DIR" && bash "$OLDPWD/download_data.sh" && python3 "$OLDPWD/extract_bluesky.py" \
    && for s in money law workplace; do python3 "$OLDPWD/extract_stackexchange.py" $s; done)
fi
# 2. the unified simulator reproduces the Study 4 archive of the first submission
python3 check_archive.py
# 3. LLM intensity oracle tables (already in results/llm; skipped if present)
python3 rate_llm.py anthropic/claude-sonnet-5.5 0 1 2 3 4
python3 rate_llm.py openai/gpt-5.6-terra 0
python3 rate_llm.py google/gemini-3.5-flash 0
python3 analyze_llm.py
# 4. seeding experiments (Studies 2-3, sensitivity, extensions, S_max x kappa grid); resumable
python3 run_seeding.py all
python3 analyze_seeding.py
# 5. timing studies (Studies 1 and 4)
python3 run_timing.py
# 6. tables and figures
python3 make_tables.py
