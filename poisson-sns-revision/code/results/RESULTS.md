# Regenerated results (single codebase)

All numbers below come from `poisson-sns-revision/code` (see `make_all.sh`). Seeding runs: N = 2,000, m = 3, 18 h warm-up, campaign at 18:00, outcomes over 48 h; differences are concentrated minus distributed, paired by seed.

### Study 2 — seeding outcomes under each scheduler (40 paired replications, N = 2,000, m = 3)

| Scheduler | Concentrated adopters (SD) | Distributed adopters (SD) | Difference [95% CI] | Wilcoxon p | t50 conc / dist (h) | t50 difference [95% CI] | t10 conc / dist (h) | Hawkes η conc / dist | Random-three adopters |
|---|---|---|---|---|---|---|---|---|---|
| HPP | 503.9 (215.7) | 143.7 (22.9) | +360.2 [302.7, 432.1] | < .001 | 7.17 / 3.21 | +3.96 [3.04, 5.07] | 1.14 / 0.46 | 0.907 / 0.927 | 0.9 |
| HPP (rate-matched) | 205.6 (86.3) | 80.4 (17.0) | +125.2 [102.3, 153.3] | < .001 | 3.31 / 2.13 | +1.18 [0.90, 1.64] | 0.56 / 0.34 | 0.977 / 0.954 | 0.4 |
| IPP | 257.3 (127.3) | 101.5 (15.9) | +155.8 [126.7, 209.1] | < .001 | 2.57 / 1.57 | +1.00 [0.78, 1.28] | 0.45 / 0.23 | 0.977 / 0.955 | 0.8 |
| Polling | 525.3 (258.7) | 148.5 (21.3) | +376.8 [307.5, 462.1] | < .001 | 6.70 / 2.78 | +3.93 [3.09, 5.06] | 1.02 / 0.44 | 0.894 / 0.932 | 1.2 |
| Polling (rate-matched) | 280.4 (221.7) | 85.3 (15.4) | +195.1 [141.0, 276.1] | < .001 | 4.17 / 2.04 | +2.13 [1.45, 3.18] | 0.67 / 0.35 | 0.956 / 0.953 | 0.6 |

### Seed accounting and audience overlap (IPP)

| Condition | Seeds | Follower links | Unique audience | Non-seed adopters | Adoption rate (%) | Seeds that also reshared | Non-seed agents exposed | t50 (h) |
|---|---|---|---|---|---|---|---|---|
| Concentrated (3 influencers) | 3 | 1082 | 919 | 257.3 | 12.88 | 0.6 | 942 | 2.57 |
| Distributed, matched on follower links | 615 | 1086 | 896 | 101.5 | 7.36 | 48.5 | 379 | 1.57 |
| Distributed, matched on unique audience | 641 | 1129 | 924 | 104.6 | 7.73 | 53.0 | 387 | 1.58 |
| Random three | 3 | 5 | 5 | 0.8 | 0.04 | 0.0 | 3 | 1.86 |

Concentrated minus unique-audience distributed: adopters +152.7 [123.4, 204.7], adoption rate +5.15 pp, t50 +0.99 h [0.78, 1.28].

### Fig. 3 statistics (IPP, 40 replications)

| Condition | Outcome | Mean | SD | Median | IQR | Min | Max |
|---|---|---|---|---|---|---|---|
| Concentrated | Adopters within 48 h | 257.3 | 127.3 | 207.5 | 177.5–305.0 | 141.0 | 810.0 |
| Concentrated | t10 (h) | 0.45 | 0.18 | 0.41 | 0.31–0.53 | 0.22 | 1.03 |
| Concentrated | t50 (h) | 2.57 | 0.74 | 2.37 | 2.04–2.70 | 1.77 | 5.04 |
| Distributed | Adopters within 48 h | 101.5 | 15.9 | 101.5 | 91.0–108.2 | 68.0 | 146.0 |
| Distributed | t10 (h) | 0.23 | 0.07 | 0.22 | 0.18–0.26 | 0.15 | 0.42 |
| Distributed | t50 (h) | 1.57 | 0.24 | 1.56 | 1.42–1.75 | 1.00 | 1.99 |

Share of concentrated replications below the distributed mean: 0.0%. Paired effect size d_z (adopters) = 1.23; concentrated larger in 100% of pairs.

### Study 3 — oracle comparison (40 paired replications)

| Oracle | Concentrated adopters | Distributed adopters | Difference [95% CI] | p | Concentrated larger | t50 difference (h) [95% CI] |
|---|---|---|---|---|---|---|
| Surrogate, continuous states | 257.3 | 101.5 | +155.8 [126.7, 209.1] | < .001 | 100% | +1.00 [0.78, 1.28] |
| Surrogate, coarse states | 308.2 | 103.3 | +204.8 [156.3, 255.6] | < .001 | 100% | +0.92 [0.63, 1.18] |

### Sensitivity — one setting at a time (40 paired replications; Holm-adjusted p; simultaneous 95% intervals)

| Configuration | Conc. adopters | Dist. adopters | Difference [simult. 95% CI] | Median diff. | p (Holm) | Adopters verdict | Conc. larger | t50 difference (h) | t50 verdict | Hawkes η conc / dist |
|---|---|---|---|---|---|---|---|---|---|---|
| Base case | 257.3 | 101.5 | +155.8 [126.7, 209.1] | +113.0 | < .001 | supported | 100% | +1.00 [0.78, 1.28] | supported | 0.977 / 0.955 |

Power: SD of paired adopter differences = 126.4; minimal detectable mean difference (80% power, two-sided α = .05) = 91 adopters with 15 pairs and 56 with 40 pairs.

### Extensions (40 paired replications)

| Variant | Concentrated (SD) | Distributed (SD) | Adopter difference [95% CI] | t50 difference (h) [95% CI] |
|---|---|---|---|---|

### LLM oracle reliability

Same model (5 independent full ratings of the 1,600 states, reshuffled batches): ICC(2,1) = 0.931, ICC(2,k) = 0.985; pairwise Spearman 0.920–; within-state SD 0.24 vs between-state SD 0.96; batch membership explains 19.8% of within-state variance (permutation p .002). Across models (claude-sonnet-5.5_r0, gemini-3.5-flash_r0, gpt-5.6-terra_r0): ICC(2,1) = 0.745, ICC(2,k) = 0.898; means 2.66, 2.94, 3.55; Spearman 0.89, 0.89, 0.88. Spearman with the coarse surrogate: claude-sonnet-5.5_r0 0.53, claude-sonnet-5.5_r1 0.54, claude-sonnet-5.5_r2 0.55, claude-sonnet-5.5_r3 0.53, claude-sonnet-5.5_r4 0.55, gemini-3.5-flash_r0 0.62, gpt-5.6-terra_r0 0.51.

### LLM ratings by state variable (primary table; R3.3)

| Variable | Level | States | LLM mean | LLM SD | Surrogate mean |
|---|---|---|---|---|---|
| period | night (0-6 h) | 400 | 2.49 | 0.98 | 2.14 |
| period | morning (6-12 h) | 400 | 2.68 | 1.01 | 2.66 |
| period | afternoon (12-18 h) | 400 | 2.70 | 0.97 | 2.84 |
| period | evening (18-24 h) | 400 | 2.76 | 1.00 | 3.49 |
| persona | early adopter | 320 | 3.10 | 0.76 | 2.78 |
| persona | cynic | 320 | 2.88 | 0.76 | 2.78 |
| persona | trend follower | 320 | 2.49 | 0.73 | 2.78 |
| persona | lurker | 320 | 1.40 | 0.57 | 2.78 |
| persona | news junkie | 320 | 3.43 | 0.71 | 2.78 |
| emotion | excited | 400 | 3.05 | 0.96 | 3.06 |
| emotion | angry | 400 | 2.82 | 0.96 | 2.81 |
| emotion | happy | 400 | 2.61 | 0.98 | 2.97 |
| emotion | indifferent | 400 | 2.15 | 0.86 | 2.29 |
| feed_items | 0 | 160 | 1.83 | 0.82 | 1.86 |
| feed_items | 1 | 480 | 2.50 | 0.92 | 2.56 |
| feed_items | 2 | 480 | 2.74 | 0.95 | 2.89 |
| feed_items | 3+ | 480 | 3.01 | 0.98 | 3.20 |
| notification | none | 800 | 2.40 | 0.98 | 2.18 |
| notification | present | 800 | 2.91 | 0.95 | 3.38 |
| relevance | low | 480 | 2.34 | 0.85 | 2.51 |
| relevance | medium | 480 | 2.73 | 0.94 | 2.89 |
| relevance | high | 480 | 3.17 | 0.94 | 3.25 |
