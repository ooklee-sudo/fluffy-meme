# Study D results

- `eligible/` : **final results**. Held-out and validation tests restricted to the exclusion rules registered for C2
  (tests created 2013-06-25 to 2014-01-10 excluded; 2-6 variants; >=1,000 impressions per variant; distinct headlines).
  698 held-out and 174 validation decisive tests. Produced with `ELIGIBLE_IDS=results/regret/eligible_ids.json`.
- `unrestricted/` : first analysis, before the registered exclusion rules were applied (1,000 held-out / 250 validation tests).
  Kept for transparency; the manuscript reports the `eligible/` results.
- `eligible_ids.json` : ids of tests meeting the registered rules (dev and test pools).
