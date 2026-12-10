set -e
cd /tmp/claude-0/s/669816758332/scratchpad/build
D=/home/user/fluffy-meme/mksc_submission
P=$(python3 -c "import pypandoc;print(pypandoc.get_pandoc_path())")
SK=$(ls -d /root/.claude/skills/synced/*/docx)
T="Labeling AI-Generated Content When Entry Is Free: The Disclosure Paradox on Streaming Platforms"
python3 -I prep.py $D/main.tex main_w.tex main >/dev/null
python3 -I prep.py $D/online_appendix.tex oa_w.tex oa >/dev/null
$P main_w.tex -f latex -o main_raw.docx --lua-filter refs.lua --citeproc --bibliography $D/refs.bib --csl informs.csl --metadata title="$T"
$P oa_w.tex -f latex -o oa_raw.docx --lua-filter refs.lua --citeproc --bibliography $D/refs.bib --csl informs.csl --metadata title="Online Appendix to “$T”"
python3 -I style_docx.py main_raw.docx main_ms.docx 2.0 2>/dev/null
python3 -I style_docx.py oa_raw.docx oa_ms.docx 1.5 2>/dev/null
for f in main_ms oa_ms; do zip -d $f.docx '*/' >/dev/null 2>&1 || true; python3 $SK/scripts/office/soffice.py --headless --convert-to pdf $f.docx >/dev/null 2>&1; done
pdfinfo main_ms.pdf | grep Pages; pdfinfo oa_ms.pdf | grep Pages
