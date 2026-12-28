# Analysis plan for the agent-only pilot

Written and committed on 28 December 2026, after two calibration rounds and before any main run.

## Question
Does Accountable Delegation leave fewer seeded errors in the final file than the same number of generic review rounds?

## What calibration showed
- Small packets (17 literature entries, 30 reviews; seeds 901, 902): 79 of 80 seeded errors were corrected in a single pass.
- Large packets (61 entries, 152 reviews; seeds 903, 904): 77 of 80 after a single pass, 80 of 80 after generic review, 77 of 80 after Accountable Delegation.
- Packet size was raised once, because small packets were at the ceiling. It is not changed again, although large packets are close to the ceiling too. A parsing bug (text after the JSON object) was fixed.

## Design
- 10 new packets (seeds 1 to 10), 4 models, 3 arms: 40 packet-model pairs, 10 seeded errors each.
- `single`: one call produces the final file.
- `generic_review`: the same first file, then four rounds of "review and correct".
- `accountable_delegation`: the same first file, then three separate unit-by-unit checks with evidence, then one revision. Every unit is checked, because the packets are far below the audit size of 299.
- Both longer arms therefore use four more calls than `single`.
- Agents only. No human takes part, so this does not replace the experiment with research teams.

## Outcomes
- Primary: share of the 10 seeded errors corrected (score 2). Scoring is automatic, in `materials.py`.
- Secondary: new errors, output tokens and cost, and, for errors that remained after the first pass, whether the verifier flagged them or marked them ok.

## Analysis
- Primary contrast: `accountable_delegation` minus `generic_review`, paired by packet and model.
- 95% interval from 10,000 bootstrap resamples of packets; two-sided sign-flip test over packets.
- If the whole interval lies within plus or minus 10 percentage points, we conclude there is no advantage of practical size on such tasks. This is half of the 20 points assumed for the human experiment.
- Failed stages keep the previous file and stay in the analysis. Pairs that fail completely are reported and rerun once.
- Results are reported whatever their direction.
