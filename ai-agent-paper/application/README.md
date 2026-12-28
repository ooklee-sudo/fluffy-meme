# Application to a real IS coding table

Plan: `PLAN.md`. Needs `table.xlsx` from https://zenodo.org/records/21535693 (CC BY 4.0, Bartosiak and Piccoli); it is not copied here.

```bash
python fetch.py                         # writes records.json from OpenAlex
python check.py                         # tests the generator
python app.py run raw.jsonl 3.6 test1 ... test10 real1 real2 real3
python app.py score raw.jsonl scores.jsonl
python analyze.py scores.jsonl
python natural_c.py raw.jsonl
```

## Results

- `scores.jsonl`, `results.txt`: main run, 52 jobs, no failed calls, 1.77 USD (calibration 0.14 USD).
- `results_first_scoring.txt`: the same run before a correction. Two logs named the field `id` instead of `unit`, and the scorer had read them as empty.
- `results_natural_c.txt`: exploratory; how the logs treat the seven references that differ from the public record. `natural_c.py` groups them by hand.
- Two references were matched to a wrong or changed public record (another first author, another title). Flags on them are not irregularities of the table.
- The line "natural C missed of 12" counts 12 runs per reference.
