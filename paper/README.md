# Coupled capability growth and the cross-capability coupling matrix (working draft)

- `paper.md` — manuscript source (Markdown + LaTeX math); `paper.tex` — pandoc LaTeX export; `site/` — HTML build.
- `code/run_all.sh` — reproduces every number and figure (downloads Epoch AI Benchmarking Hub data, CC BY 4.0).
- `data/` — derived outputs (latent capabilities, frontier series, estimates, Monte Carlo results). Raw data is not committed.

Rebuild HTML: `pandoc paper.md -s --mathjax=https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-mml-chtml.js -o site/index.html`, then delete the polyfill.io script tag pandoc adds, and copy `figs/` into `site/`.
