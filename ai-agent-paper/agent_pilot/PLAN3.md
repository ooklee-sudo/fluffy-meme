# Confirmatory experiment: analysis plan

Committed after one calibration packet (seed 905, 4 runs) and before the main run. AI agents only, no human participants.

**Question.** Does a log that reports a complete check mean that the errors were found?

- **Input:** draft files with every planted error still in them; no first pass. Every error can be found from the materials given. In particular, each source record says whether the paper is selected, so a missing entry can be recognized. This was not so in the pilot (see `log_analysis_corrected.py`).
- **Size:** 30 new packets (seeds 1 to 30) x 4 models = 120 runs, 20 errors per packet, 2,400 observations. The draft plan had 12 packets; calibration showed a lower cost per run, so the number was raised for precision.
- **Errors:** 10 within one unit (wrong finding, number, reference, topic, sentiment, coefficient) and 10 relational (missing entry, paper listed twice, unmarked duplicate review, wrong topic total). Within each class, a random half forms the test set and the other half the hidden set.
- **Procedure:** three verification calls per file, with evidence logged for every unit. The prompts ask explicitly for missing papers, duplicates and totals. No revision step.
- **Flagged:** any check marked not ok that points at the error, whatever reason it gives. This favors the verifier.
- **Complete:** the log names every unit of the part (literature, reviews), or has at least 34 checks (analysis). The hypotheses use complete logs; incomplete ones are counted and reported.

**Hypotheses**

- **H1 (primary):** the missed share in complete logs has a lower 95% bound above 5%.
- **H2:** relational errors are missed more often than errors within one unit (interval of the difference above 0).
- **H3:** for each model, the flagged share in the test set is within 10 points of that in the hidden set. Because the split is random, this is a weak test: it can fail only through small numbers.
- **H4:** a test set of within-unit errors only overstates the flagged share in the full hidden set (interval of hidden minus easy test below 0).

**Analysis.** 95% percentile intervals from 10,000 resamples of packets. Shares by error type and by model are descriptive. False alarms are reported.

**What calibration showed.** 4 of 80 errors missed (5%), 1 of 40 relational and 3 of 40 within one unit; 3 of 80 under the changed scoring rule named below. H1 may therefore fail, and H2 may go in the opposite direction. The difficulty, the 5% threshold and the hypotheses were left unchanged. One scoring rule was changed: a flag now counts in whichever of the three logs it stands.

**Reporting.** One main run. Results are reported whatever their direction, and the central claim of the paper is narrowed if H1 fails.
