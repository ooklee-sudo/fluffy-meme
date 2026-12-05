#!/usr/bin/env bash
# Build the ISR submission: manuscript and online appendix as double-spaced PDF and DOCX.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out
for f in manuscript online_appendix; do
  sed 's#^\\newpage$#<div class="pagebreak"></div>#' $f.md > out/$f.tmp.md
  pandoc out/$f.tmp.md -s --mathjax=https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-mml-chtml.js \
    --css=../print.css --resource-path=. -o out/$f.html
  sed -i 's#src="figs/#src="../figs/#g' out/$f.html
  python3 -c "import re,sys;p=sys.argv[1];s=open(p).read();s=re.sub(r'<script[^>]*polyfill[^>]*></script>\s*','',s);open(p,'w').write(s)" out/$f.html
  sed '/^\\newpage$/d' $f.md > out/$f.docx.md
  pandoc out/$f.docx.md --resource-path=. -o out/$f.docx
  rm out/$f.tmp.md out/$f.docx.md
done
python3 keep_tables.py out/manuscript.html out/online_appendix.html
python3 docx_format.py out/manuscript.docx out/online_appendix.docx
node pdf.js
# submission documents (editable Word files; not anonymized)
for f in cover_letter data_provenance credit_statement; do pandoc submission/$f.md -o submission/$f.docx; done
