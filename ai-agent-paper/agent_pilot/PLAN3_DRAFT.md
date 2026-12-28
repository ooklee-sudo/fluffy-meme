# Confirmatory experiment: draft plan (not run, not final)

Agents only, no human participants. Question: does a log that reports a complete check mean that the errors were found?

- **Input:** draft files with every planted error still in them; no first pass.
- **Size:** 12 new packets x 4 models = 48 runs, 20 errors per packet, 960 observations.
- **Errors:** 10 within one unit, 10 relational (missing entries, unmarked duplicates, wrong totals). Within each kind, half go at random to a test set and half to a hidden set.
- **Procedure:** the unit checks of the pilot, with logged evidence. No revision step.
- **H1:** missed share in complete logs has a lower 95% bound above 5%.
- **H2:** relational errors are missed more often than errors within one unit.
- **H3:** per model, the flagged share in the test set is within 10 points of that in the hidden set.
- **H4:** a test set of within-unit errors only overstates the flagged share in the full hidden set.
- **Analysis:** packets resampled for intervals. False alarms are reported. Incomplete logs are counted and reported separately.
- **Known risk:** agents corrected about 95% of errors in a first pass in the pilot, so H1 may fail. It is reported either way.
- **Order:** calibrate on packets that are not reused, fix and commit the plan, then run once.
