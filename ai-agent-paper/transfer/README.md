# Do planted errors predict natural errors?

Plan and its two later additions: `PLAN.md`. AI agents only. Counts only; no journal, paper or author is named with an irregularity. Crossref records and raw logs are not copied here.

```bash
python collect.py refs JOURNAL; python collect.py records PART OF; python app.py lists
python app.py run raw_mainK.jsonl CAP LIST...; python app.py score raw_mainK.jsonl OUT; python analyze.py scores.jsonl 0.02027
python collect_novol.py JOURNAL; python follow.py run raw_followK.jsonl CAP; python follow.py score raw_follow1.jsonl ...
python rule.py apprun raw_rule_app.jsonl; python rule.py followrun raw_rule_follow.jsonl; python rule.py score raw_rule_app.jsonl raw_rule_follow.jsonl
```

- `results.txt`: main run, 408 checks, none failed, 0.92 USD. H1 fails, H2 holds, H3 fails for one model, H4 cannot be tested because no checker was rejected.
- Correction: one planted author swap changed nothing (both authors are named Kim). Results are given with and without it.
- `results_follow.txt`: references without a volume, 96 checks, 0.28 USD. F1 fails, F2 holds as planned. Four of the 19 natural cases were a volume and a page run together, which agents read correctly. Without them F2 fails: the natural rate is 94%.
- `results_rule.txt`: old and explicit rule, 104 checks, 0.55 USD. R1 holds. The additional flags under the explicit rule concern eight references that leave out a volume or page or have another title, so they follow the rule.
- The first pass of the main run and one follow-up pass were cut off by a time limit; only missing checks were run again. The cost of the cut-off calls is not recorded.
