# Poisson-SNS: replication code

Code and results for "Event-Driven Agent Simulation with an LLM Intensity Oracle for Pre-Testing Social Media Seeding Strategies" (IEEE Access resubmission of Access-2026-55269).

Every table and figure in the revised manuscript is produced by this code, with fixed random seeds.

## Requirements

Python 3.10 or later and the packages in `requirements.txt`:

    pip install -r requirements.txt

## Reproducing all results

    bash make_all.sh

The script runs the steps below in order. Steps that already have results in `results/` are skipped or resumed, so the archive can be checked without rerunning everything.

| Step | Script | Output | Manuscript |
|---|---|---|---|
| 1. Download and extract public data | `download_data.sh`, `extract_bluesky.py`, `extract_stackexchange.py` | `data/` (not included; about 3 GB after download) | Study 4 |
| 2. Check against the first submission's archive | `check_archive.py` | console | Section IV-A |
| 3. LLM rating tables for the 1,600 coarse states | `rate_llm.py`, `analyze_llm.py` | `results/llm/`, `results/llm_reliability.json` | Study 3, Tables VII–VIII |
| 4. Seeding experiments | `run_seeding.py`, `analyze_seeding.py` | `results/seeding/*.jsonl`, `results/seeding_summary.json` | Studies 2–3, Sections IV-E and IV-F, Tables IV–VI and VIII–X, Figs. 3–4 |
| 5. Timing studies | `run_timing.py` | `results/timing.json` | Studies 1 and 4, Tables III, XI–XII, Figs. 2 and 5 |
| 6. Tables and figures | `make_tables.py` | `results/RESULTS.md`, `results/figures/` | all |

Step 3 calls language models through the OpenRouter API. The seven rating tables and the raw model responses are included, so this step is skipped unless they are deleted; to regenerate them, set `OPENROUTER_API_KEY`. Model outputs are not deterministic, so regenerated tables will differ slightly from the included ones.

The seeding experiments take several hours on a multi-core machine. Each run is written to its `.jsonl` file as soon as it finishes, and an interrupted run resumes where it stopped.

## Files

- `poisson_sns.py`: the simulator (network, personas, intensity, surrogate and LLM oracles, schedulers, seeding conditions).
- `hawkes.py`: maximum-likelihood fit of an exponential-kernel Hawkes process (branching ratio).
- `run_seeding.py`: seeding experiments (`study2`, `oracle`, `oracle_llm`, `sensitivity`, `extensions`, `grid`, or `all`).
- `run_timing.py`: scheduler comparison against the assumed references and the public data.
- `rate_llm.py`, `analyze_llm.py`: LLM rating tables and their reliability (ICC, rank correlations, batch effect).
- `analyze_seeding.py`: paired tests, BCa bootstrap intervals, Holm adjustment, power.
- `make_tables.py`: all tables (`results/RESULTS.md`) and figures.
- `check_archive.py`: confirms that the simulator reproduces the Study 4 results archived with the first submission.

## Public data

- Bluesky: public sample of 12.1 million posts, `midwestern-simulation/12.1m_bluesky_posts` on Hugging Face. Creation times are decoded from the timestamp identifier in each record key.
- Stack Exchange data dump (Internet Archive): money, law and workplace sites, `Posts.xml` and `Comments.xml`.
