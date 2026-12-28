# Analysis plan for round 2 of the agent-only pilot

Written and committed on 28 December 2026, after one calibration packet (seed 905) and before any main run of round 2.

## Question
Does the revised method (rules 4 and 5 added after round 1) leave fewer seeded errors than generic review, and does it do better than the original method?

## Calibration
Seed 905, 4 models, 40 seeded errors: single pass 35, generic review 39, original method 39, revised method 39. The materials stay as they are.

## Design
- 7 new packets (seeds 1 to 7 of `materials2.py`), 4 models, 4 arms: 28 packet-model pairs, 280 seeded errors per arm. The number of packets was set by the budget (4 USD in total), not by a power calculation.
- `single`: one call. All other arms start from its file.
- `generic_review`: five review rounds.
- `original_method`: three unit checks and a revision that returns the whole file.
- `revised_method`: the same three unit checks (shared with the original method), one check of the whole set, and a revision given as a list of edits. A program applies the edits, so units without a logged edit cannot change. Five calls, as in generic review.
- Agents only, no human participants.

## Known advantage
Three of the ten seeded errors (E05 paper listed twice, E08 near-duplicate review, E09 wrong total) are of the kind that rule 4 targets. Results are therefore also given for the other seven.

## Outcomes and analysis
- Primary: share of seeded errors corrected, `revised_method` minus `generic_review`, paired by packet and model. 95% interval from 10,000 bootstrap resamples of packets; two-sided sign-flip test over packets.
- If the whole interval lies within plus or minus 10 points, there is no difference of practical size.
- Secondary: `revised_method` minus `original_method`; new errors; output tokens and cost; the three set-level errors and the seven others; how many errors left by the first pass were flagged by the checks.
- Failed stages keep the previous file and stay in the analysis. Pairs that fail completely are reported and rerun once.
- Results are reported whatever their direction. There is no round 3 before the results are written up.
