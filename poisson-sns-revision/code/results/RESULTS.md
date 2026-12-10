# Regenerated results (single codebase)

All numbers below come from `poisson-sns-revision/code` (see `make_all.sh`). Seeding runs: N = 2,000, m = 3, 18 h warm-up, campaign at 18:00, outcomes over 48 h; differences are concentrated minus distributed, paired by seed.

### Study 1 — scheduler comparison against the assumed references (N = 2,000, m = 3; 72 h; 5 replications)

| Scheduler | Posting events / run | Pearson r | TV | KS D | Median delay (h) | ≤ 5 min (%) | VMR hourly | VMR detrended |
|---|---|---|---|---|---|---|---|---|
| IPP (proposed) | 60.3 k | 0.94 | 0.13 | 0.32 | 1.59 | 3.7 | 235.6 | 5.6 |
| HPP | 38.5 k | 0.06 | 0.33 | 0.50 | 3.47 | 1.6 | 0.9 | 0.6 |
| Polling | 38.5 k | -0.02 | 0.33 | 0.49 | 3.24 | 1.6 | 0.5 | 0.3 |
| HPP (rate-matched) | 60.2 k | 0.21 | 0.32 | 0.37 | 1.91 | 2.9 | 0.9 | 0.6 |
| Polling (rate-matched) | 60.2 k | -0.00 | 0.32 | 0.36 | 1.84 | 3.0 | 0.4 | 0.3 |
| IPP, circadian only (no stimuli) | 38.4 k | 0.94 | 0.13 | 0.47 | 3.14 | 1.8 | 159.7 | 0.7 |
| IPP, flat baseline + stimuli | 59.8 k | 0.83 | 0.30 | 0.33 | 1.68 | 3.5 | 12.1 | 4.0 |
| IPP, persistent emotion (0.95/h) | 59.6 k | 0.94 | 0.13 | 0.32 | 1.59 | 3.6 | 240.4 | 5.6 |
| IPP, fast + slow stimulus kernel | 141.6 k | 0.91 | 0.15 | 0.20 | 0.96 | 7.2 | 565.3 | 37.4 |
| Reference (assumed) | – | – | – | – | 0.50 | 13.1 | – | – |

### Study 4 — public data (N = 2,000, m = 3)

| Source | Posting events | Diurnal amplitude | Busiest/quietest | Median delay (h) | ≤ 5 min (%) | r* (BS / Money / Law / Workplace) | KS D (BS / Money / Law / Workplace) |  |
|---|---|---|---|---|---|---|---|---|
| Bluesky (UTC) | 10582 k | 0.31 | 2.7 | 0.22 | 37.1 |  |  |  |
| Money.SE (US Eastern) | 341 k | 0.58 | 3.4 | 5.17 | 2.3 |  |  |  |
| Law.SE (US Eastern) | 233 k | 0.46 | 2.7 | 5.92 | 1.8 |  |  |  |
| Workplace.SE (US Eastern) | 515 k | 0.55 | 3.8 | 4.35 | 3.1 |  |  |  |
| IPP (proposed) | 60.3 k | 0.63 | 6.1 | 1.59 | 3.7 | 0.64 / 0.74 / 0.84 / 0.83 | 0.41 / 0.39 / 0.41 / 0.36 |  |
| HPP | 38.5 k | 0.00 | 1.0 | 3.47 | 1.6 | 0.23 / 0.16 / 0.18 / 0.18 | 0.51 / 0.25 / 0.27 / 0.23 |  |
| Polling | 38.5 k | 0.00 | 1.0 | 3.24 | 1.6 | 0.23 / 0.20 / 0.19 / 0.21 | 0.50 / 0.27 / 0.29 / 0.24 |  |
| HPP (rate-matched) | 60.2 k | 0.00 | 1.0 | 1.91 | 2.9 | 0.32 / 0.28 / 0.23 / 0.24 | 0.44 / 0.38 / 0.40 / 0.35 |  |
| Polling (rate-matched) | 60.2 k | 0.00 | 1.0 | 1.84 | 3.0 | 0.10 / 0.03 / 0.04 / 0.06 | 0.43 / 0.38 / 0.41 / 0.35 |  |
| IPP, circadian only (no stimuli) | 38.4 k | 0.64 | 7.1 | 3.14 | 1.8 | 0.62 / 0.70 / 0.80 / 0.82 | 0.49 / 0.23 / 0.25 / 0.21 |  |
| IPP, flat baseline + stimuli | 59.8 k | 0.10 | 1.4 | 1.68 | 3.5 | 0.57 / 0.70 / 0.79 / 0.74 | 0.42 / 0.38 / 0.41 / 0.36 |  |
| IPP, persistent emotion (0.95/h) | 59.6 k | 0.64 | 5.9 | 1.59 | 3.6 | 0.65 / 0.75 / 0.84 / 0.83 | 0.41 / 0.38 / 0.41 / 0.35 |  |
| IPP, fast + slow stimulus kernel | 141.6 k | 0.61 | 5.3 | 0.96 | 7.2 | 0.65 / 0.76 / 0.84 / 0.82 | 0.34 / 0.50 / 0.52 / 0.47 |  |

### Study 1 — scheduler comparison against the assumed references (N = 800, m = 5; 72 h; 5 replications)

| Scheduler | Posting events / run | Pearson r | TV | KS D | Median delay (h) | ≤ 5 min (%) | VMR hourly | VMR detrended |
|---|---|---|---|---|---|---|---|---|
| IPP (proposed) | 34.1 k | 0.93 | 0.15 | 0.28 | 1.35 | 4.3 | 124.9 | 8.1 |
| HPP | 15.4 k | 0.12 | 0.33 | 0.44 | 2.56 | 2.0 | 1.1 | 0.7 |
| Polling | 15.4 k | -0.25 | 0.33 | 0.43 | 2.38 | 2.2 | 0.6 | 0.4 |
| HPP (rate-matched) | 34.2 k | 0.19 | 0.32 | 0.32 | 1.52 | 3.6 | 0.9 | 0.6 |
| Polling (rate-matched) | 34.1 k | 0.24 | 0.33 | 0.31 | 1.52 | 3.5 | 0.4 | 0.3 |
| IPP, circadian only (no stimuli) | 15.4 k | 0.95 | 0.12 | 0.41 | 2.29 | 2.3 | 65.6 | 0.7 |
| IPP, flat baseline + stimuli | 34.3 k | 0.86 | 0.28 | 0.29 | 1.39 | 4.1 | 17.6 | 5.9 |
| IPP, persistent emotion (0.95/h) | 33.6 k | 0.94 | 0.14 | 0.28 | 1.36 | 4.2 | 121.7 | 8.0 |
| IPP, fast + slow stimulus kernel | 119.2 k | 0.88 | 0.16 | 0.11 | 0.63 | 8.8 | 508.1 | 68.5 |
| Reference (assumed) | – | – | – | – | 0.50 | 13.1 | – | – |

### Study 4 — public data (N = 800, m = 5)

| Source | Posting events | Diurnal amplitude | Busiest/quietest | Median delay (h) | ≤ 5 min (%) | r* (BS / Money / Law / Workplace) | KS D (BS / Money / Law / Workplace) |  |
|---|---|---|---|---|---|---|---|---|
| Bluesky (UTC) | 10582 k | 0.31 | 2.7 | 0.22 | 37.1 |  |  |  |
| Money.SE (US Eastern) | 341 k | 0.58 | 3.4 | 5.17 | 2.3 |  |  |  |
| Law.SE (US Eastern) | 233 k | 0.46 | 2.7 | 5.92 | 1.8 |  |  |  |
| Workplace.SE (US Eastern) | 515 k | 0.55 | 3.8 | 4.35 | 3.1 |  |  |  |
| IPP (proposed) | 34.1 k | 0.60 | 5.3 | 1.35 | 4.3 | 0.65 / 0.76 / 0.85 / 0.83 | 0.39 / 0.43 / 0.45 / 0.40 |  |
| HPP | 15.4 k | 0.00 | 1.1 | 2.56 | 2.0 | 0.17 / 0.14 / 0.10 / 0.12 | 0.47 / 0.33 / 0.35 / 0.30 |  |
| Polling | 15.4 k | 0.00 | 1.1 | 2.38 | 2.2 | 0.22 / 0.16 / 0.13 / 0.16 | 0.47 / 0.35 / 0.37 / 0.32 |  |
| HPP (rate-matched) | 34.2 k | 0.00 | 1.0 | 1.52 | 3.6 | 0.41 / 0.30 / 0.34 / 0.33 | 0.41 / 0.42 / 0.44 / 0.39 |  |
| Polling (rate-matched) | 34.1 k | 0.00 | 1.0 | 1.52 | 3.5 | 0.28 / 0.23 / 0.18 / 0.17 | 0.41 / 0.42 / 0.44 / 0.39 |  |
| IPP, circadian only (no stimuli) | 15.4 k | 0.64 | 7.2 | 2.29 | 2.3 | 0.60 / 0.70 / 0.79 / 0.81 | 0.46 / 0.32 / 0.34 / 0.29 |  |
| IPP, flat baseline + stimuli | 34.3 k | 0.17 | 1.6 | 1.39 | 4.1 | 0.59 / 0.72 / 0.82 / 0.76 | 0.40 / 0.43 / 0.45 / 0.40 |  |
| IPP, persistent emotion (0.95/h) | 33.6 k | 0.59 | 5.0 | 1.36 | 4.2 | 0.65 / 0.75 / 0.84 / 0.83 | 0.39 / 0.43 / 0.45 / 0.40 |  |
| IPP, fast + slow stimulus kernel | 119.2 k | 0.63 | 6.5 | 0.63 | 8.8 | 0.69 / 0.78 / 0.87 / 0.84 | 0.31 / 0.58 / 0.61 / 0.55 |  |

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
| Surrogate, coarse states | 262.7 | 104.7 | +158.1 [133.3, 185.0] | < .001 | 100% | +0.87 [0.70, 1.06] |
| claude-sonnet-5.5_r0 | 267.6 | 104.0 | +163.6 [129.5, 224.4] | < .001 | 100% | +1.00 [0.78, 1.35] |
| claude-sonnet-5.5_r1 | 264.8 | 104.0 | +160.8 [121.7, 225.5] | < .001 | 100% | +0.97 [0.66, 1.62] |
| claude-sonnet-5.5_r2 | 245.6 | 104.0 | +141.6 [112.3, 182.9] | < .001 | 100% | +0.83 [0.61, 1.08] |
| claude-sonnet-5.5_r3 | 286.0 | 102.3 | +183.7 [138.9, 253.9] | < .001 | 100% | +1.05 [0.79, 1.47] |
| claude-sonnet-5.5_r4 | 266.3 | 103.5 | +162.8 [128.0, 204.8] | < .001 | 95% | +0.95 [0.73, 1.27] |
| gemini-3.5-flash_r0 | 265.1 | 100.9 | +164.2 [124.6, 238.4] | < .001 | 98% | +1.14 [0.70, 2.18] |
| gpt-5.6-terra_r0 | 275.9 | 100.2 | +175.7 [140.4, 236.2] | < .001 | 100% | +0.85 [0.67, 1.12] |

### Sensitivity — one setting at a time (40 paired replications; Holm-adjusted p; simultaneous 95% intervals)

| Configuration | Conc. adopters | Dist. adopters | Difference [simult. 95% CI] | Median diff. | p (Holm) | Adopters verdict | Conc. larger | t50 difference (h) | t50 verdict | Hawkes η conc / dist |
|---|---|---|---|---|---|---|---|---|---|---|
| Community network | 194.8 | 65.9 | +128.9 [90.0, 221.0] | +104.0 | < .001 | supported | 98% | +1.54 [1.18, 2.37] | supported | 0.971 / 0.934 |
| N = 800, m = 5 | 146.3 | 45.1 | +101.2 [78.7, 146.5] | +82.0 | < .001 | supported | 100% | +0.80 [0.52, 1.12] | supported | 0.983 / 0.979 |
| Random network | 11.5 | 14.1 | −2.6 [−10.2, 4.2] | −0.5 | .384 | directional | 45% | −0.12 [−4.18, 2.27] | directional | 0.817 / 0.808 |
| S_max = 2 | 303.4 | 110.7 | +192.7 [145.2, 256.0] | +154.5 | < .001 | supported | 100% | +0.95 [0.69, 1.39] | supported | 0.979 / 0.954 |
| S_max = 4 | 250.8 | 96.8 | +153.9 [119.1, 214.7] | +125.5 | < .001 | supported | 100% | +0.92 [0.71, 1.16] | supported | 0.982 / 0.960 |
| kappa = 0.12 | 255.1 | 103.8 | +151.2 [110.5, 229.5] | +113.0 | < .001 | supported | 100% | +0.95 [0.67, 1.45] | supported | 0.974 / 0.949 |
| kappa = 0.20 | 283.2 | 100.8 | +182.4 [145.0, 241.1] | +185.5 | < .001 | supported | 100% | +1.08 [0.86, 1.33] | supported | 0.982 / 0.963 |
| p_view = 0.4 | 220.9 | 95.8 | +125.0 [86.3, 199.1] | +97.0 | < .001 | supported | 98% | +0.80 [0.55, 1.04] | supported | 0.973 / 0.945 |
| p_view = 0.6 | 275.4 | 108.9 | +166.5 [134.0, 207.0] | +143.5 | < .001 | supported | 100% | +0.93 [0.73, 1.16] | supported | 0.983 / 0.962 |
| Base case | 257.3 | 101.5 | +155.8 [116.1, 232.3] | +113.0 | < .001 | supported | 100% | +1.00 [0.69, 1.41] | supported | 0.977 / 0.955 |

Power: SD of paired adopter differences = 126.4; minimal detectable mean difference (80% power, two-sided α = .05) = 91 adopters with 15 pairs and 56 with 40 pairs.

### Extensions (40 paired replications)

| Variant | Concentrated (SD) | Distributed (SD) | Adopter difference [95% CI] | t50 difference (h) [95% CI] |
|---|---|---|---|---|
| Fast + slow stimulus kernel | 156.1 (84.5) | 64.7 (16.2) | +91.4 [71.7, 119.6] | +0.24 [0.11, 0.37] |
| Markov emotion, persistence 0.8/h | 304.7 (135.0) | 103.5 (18.0) | +201.2 [167.5, 249.8] | +1.31 [1.05, 1.86] |
| Markov emotion, persistence 0.95/h | 243.3 (95.5) | 100.7 (16.2) | +142.6 [116.2, 172.4] | +0.73 [0.56, 0.93] |

### S_max × κ grid (10 paired replications per cell)

|  | κ = 0.1 | κ = 0.12 | κ = 0.16 | κ = 0.2 | κ = 0.25 |
|---|---|---|---|---|---|
| S_max = 1.5 | 58 k ev; Δ +147 (100%); Δt50 +0.97 | 61 k ev; Δ +193 (100%); Δt50 +1.19 | 66 k ev; Δ +173 (100%); Δt50 +1.16 | 72 k ev; Δ +205 (100%); Δt50 +1.20 | 79 k ev; Δ +223 (90%); Δt50 +1.32 |
| S_max = 2 | 59 k ev; Δ +187 (100%); Δt50 +1.16 | 63 k ev; Δ +216 (100%); Δt50 +1.34 | 69 k ev; Δ +227 (100%); Δt50 +1.31 | 77 k ev; Δ +216 (100%); Δt50 +1.24 | 86 k ev; Δ +186 (100%); Δt50 +0.92 |
| S_max = 2.5 | 61 k ev; Δ +128 (100%); Δt50 +0.81 | 65 k ev; Δ +147 (100%); Δt50 +1.04 | 72 k ev; Δ +134 (100%); Δt50 +0.74 | 81 k ev; Δ +236 (100%); Δt50 +1.22 | 92 k ev; Δ +179 (100%); Δt50 +1.03 |
| S_max = 3 | 62 k ev; Δ +118 (100%); Δt50 +0.74 | 66 k ev; Δ +134 (100%); Δt50 +0.79 | 75 k ev; Δ +146 (100%); Δt50 +1.26 | 85 k ev; Δ +197 (100%); Δt50 +1.15 | 98 k ev; Δ +193 (100%); Δt50 +1.26 |
| S_max = 4 | 65 k ev; Δ +89 (100%); Δt50 +1.08 | 70 k ev; Δ +107 (100%); Δt50 +0.95 | 81 k ev; Δ +178 (100%); Δt50 +1.06 | 95 k ev; Δ +180 (100%); Δt50 +1.18 | 111 k ev; Δ +163 (100%); Δt50 +1.07 |
| S_max = 5 | 67 k ev; Δ +123 (100%); Δt50 +1.18 | 73 k ev; Δ +113 (100%); Δt50 +1.17 | 87 k ev; Δ +137 (100%); Δt50 +0.86 | 103 k ev; Δ +126 (100%); Δt50 +0.93 | 125 k ev; Δ +161 (100%); Δt50 +1.15 |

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
