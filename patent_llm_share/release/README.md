# Generation record and results

| File | Content |
| --- | --- |
| `manifest.jsonl.gz` | Every generated text used in the paper (10,451 rows): source publication number, model, prompt type, full prompt, output, settings, tokens, cost, time |
| `sources.jsonl.gz` | The 1,000 human source passages, from published U.S. applications |
| `unused.jsonl.gz` | Generated texts that are not used: two models with too few texts, texts discarded in tests, and polished texts of Mistral 7B, which often shortened the passage |
| `results/` | Result tables of the paper (200 bootstrap replications; 100 for `supplement.csv`; 40 for `robustness.csv`) |

To rerun the analysis, download and parse the weekly files (see the main README), then:

```bash
gunzip -c release/manifest.jsonl.gz > data/manifest.jsonl
gunzip -c release/sources.jsonl.gz > data/sources.jsonl
python analyze.py --reps 200 --robust-reps 40
python supplement.py --reps 100
```

`source` is a U.S. publication number. The generated texts are test material for a study of group
averages. They are not descriptions of real inventions and say nothing about how the source
applications were written.
