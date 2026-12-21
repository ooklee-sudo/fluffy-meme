# Confirmatory test of Propositions 2a and 2b (OSF registration osf.io/sf2na)

`prereg_test.py` is the single, standalone script that will be applied, without modification, to the first Anthropic Economic Index release published after the registration date. It computes outcomes and controls, matches regions to DOSE, fits the registered stacked hybrid model, tests H1–H4 and applies the decision rules.

SHA-256 of `prereg_test.py` at registration:
`3a43f7f691960eb7c0158d6b677715916cbeda75d2f82139082ae47b19d37a65`

## Inputs
| Argument | File | Source |
|---|---|---|
| `--release` | Release csv (long format: date_start, geo_id, geo_level, category_name, metric_id, value) | Anthropic Economic Index |
| `--dose` | `dose.csv` (DOSE v2) | Wenz et al. (2023), Zenodo |
| `--wb-countries` | `countries.json` | `https://api.worldbank.org/v2/country?format=json&per_page=400` |
| `--wb-gni` | `gni.json` | `https://api.worldbank.org/v2/country/all/indicator/NY.GNP.PCAP.CD?format=json&per_page=20000&date=2015:2030` |
| `--restrict-countries` | list of ISO3 codes | Validation only; not used in the confirmatory test |

## Run
```
python prereg_test.py --release RELEASE.csv --dose dose.csv \
    --wb-countries countries.json --wb-gni gni.json --out results/
```
Output: `results/prereg_results.txt` (summary and verdicts) and `results/prereg_results.json` (all estimates).

Tested with Python 3.13, pandas 3.0.5, numpy 2.5.3, statsmodels 0.15.0, scipy 1.18.1 and pycountry 26.2.16.

## Validation on data available before registration
These runs use the release of 26 June 2026, the data from which the hypotheses were derived. They check that the code works; they are not confirmatory.

1. **Reproduction of the paper** (`validation/may2026_paper_sample.txt`). With the country sample restricted to the 93 countries used in the paper, May 2026, the script reproduces Table E5 of the manuscript to within 0.02. The coursework difference is −4.10 (p = 0.032), against −4.08 in the paper; the within-country delegation gradient is −1.58 in both.
2. **Registered rules, May 2026 only** (`validation/may2026_registered_rules.txt`). Without the restriction, 120 countries enter. H1 is not supported in this single month (p = 0.087); H2 and H3 are supported.
3. **Registered rules, whole June 2026 release** (`validation/jun2026release_registered_rules.txt`). April and May are pooled, as the registration specifies for a multi-month release. H1–H3 are supported, and H4 is consistent with P2b.

The difference between runs 1 and 2 arises because the paper's 2026 country sample required Microsoft AI adoption data, a requirement not part of the registered rules. The 27 additional countries include Nigeria, Türkiye, Ghana and Sri Lanka.
