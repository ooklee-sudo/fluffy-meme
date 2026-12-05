"""Keep each table caption, table, and notes on one page in the print HTML."""
import re, sys
for p in sys.argv[1:]:
    s = open(p).read()
    s = re.sub(r'(<p><strong>Table [A-Z]?\d+\.</strong>.*?</p>\s*<table.*?</table>(\s*<p><em>Notes\.</em>.*?</p>)?)',
               r'<div class="tblock">\1</div>', s, flags=re.S)
    open(p, 'w').write(s)
