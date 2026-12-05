#!/usr/bin/env bash
# Build site/index.html from paper.md (MathJax from cdnjs, custom styles from site_head.html).
set -euo pipefail
cd "$(dirname "$0")"
pandoc paper.md -s --mathjax=https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-mml-chtml.js \
  --include-in-header=site_head.html -o site/index.html
python3 - <<'PY'
import re
p = "site/index.html"; s = open(p).read()
s = re.sub(r'<script[^>]*polyfill[^>]*></script>\s*', '', s)   # pandoc adds an external polyfill script
open(p, "w").write(s)
PY
pandoc paper.md -s -o paper.tex
mkdir -p site/figs && cp figs/*.png site/figs/
