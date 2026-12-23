# Replication files

Python 3 with numpy, scipy and matplotlib.

| File | Reproduces |
|---|---|
| `grid_monopoly.py` | Table 4, Tables D.1 and D.2 (output in `results/grid_F1.*`) |
| `make_figures.py` | Figures 2 to 5 |
| `surplus_count.py 0..5` | Counts of falling mean surplus (Section 7.6), one value distribution per run |
| `open_weights_check.py` | Section 7.7 |
| `compounding_check.py 0..5` | Section 7.8 and Table F.1 (output in `results/compounding_*.json`) |
| `outside_option_check.py` | Appendix G |
| `release_gaps.py`, `release_dates_approx.csv` | Table 2, the tests in Section 3.2, and the ratios in Section 7.1 |
| `experiments/code/policy_regions.py` | Table 3 |
| `experiments/recompute_table_c1.py` | Recovery rates and intervals in Table C.1, directly from the per-seed files |
| `experiments/code/analysis_all.py` | Table C.1 with the bound (run as `python code/analysis_all.py` inside `experiments/`) |
| `experiments/run_model_experiments.sh` | Repeats the model-pair experiments (GPU and internet needed; `requirements.txt` lists the packages) |

The folder `csv/` holds the same data as spreadsheets: per-seed results, Table C.1, release dates, Tables D.1 and D.2, and Table F.1.

Notes

- `experiments/results/` holds one JSON file per pair, task, and seed (111 files). One seed is dropped by the rule in Appendix C.
- The dates in `release_dates_approx.csv` were read off an earlier version of Figure 1 and are accurate to about one day. The original list with sources was not archived. The test of rates before and after 2025 gives p = 0.59 with these dates (0.62 in the paper); some other values differ by 0.01.
- The compute cost ratios of the calibration method come from single CPU runs and are entered as constants in `analysis_all.py`.
- Model weights, adapters, and training logs are not included.
