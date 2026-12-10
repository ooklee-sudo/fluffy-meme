"""Turn the LaTeX manuscript into a LaTeX dialect that pandoc converts cleanly to
Word: literal section/table/proposition/equation numbers, resolved cross-refs."""
import re, sys

src, dst, mode = sys.argv[1], sys.argv[2], sys.argv[3]  # mode: main | oa
t = open(src, encoding='utf-8').read()
t = t.split(r'\begin{document}', 1)[1].split(r'\end{document}', 1)[0]
t = re.sub(r'(?m)^\s*%.*$', '', t)

labels = {}
sec = sub = tab = prop = lem = ass = eq = 0
in_app = False
app_letter = 'A'
pat = re.compile(r'\\appendix|\\section\*?\{([^}]*)\}|\\subsection\{([^}]*)\}|'
                 r'\\begin\{equation\}|\\caption\{|\\begin\{(proposition|lemma|assumption)\}(\[[^\]]*\])?|\\label\{([^}]*)\}')
out = []; pos = 0; last = None
for m in pat.finditer(t):
    out.append(t[pos:m.start()]); pos = m.end(); s = m.group(0)
    if s == r'\appendix':
        in_app = True; eq_app = 0; continue
    if m.group(1) is not None:
        title = m.group(1)
        if mode == 'oa':
            sec += 1; sub = 0; last = f'OA.{sec}'
            out.append(rf'\section*{{OA.{sec}. {title}}}')
        elif in_app:
            last = app_letter
            out.append(rf'\section*{{Appendix {app_letter}. {title}}}')
        else:
            sec += 1; sub = 0; last = str(sec)
            out.append(rf'\section*{{{sec}. {title}}}')
        continue
    if m.group(2) is not None:
        sub += 1; last = f'{sec}.{sub}'
        out.append(rf'\subsection*{{{sec}.{sub}. {m.group(2)}}}'); continue
    if s == r'\begin{equation}':
        if mode == 'oa': eq += 1; last = f'OA{eq}'
        elif in_app: eq_app += 1; last = f'{app_letter}{eq_app}'
        else: eq += 1; last = str(eq)
        out.append(f'@@EQ{last}@@'); continue
    if s == r'\caption{':
        tab += 1; last = str(tab)
        out.append(rf'\caption{{Table {tab}. '); continue
    if m.group(3):
        kind = m.group(3); name = (m.group(4) or '')[1:-1]
        if kind == 'proposition':
            prop += 1; num = f'OA{prop}' if mode == 'oa' else str(prop); lab = 'Proposition'
        elif kind == 'lemma':
            lem += 1; num = str(lem); lab = 'Lemma'
        else:
            ass += 1; num = str(ass); lab = 'Assumption'
        last = num
        head = rf'\textbf{{{lab} {num}}}' + (rf' \textbf{{({name}).}}' if name else '.')
        out.append('\n\n' + head + ' '); continue
    if m.group(5):
        labels[m.group(5)] = last; continue
out.append(t[pos:]); t = ''.join(out)

# equations: '@@EQn@@ body \end{equation}' -> display math with a right-hand tag
def eqrep(m):
    return '\n\n$$' + m.group(2).strip() + '$$@@TAG' + m.group(1) + '@@\n\n'
t = re.sub(r'@@EQ([A-Z]*\d+)@@(.*?)\\end\{equation\}', eqrep, t, flags=re.S)
t = re.sub(r'\\end\{(proposition|lemma|assumption)\}', '\n\n', t)

# cross-references
def ref(m):
    k = m.group(2)
    v = labels.get(k)
    if v is None:
        sys.exit(f'unresolved ref {k}')
    return f'({v})' if m.group(1) == 'eqref' else v
t = re.sub(r'\\(eqref|ref)\{([^}]*)\}', ref, t)

# table notes: move parbox notes out of the float so pandoc keeps them
def tabfix(m):
    body = m.group(0)
    notes = re.findall(r'\\parbox\{[^}]*\}\{\\footnotesize\s*(.*?)\}\s*\n', body, flags=re.S)
    body = re.sub(r'\\smallskip\s*\\parbox\{[^}]*\}\{\\footnotesize.*?\}\s*\n', '\n', body, flags=re.S)
    return body + ''.join('\n\n' + n.strip() + '\n\n' for n in notes)
t = re.sub(r'\\begin\{table\}.*?\\end\{table\}', tabfix, t, flags=re.S)

# merge two-line table headers into one row
def hdrfix(m):
    body = m.group(0)
    if r'\midrule' not in body: return body
    head, rest = body.split(r'\midrule', 1)
    pre, rows = head.split(r'\toprule', 1)
    rows = re.sub(r'\\cmidrule\([^)]*\)\{[^}]*\}', '', rows)
    rws = [r.strip() for r in rows.split(r'\\') if r.strip()]
    if len(rws) < 2: return body
    def cells(r):
        out = []
        for c in r.split('&'):
            mm = re.match(r'\s*\\multicolumn\{(\d+)\}\{[^}]*\}\{(.*)\}\s*$', c, flags=re.S)
            if mm: out += [mm.group(2)] + [''] * (int(mm.group(1)) - 1)
            else: out.append(c.strip())
        return out
    cs = [cells(r) for r in rws]
    merged = [' '.join(x for x in col if x) for col in zip(*cs)]
    return pre + r'\toprule' + '\n' + ' & '.join(merged) + r' \\' + '\n' + r'\midrule' + rest
t = re.sub(r'\\begin\{tabular\}.*?\\end\{tabular\}', hdrfix, t, flags=re.S)
t = re.sub(r'\\paragraph\{([^}]*)\}', r'\\textbf{\1}', t)
t = re.sub(r'\\(newpage|thispagestyle\{[^}]*\}|setcounter\{[^}]*\}\{[^}]*\}|maketitle|small|medskip|smallskip|hfill)\b', '', t)
t = t.replace(r'\bibliographystyle{plainnat}', '').replace(r'\bibliography{refs}', '\n\nREFSHERE\n\n')

pre = (r'\newcommand{\e}{\mathrm{e}}' '\n')
open(dst, 'w', encoding='utf-8').write(pre + r'\begin{document}' + t + r'\end{document}')
print('labels:', labels)
