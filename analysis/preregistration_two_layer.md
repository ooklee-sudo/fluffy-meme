# Pre-registration draft: two-layer refinement (Propositions 2a and 2b)

Status: DRAFT. Not yet registered. Lodge this on OSF (or AsPredicted) **before** the next Anthropic Economic Index release is downloaded, and record the timestamp in the paper.

## Background
Section 7.2 of the paper proposes, after seeing the April–May 2026 data, that:
- **P2a (national layer):** the purpose of use (coursework share, personal share) varies with national but not regional income.
- **P2b (individual layer):** delegation (directive share) varies with income within countries as well as across them, once the level of use is held fixed.

## Data
The first Anthropic Economic Index release after the registration date that reports country and subregion data. Only regions published in that release and matched to DOSE regional output; countries with at least three such regions.

## Models (fixed in advance; code: `analysis/mundlak.py`)
Stacked hybrid model. Each country with at least three regions enters through its regions, weighted 1/n regions; all other countries enter once.
- Between gradient: log GNI per capita.
- Within gradient: log regional output per capita minus its country mean.
- Controls: national log Claude use per capita; regional deviation in log use per capita; world-region fixed effects.
- Standard errors clustered by country.

## Predictions and decision rules
1. **P2a, coursework:** between − within < 0, two-sided p < 0.05.
2. **P2a, personal:** between − within > 0, two-sided p < 0.05.
3. **P2b, delegation:** within-country coefficient on the directive share < 0, one-sided p < 0.05.
4. **P2b, delegation:** between-country coefficient on the directive share not significantly negative (p ≥ 0.05) once log use per capita is held fixed.

Results are reported in full, including predictions that fail. P2a is supported if predictions 1 and 2 hold; P2b is supported if prediction 3 holds. Prediction 4 is secondary.

## Exclusions
None beyond those stated above. No other outcomes, subsamples or specifications count as confirmatory.
