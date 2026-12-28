# Confirmatory study: analysis plan

Status: committed before any model has seen this material. The only step left before the main run is one calibration with two extra packets (8 calls). It can change formatting or prompts that fail to run. It cannot change hypotheses, thresholds or error types. Any change is listed at the end of this file and committed before the main run. AI agents only, no human participants.

**Why.** Three findings of the paper came from looking at results: detection varies by error type (Section 6.1), a 90% rule by type separates good checks from bad (Section 6.1), and an explicit rule closes a gap (Section 6.3). Here they are predictions, tested on new tasks and new data.

## Material

- **Coding (30 packets of 50 units).** Real online comments with one emotion code from a codebook of 28 codes, a quote and a duplicate mark, and a table of counts. Source: GoEmotions (Demszky et al., 2020) with the codes of single raters. A clean unit has a comment on which all raters (at least three) agreed. Two errors per packet of each type: far code (opposite valence), near code (a confusion that raters made, drawn from half of the natural deviations), altered quote (one word dropped, added or expanded, same meaning), unmarked duplicate, wrong count.
- **Statistics (60 packets of 40 statements).** Three regressions that we ran on each of 15 public observational data sets, with four versions per data set. A program writes the statements from the output. One error per packet of each type: altered number, truncated number (cut off, not rounded), wrong significance, wrong direction, causal wording, wrong unit (percent against units), wrong controls, wrong sample, wrong comparison.
- **Natural deviations (8 lists of 50 units).** 80 comments on which at least three raters agreed and one rater gave another code. The unit carries the code of the deviating rater. These come from the half that was not used to choose near codes. They are disagreements among people, not proven mistakes.
- **Halves, fixed now.** Test half: coding packets 1 to 15 and versions 1 and 2 of each data set. Later work: the rest.

## Rules (three versions of every coding and statistics packet)

- **Base:** the rules leave open whether an altered quote, causal wording or a truncated number is an error. These three are the *rule types*, chosen now.
- **Attention:** base, plus one sentence that asks for attention to the same places, without saying what counts as an error.
- **Explicit:** base, plus sentences that say that these cases are errors.

The attention version separates a clearer rule from a hint about where to look. Four models as before; one run per packet, rule and model: 1,112 runs. Natural lists use the base rule.

**Flagged:** the unit is marked not ok, whatever the reason. A flag at either copy counts for an unmarked duplicate. Units missing from a log count as not flagged. Runs without readable output after three tries are repeated once and then left out and reported.

## Hypotheses

Pairs are the 56 combinations of model and error type (14 types).

- **H1 Uneven detection.** (a) Under the base rule, misses vary by error type within models more than chance allows (permutation of outcomes within runs, p < 0.01). (b) The quarter of pairs (14) with the most misses in the test half holds more than half of all misses in later work (lower 95% bound above 50%). By chance it would hold about a quarter.
- **H2 The 90% rule.** Pairs that reach 90% in the test half are accepted. In later work, rejected pairs miss at least 10 points more than accepted pairs (lower 95% bound above 10). H2b: accepted pairs miss less than 5% (upper bound).
- **H3 Completeness.** At least 95% of base logs are complete for every model. Completeness therefore cannot explain the differences in H1.
- **H4 Explicit rules.** For the rule types, the explicit version raises detection over the *attention* version by more than 10 points (lower 95% bound). H4b: the gain is larger than for the other types (lower bound of the difference above 0). H4c: the share of false alarms rises by less than 5 points (upper bound).
- **H5 Natural deviations.** Planted near codes, sampled from observed confusions, are flagged at a rate within 10 points of natural deviations (whole 95% interval). Planted far codes, which a researcher might imagine, overstate it by more than 10 points (lower bound). This is the claim of steps 1 to 3 in Section 5.3 for a task that needs interpretation. It may well fail, because natural deviations fall on comments that are harder to code.

**Decision.** The main claim of the paper counts as confirmed only if H1, H2 and H4 all hold. All three must hold, so no correction for several tests is needed. H2b, H3, H4b, H4c and H5 are secondary and reported one by one. If H1 or H2 fails, the paper returns to the narrower claim that logs do not show the strength of a checker. If H4 fails, the claim about explicit rules is limited to reference checks.

## Analysis

`analyze.py`, committed with this plan. Intervals: 4,000 bootstrap resamples of coding packets and, for statistics, of data sets, since versions of one data set are related. The program was tested with invented answers only: with built-in effects it finds them, and with one equal rate for all pairs it rejects H1.

## Limits known in advance

The errors in the main packets are planted, and the statements are written by a program. Models may have seen the public data in training, but not the errors. The explicit rule names the cases it is about, which is what a researcher would do after reading a log. The consensus of raters is a strong reference but not a proof.

## Reporting

One main run. All hypotheses are reported whatever the result.

## Changes after calibration

None. The calibration (8 calls, 0.03 USD) returned readable and complete logs for all four models. In these two packets the verifiers already found most errors under the base rule, including the three rule types, so H4 may meet a ceiling. The plan stays as it is.
