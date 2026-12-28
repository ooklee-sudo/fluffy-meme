# Marker-word analysis for "AI as an academic agent"

Estimates how far LLM-associated style words rose in the abstracts of 11 IS journals after 2022.

```bash
curl -O https://raw.githubusercontent.com/berenslab/llm-excess-vocab/main/results/excess_words.csv
python fetch_abstracts.py    # OpenAlex, one query per journal and year -> abstracts.json
python marker_analysis.py    # prints every number used in the paper
```

- Word list: the "style" words of Kobak et al. (2025, Science Advances), downloaded, not copied here.
- Words are kept if they were rare in the IS abstracts of 2012-2017, so selection does not use the baseline (2018-2022) or later years.
- `results.txt` is the output from data retrieved on 27 December 2026. OpenAlex changes, so a new run can differ slightly.
- OpenAlex holds few abstracts for the four Elsevier journals (DSS, I&M, I&O, JSIS). Results for those are weak.
- The gap is a shift in vocabulary, not a count of papers written with AI.

The study uses no human participants. The sheets in `pilot/` were made for an earlier plan with human raters and are not used.

Elsevier supplement (Section 4.2, Online Appendix E): `elsevier_supplement.py fetch`, then `elsevier_supplement.py analyze` -> `results_elsevier.txt`.
Misses by model and error type (Section 6.1, Table 6; exploratory): `agent_pilot/variation.py main_results_round3.jsonl` -> `results_variation.txt`.
`submission/` holds the anonymized manuscript and the online appendix.
