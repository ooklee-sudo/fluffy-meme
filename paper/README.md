# Coupled capability growth and the cross-capability coupling matrix (working draft)

- `paper.md` — manuscript source (Markdown + LaTeX math); `paper.tex` — pandoc LaTeX export; `site/` — HTML build.
- `code/run_all.sh` — reproduces every number and figure (downloads Epoch AI Benchmarking Hub data, CC BY 4.0).
- `data/` — derived outputs (latent capabilities, frontier series, estimates, Monte Carlo results). Raw data is not committed.

Rebuild HTML: `pandoc paper.md -s --mathjax -o site/index.html` (copy `figs/` into `site/`).
