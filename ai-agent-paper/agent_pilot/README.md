# Agent-only pilot

Compares one pass, four generic review rounds, and Accountable Delegation on work packets with 10 seeded errors. No human took part.

```bash
python ../fetch_abstracts.py && mv abstracts.json ..      # source abstracts from OpenAlex
python run.py main.jsonl 1 2 3 4 5 6 7 8 9 10             # needs OpenRouter access; cost about 3.5 USD
python analyze.py main_results.jsonl                      # reproduces results.txt
```

- `PLAN.md` was committed before the main run. `results.txt` holds the planned analysis.
- Packets are rebuilt from seeds. If OpenAlex changes, the packets change too.
- `main_results.jsonl` leaves out the returned files, because they contain text from the abstracts.
- Not in the plan: excluding seed 6 with qwen4-35b-a3b. That revision returned an incomplete file (40 literature entries, no reviews, no analysis), and the runner did not catch it. Without the pair, the primary contrast is -1.17 points [-2.75, 0.33].

## Round 2

Harder packets, a fourth arm, and the revised method (`materials2.py`, `run2.py`, `analyze2.py`). The plan is `PLAN2.md`, committed before the main run; the output is `results_round2.txt`.

```bash
python run2.py out.jsonl 3.54 1 2 3 4 5 6 7        # second argument is the spending cap in USD
python analyze2.py main_results_round2.jsonl
```

## Can the logs be trusted?

`log_analysis.py` pools the errors left by the first pass in both rounds and asks how many the verifier flagged (`results_logs.txt`). The flagging outcome was in both plans; pooling it and making it the paper's main question was decided after the results were known.

**Correction.** `log_analysis.py` counted six removed literature entries as misses although the verifier could not have recognized them. `log_analysis_corrected.py` excludes them: 10 of 29, not 16 of 35 (`results_logs_corrected.txt`).

## Confirmatory experiment

Plan: `PLAN3.md`, committed before the main run. Result: `results_round3.txt`. H1, H2 and H4 were not supported; H3 was, but is a weak test. Raw logs quote abstracts and are not included.

```bash
python run3.py raw.jsonl 3.8 $(seq 1 30)
python score3.py raw.jsonl scores.jsonl
python analyze3.py scores.jsonl          # published scores: main_results_round3.jsonl
```

A few false alarms are correct reports of missing papers under a shortened title; the errors concerned were flagged elsewhere in the same logs or are counted as missed.

`decision_analysis.py` and `results_decision.txt`: exploratory analysis of rules for accepting a check, done after the confirmatory run.
