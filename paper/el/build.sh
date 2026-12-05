#!/usr/bin/env bash
# Build the Economics Letters submission (letter and proofs supplement) as PDF and DOCX.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out
for f in letter online_appendix; do
  sed 's#^\\newpage$#<div class="pagebreak"></div>#' $f.md > out/$f.tmp.md
  pandoc out/$f.tmp.md -s --resource-path=. --mathjax=https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-mml-chtml.js \
    --css=../../isr/print.css -o out/$f.html
  sed -i 's#src="figs/#src="../figs/#g' out/$f.html
  python3 -c "import re,sys;p=sys.argv[1];s=open(p).read();s=re.sub(r'<script[^>]*polyfill[^>]*></script>\s*','',s);open(p,'w').write(s)" out/$f.html
  sed '/^\\newpage$/d' $f.md > out/$f.docx.md
  pandoc out/$f.docx.md --resource-path=. -o out/$f.docx
  rm out/$f.tmp.md out/$f.docx.md
done
python3 ../isr/keep_tables.py out/letter.html out/online_appendix.html
python3 ../isr/docx_format.py out/letter.docx out/online_appendix.docx
OUTDIR=out node ../isr/pdf.js letter online_appendix
python3 make_tex.py   # LaTeX (elsarticle) version in tex/
