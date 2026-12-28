# Application to a real IS coding table

Plan: `PLAN.md`. Needs `table.xlsx` from https://zenodo.org/records/21535693 (CC BY 4.0, Bartosiak and Piccoli); it is not copied here.

```bash
python fetch.py                         # writes records.json from OpenAlex
python check.py                         # tests the generator
python app.py run raw.jsonl 3.6 test1 ... test10 real1 real2 real3
python app.py score raw.jsonl scores.jsonl
python analyze.py scores.jsonl
```
