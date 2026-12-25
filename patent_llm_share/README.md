# Share of LLM-drafted text in U.S. patent applications

Estimates what share of newly written U.S. patent specifications was drafted by an LLM, by
earliest priority date, from the public weekly full-text files.

## Run

```bash
pip install -r requirements.txt
export USPTO_API_KEY=...            # Open Data Portal key; or put the zips in data/raw/ by hand
python fetch.py
python parse.py data/raw/*.zip      # data/apps.pkl, data/sample_flow.csv
python generate.py select
python generate.py run --dry-run    # calls and cost, nothing is sent
python generate.py run --max-usd 100
python analyze.py --reps 500        # tables in data/results/
python supplement.py               # partly human drafts, held-out generators, location within types
```

Try a few passages per cell first (`--per-cell 5`): some models stop far short of the
requested length, and reasoning models can use up the token budget before they write anything
(limit this with `extra` in `config.GENERATORS`).
`generate.py run` spends nothing unless `--max-usd` is given. It can be stopped and restarted.
The two 2023 models are no longer hosted. `local_2023/` writes their prompts, runs them with Ollama on a
Windows PC with an 8 GB GPU (`run.cmd`; it can be stopped and restarted) and merges the drafts into the
manifest. Any OpenAI-compatible server at `LOCAL` in `config.py` works too. Use `generate.py --models` to
run a subset. All analysis choices are in `config.py`.

The generated texts, source passages and result tables of the paper are in `release/`.

## Design

| Question | Where | How |
| --- | --- | --- |
| When was the text written? | `parse.py` | Earliest of filing, parent, provisional, PCT and foreign priority dates. Priority dates less than 18 months before the last file are left out, because only early publications are visible there |
| New or copied specification? | `parse.py: application_type` | No priority, provisional-based and foreign-priority filings form the main sample. Continuations, divisionals, continuations-in-part, national-phase and PCT-bypass filings are reported separately |
| Drafted or polished? | `estimate.py` | `E[y] = d + rho * p`: response to three polishing intensities, bounds on the drafted share `d` for any amount of polishing, and a three-component mixture |
| Do 2026 models represent earlier ones? | `config.py: GENERATORS` | Reference text from models of 2023 to 2026, estimates by era, and detection of each generator by detectors built on the other eras |
| How were disclosures made? | `generate.py: PROMPTS` | One fixed model turns the source passage into terse notes; the manifest stores every prompt and output, and the 8-gram overlap with the source |
| Is there a break, and when? | `estimate.py: sup_test, kink_date` | Test at an unknown date for a slope increase above `MIN_SLOPE`, with wild cluster bootstrap, clustered by applicant; least-squares date with interval |
| Are group differences confounded? | `estimate.py: adjusted` | Location, size, CPC section and application type, one at a time and jointly |
| Are revised drafts seen? | `supplement.py: splice` | Response when 25, 50 or 75% of a draft's sentences are replaced by human ones |
| Is it robust? | `analyze.py: specs` | Vocabulary size, topic words kept, another passage, coarser strata, each era, each baseline week removed |

Intervals come from a bootstrap that redraws applicants and source passages and refits every
step, so they include the uncertainty of the reference texts and of the scaling.

## Checks

```bash
python -m pytest -q
python coverage.py --seeds 16               # bias and coverage against known labels
python coverage.py --seeds 16 --peak 0      # no drafted text at all
```

On synthetic data with known labels:

- With steady topic drift and no drafted text, an estimator that keeps topic words reports about
  0.5% and finds a false break in half or more of the runs. Dropping words that are concentrated
  in some CPC sections (`TOPIC_RATIO`) reduces this to 0.03-0.05%.
- A test against exactly zero change still rejects drift that small too often: the linear-trend
  version did so in 8 of 28 runs. The main test therefore asks whether the slope rises by more
  than `MIN_SLOPE` (0.25 percentage points a year).
  It gave no false break in 12 runs, and found the break in 6 of 6 runs with a true share of 1.7%.
- When 25% of the texts are polished, the simple share is too high (4.0% for a true 2.3%). The
  mixture gives 2.1%, when it assumes about the right polishing intensity.

The synthetic texts separate more cleanly than real ones. These checks show that the code does
what it says, not how precise the estimates will be on real applications.

## Limits

- Original filings are published almost exactly 18 months after their priority date, so fifteen
  weekly files give about fifteen clusters of priority dates, up to a year apart. Dating a break
  more finely needs more files. Add dates to `WEEKS`.
- For provisional and foreign-priority filings, the U.S. text may have been revised after the
  priority date.
- The size of an applicant is its number of applications in one weekly file.
