# OSF registration: final text for every field

Copy each block into the field of the same name. Attach the files listed under "Files".
Code SHA-256: `3a43f7f691960eb7c0158d6b677715916cbeda75d2f82139082ae47b19d37a65`

## Files (attach where the form allows uploads; max 5 per field)
- Data collection procedures field: `preregistration_two_layer.md`
- Statistical models field: `prereg_test.py`, `README.md`, `may2026_paper_sample.txt`, `jun2026release_registered_rules.txt`

---

## Registration metadata

**Title**
```
Two layers of generative AI appropriation: National and individual sources of the purpose of use and of delegation
```

**Description**
```
This registration pre-specifies a confirmatory test of two propositions derived from an earlier analysis of the Anthropic Economic Index (releases of August 2025 to June 2026, covering more than 100 countries and about 450 subnational regions).

In those data, the purpose for which people use generative AI (coursework versus personal use) varied with income across countries but not across regions within countries, whereas delegation (the share of directive conversations) varied with regional income within countries once the level of use was held fixed. From this we derived two propositions:

P2a (national layer): The purpose of use varies with national but not with regional income.
P2b (individual layer): Delegation varies with income within countries as well as across them, once the level of use is held fixed.

Because these propositions were formulated after examining the earlier releases, they are tested here only on the first Anthropic Economic Index release published after the date of this registration, which the author has not accessed. The model, variables, sample rules, predictions and decision rules are fixed in advance and described in the attached document; the analysis code (a single standalone script) and its validation on earlier data are attached. All results will be reported, including predictions that fail.
```

**License:** CC-By Attribution 4.0 International

**Statement of Purpose**
```
To provide a confirmatory, pre-specified test of propositions that were developed post hoc from earlier data, so that their support or rejection on new data can be judged independently of the analyses that motivated them.
```

---

## Overview

**Research questions or hypotheses**
```
H1 (P2a, coursework). In a stacked hybrid model, the between-country gradient of the coursework share on log GNI per capita is more negative than the within-country gradient on log regional output per capita (difference < 0, two-sided p < 0.05).

H2 (P2a, personal use). The between-country gradient of the personal-use share on log GNI per capita is more positive than the within-country gradient on log regional output per capita (difference > 0, two-sided p < 0.05).

H3 (P2b, delegation). Holding log Claude use per capita fixed, the within-country gradient of the directive (delegation) share on log regional output per capita is negative (one-sided p < 0.05).

H4 (P2b, secondary). Holding log Claude use per capita and world region fixed, the between-country gradient of the directive share on log GNI per capita is not significantly negative (p >= 0.05).

P2a is supported if H1 and H2 hold; P2b is supported if H3 holds. H4 is secondary.
```

**Foreknowledge:** next release not yet published → "Data exists but the authors cannot observe it yet." (published but not opened → "...have not observed it yet.")

**Explanation of foreknowledge and managing unintended influences**
```
The author has analyzed earlier releases of the Anthropic Economic Index (August 2025, November 2025, February 2026, and April and May 2026, published between September 2025 and June 2026). Hypotheses H1 to H4 were derived from those analyses: in the earlier data, coursework and personal-use shares varied with income across but not within countries, and the directive share varied with regional income within countries once the level of use was held fixed. These hypotheses are therefore not independent of prior evidence; this registration is designed to test them on new data.

To limit unintended influences: (1) The confirmatory test uses only the first Anthropic Economic Index release published after the date of this registration, which the author has not accessed. Earlier releases are excluded from the confirmatory test. (2) The model, variables, controls, sample rules, weighting, standard errors, and decision rules are fixed in this registration, and the analysis code is attached: prereg_test.py (SHA-256 3a43f7f691960eb7c0158d6b677715916cbeda75d2f82139082ae47b19d37a65), a single standalone script that takes the release file as input. It will be applied without modification except for changes required by the format of the new release (for example, renamed variables), which will be documented. Its validation on earlier data is attached (README.md and two validation outputs). (3) Hypotheses are directional and decision rules are stated in advance. (4) All four hypotheses will be reported regardless of outcome. Any additional analyses will be labeled exploratory.
```

---

## Research design

**Study type:** Non-randomized study (also tick "Adjustment or control-based design" if multiple choice)
```
Observational, cross-sectional analysis of aggregate usage data at the country and subnational-region level. Controls for the level of AI use and world-region fixed effects are included to compare income gradients across and within countries, not to isolate a causal effect of income.
```

**Intention for causal interpretation:** Indirect inference on causal relationship(s)
```
The study tests whether income gradients in the purpose of use and in delegation differ between and within countries, which bears on whether these patterns arise from shared national structures or from individual resources. The design does not identify the causal effect of income or of national institutions; results are interpreted as associations consistent or inconsistent with the propositions.
```

**Blinding:** No blinding is involved.

**Study design**
```
Observational analysis of a single, not-yet-accessed release of public aggregate data. Units are countries and subnational regions (ISO 3166-2). Countries with at least three matched regions enter through their regions (weighted 1 / number of regions); all other countries enter once. A stacked hybrid (between-within) regression separates the between-country income gradient (log GNI per capita) from the within-country gradient (log regional output per capita minus its country mean), holding the level of AI use and world region fixed. If the release covers several months, the months are pooled for the primary test and analyzed separately as a secondary analysis.

Full details are in the attached files: preregistration_two_layer.md (hypotheses and decision rules), prereg_test.py (analysis code) and README.md (inputs, usage and validation on earlier data).
```

---

## Sampling

**Data collection procedures**
```
No new data are collected. The analysis uses existing, publicly released aggregate data.

Source and timing. The target dataset is the first release of the Anthropic Economic Index published after the date of this registration (distributed by Anthropic, including via its public Hugging Face dataset). It will be downloaded once, after registration. Earlier releases are not used for the confirmatory test.

Population and sampling frame. All countries and subnational regions (ISO 3166-2) for which the release reports usage shares by purpose and by mode of collaboration. Anthropic publishes only units that meet its own privacy thresholds; the author has no control over which units are published.

Linked data. Regional output per capita and population from DOSE (Wenz et al. 2023), matched to ISO 3166-2 codes with the name-matching procedure in the attached code; national GNI per capita (Atlas method) and world regions from the World Bank, latest available year.

Inclusion and exclusion.
- Countries: included if the release reports the outcome and Claude use per capita, and GNI per capita is available.
- Regions: included if the release reports the outcome and usage share, the region is matched to DOSE, and its country has GNI data.
- A country enters through its regions only if it has at least three such regions; otherwise it enters as a single country observation.
- Units with zero or undefined denominators for an outcome are excluded for that outcome.
No other exclusions (for example, of outliers) will be made.
```

**Sample size**
```
Two levels. Expected sizes, based on the June 2026 release analyzed with the registered rules before registration (actual sizes depend on which units Anthropic publishes):
- Countries: about 120 in total.
- Regions: about 300 to 390 regions per month, nested in about 31 to 36 countries that have at least three matched regions; these countries enter through their regions, and the remaining countries (about 85) enter as single observations.
Cluster sizes are unequal: the number of regions per country ranges from 3 to over 40. Each country's regions are weighted by 1 / (number of its regions), so each country carries a total weight of 1. If the release covers several months, each month contributes its own set of observations, clustered by country across months.
```

**Sample size rationale**
```
The sample size is fixed by the units Anthropic publishes; no sampling decision is made by the author. Based on standard errors in earlier releases, the within-country gradient of the directive share has a standard error of about 0.4 to 0.45 per log point in a single month, giving roughly 80% power (one-sided alpha = 0.05) to detect a gradient of about 1.1 points per log point; earlier estimates ranged from -0.75 to -1.58. For the between-minus-within differences in the purpose of use, the standard error is about 1.2 to 1.6, giving roughly 80% power for differences of about 3.5 to 4.5 points; earlier estimates ranged from 2.7 to 4.6 in absolute value. Power is therefore moderate. Pooling months within the release (the primary test when more than one month is reported) increases it. In the June 2026 release, analyzed with the registered rules, H1 was supported when April and May were pooled (p = 0.015) but not in May alone (p = 0.087), so a single-month release may lack power for H1.
```

**Starting and stopping rules**
```
No pilot testing and no sequential data collection. The confirmatory dataset is the first Anthropic Economic Index release published after this registration date. It will be downloaded once and analyzed once with the registered code; no data from it will be examined before registration. If that release does not report subnational data or the required purpose and collaboration measures, the first subsequent release that does will be used instead, and this will be reported. If the release reports more than one month, the primary test pools all months in the release, with month-specific intercepts and controls; single-month results are reported as secondary.
```

---

## Variables

**Manipulated variables**
```
None. This is an observational study with no randomization or manipulation.
```

**Measured variables**
```
All variables are measured at the country level and at the subnational-region (ISO 3166-2) level in the target Anthropic Economic Index release, unless stated otherwise. Metric names refer to the release's "overall" category.

Outcomes (from the release):
- use_case_work_pct, use_case_coursework_pct, use_case_personal_pct: shares of conversations by purpose.
- collaboration_directive_pct, collaboration_feedback_loop_pct, collaboration_learning_pct, collaboration_task_iteration_pct, collaboration_validation_pct: shares of conversations by mode of collaboration.

Predictors:
- GNI per capita, Atlas method, current US$ (World Bank NY.GNP.PCAP.CD), latest available year, country level.
- Regional output (GRP) per capita (DOSE; Wenz et al. 2023), latest available year for each region.

Covariates:
- National Claude use per capita: usage_per_capita_index reported for each country in the release.
- Regional Claude use: usage_pct (the region's share of global usage) reported in the release, and regional population from DOSE.
- World region: World Bank regional classification (7 regions).

Variables used for inclusion and exclusion:
- Whether a unit is published in the release with non-missing outcome and usage measures.
- Whether a region is matched to a DOSE region (ISO 3166-2 code).
- Number of matched regions per country (a country enters through its regions only if it has at least 3).
- Reference month (date_start) of each record, if the release covers more than one month.
```

**Indices**
```
Derived variables, computed separately for each unit (country or region) and month:

1. Coursework share (%) = coursework / (work + coursework + personal) x 100
2. Personal share (%) = personal / (work + coursework + personal) x 100
3. Directive share (%) = directive / (directive + feedback_loop + learning + task_iteration + validation) x 100
   (Units with a zero denominator are excluded for that outcome.)
4. Between-country predictor: ln(GNI per capita).
5. Within-country predictor: dev_r = ln(GRP per capita_r) - mean over the country's included regions of ln(GRP per capita).
   Set to 0 for countries that enter as a single observation.
6. National use control: ln(usage_per_capita_index_c).
7. Regional use per capita: ln(usage_pct_r / population_r).
   Regional use control: udev_r = ln(usage_pct_r / population_r) - mean over the country's included regions of the same quantity.
   Set to 0 for countries that enter as a single observation.
8. Weight: w_r = 1 / (number of included regions in country c) for regional observations; w = 1 for country observations.

Model (estimated by weighted least squares, standard errors clustered by country):
y_i = a + b_B * ln(GNI_c) + b_W * dev_i + g1 * ln(use_c) + g2 * udev_i + region fixed effects + e_i
With several months pooled, the intercept, g1, g2 and region fixed effects are interacted with month; b_B and b_W are common.
Between-minus-within difference = b_B - b_W, tested with a Wald test using the clustered covariance matrix.
```

---

## Analysis plan

**Statistical models**
```
All hypotheses are tested with one weighted least squares (WLS) regression per outcome, the stacked hybrid ("between-within", Mundlak-type) model described under Indices:

y_i = a + b_B * ln(GNI_c) + b_W * dev_i + g1 * ln(use_c) + g2 * udev_i + world-region fixed effects + e_i

where i is a regional observation (for countries with at least 3 included regions) or a country observation (all other countries), weights are 1 / (number of included regions in the country) for regional observations and 1 for country observations, and standard errors are cluster-robust by country (statsmodels, cov_type = "cluster", default small-sample correction). No other interactions, subgroups or random effects are included.

Outcomes and tests:
- H1: y = coursework share. Wald test of b_B - b_W = 0; predicted direction b_B - b_W < 0.
- H2: y = personal share. Wald test of b_B - b_W = 0; predicted direction b_B - b_W > 0.
- H3: y = directive share. One-sided test of b_W < 0.
- H4 (secondary): y = directive share. Two-sided test of b_B; predicted not significantly negative.

Pooling across months. If the release reports one month, the model is estimated on that month. If it reports several months, the primary model pools all months in the release: the intercept, g1, g2 and the region fixed effects are interacted with month, b_B and b_W are common across months, and standard errors remain clustered by country. Month-by-month estimates are reported as secondary.

No positive or negative controls, manipulation checks or convergence criteria apply (OLS has a closed-form solution). No model is conditional on assumption tests. Code: prereg_test.py (attached; SHA-256 given above; see README.md).
```

**Transformations**
```
- Income variables, national use per capita and regional use per capita are natural-log transformed.
- Regional log output per capita and regional log use per capita are centered on their country means, computed over the country's included regions in that month (dev and udev). For countries entering as a single observation, dev and udev are set to 0.
- Outcomes are shares in percent (0-100) and are not transformed.
- World region is dummy-coded, with one region as the omitted reference category; month is dummy-coded in the same way when months are pooled.
- No standardization, winsorizing or other recoding is applied.
```

**Inference criteria**
```
- H1: supported if b_B - b_W < 0 with two-sided p < 0.05.
- H2: supported if b_B - b_W > 0 with two-sided p < 0.05.
- H3: supported if b_W < 0 with one-sided p < 0.05 (equivalently, the upper bound of the 90% confidence interval is below 0).
- H4 (secondary): consistent with P2b if b_B is not significantly negative (two-sided p >= 0.05). Because a non-significant result is weak evidence, b_B and its 95% confidence interval will be reported and interpreted accordingly.

Decision rules for the propositions:
- P2a is supported only if both H1 and H2 are supported. Because both must hold (an intersection-union test), no multiplicity correction is applied within P2a.
- P2b is supported if H3 is supported.
- P2a and P2b are judged separately. As a secondary check, Holm-adjusted p-values across H1, H2 and H3 will also be reported.

Estimates, standard errors and confidence intervals will be reported for all hypotheses regardless of significance. Results in the predicted direction but with p >= 0.05 are reported as "not supported".
```

**Data inclusion and exclusion**
```
- Units published in the target release with non-missing values for the outcome and for usage (usage_per_capita_index for countries; usage_pct for regions) are included.
- Countries require World Bank GNI per capita and a World Bank region.
- Regions require a match to a DOSE region with output and population data.
- A country enters through its regions only if at least 3 of its regions meet these criteria; otherwise it enters as one country-level observation, if it meets the country criteria.
- Units with a zero denominator for an outcome are excluded for that outcome only.
- No outliers are removed, winsorized or downweighted beyond the registered weights.
- No data from earlier releases are included in the confirmatory test.
```

**Missing data**
```
Analyses use all available data for each outcome (complete-case analysis). Units missing the outcome, the predictor or a control variable are excluded from that model. No imputation is performed. The number of countries and regions entering each model, and the number excluded at each step, will be reported.
```

**Other planned analysis**
```
Secondary and exploratory analyses, reported separately and labeled as such:
1. Month-by-month estimates of H1 to H4 if the release covers several months.
2. Equivalence tests (two one-sided tests) of whether |b_W| is smaller than half of |b_B| for the coursework and personal shares.
3. The same model for the augmentation share (learning + task iteration + validation as a share of the five collaboration modes), without a directional prediction.
4. Robustness of H3: unweighted country fixed-effects regression of the directive share on ln(GRP per capita) and the regional use control; excluding the United States; dropping the half of regions with the lowest usage share; developing (GNI per capita < $13,935) and high-income countries separately.
5. First-level contrast: the same model with ln(use per capita) as the outcome, without use controls.
None of these analyses changes the decision rules above.
```

---

## Other

**Context and additional information** (verify the affiliation sentence before submitting)
```
This registration accompanies a manuscript that analyzes how the use of generative AI differs across and within countries using the Anthropic Economic Index (releases of August 2025 to June 2026). That manuscript tested three propositions about national appropriation of generative AI using a designated family of core tests corrected for multiple testing. One proposition, that income gradients in the mode and purpose of use appear across but not within countries, was supported for the purpose of use but not for delegation. The manuscript therefore proposes, explicitly after the fact, a two-layer refinement: the purpose of use is shaped largely by national structures (P2a), whereas delegation also follows individual resources and local experience with AI (P2b). This registration fixes a confirmatory test of that refinement on data not yet available to the author.

The author has no affiliation with Anthropic and no access to the underlying conversation data beyond the public aggregate releases. The data are published by a single provider and cover only one AI system (Claude), and the classification of conversations is produced by the provider's automated system; changes to that system between releases may affect the measures. Any such change documented by the provider will be reported, but it will not change the registered analysis.

Results will be reported in the manuscript or in a revision, together with a link to this registration, whether or not the predictions are supported.
```

**Embargo:** Enter registration into embargo → 2028-12-21
