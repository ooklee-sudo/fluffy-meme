import copy, re, sys
sys.path.insert(0, '/tmp/claude-0/s/908086157261/scratchpad')
import docx
from docx.enum.text import WD_COLOR_INDEX
from content import R, INTRO_EXTRA

UP = '/root/.claude/uploads/d3b7af88-0be5-584d-bc1f-5768daecc83c/'
OUT = '/home/user/fluffy-meme/poisson-sns-revision/'
TITLE = 'Event-Driven LLM-Agent Simulation for Pre-Testing Social Media Seeding Strategies'
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

# ---------------- Response to reviewers ----------------
d = docx.Document(UP + '59e2ed70-__IEEE-Access-Response-to-Reviewers-template-6.26.23.docx')
P = d.paragraphs

def set_text(p, text, bold_prefix=None):
    """Clear runs of p (keeping the first run's formatting) and write text; [[..]] highlighted."""
    proto = copy.deepcopy(p.runs[0]._r) if p.runs else None
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    def add(t, bold=False, hl=False):
        if proto is not None:
            r_el = copy.deepcopy(proto); p._p.append(r_el)
            run = docx.text.run.Run(r_el, p); run.text = t
        else:
            run = p.add_run(t)
        run.bold = bold
        if hl: run.font.highlight_color = WD_COLOR_INDEX.YELLOW
    if bold_prefix: add(bold_prefix, bold=True)
    for part in re.split(r'(\[\[.*?\]\])', text):
        if part: add(part, hl=part.startswith('[['))

set_text(P[0], ' Access-2026-55269', bold_prefix='Original Manuscript ID:')
set_text(P[1], f' “{TITLE}”', bold_prefix='Original Article Title:')
set_text(P[15], 'Ook Lee')
# summary of changes after the uploading paragraph (P[11]); use empty P[12]
set_text(P[12], ' ' + INTRO_EXTRA[0][len('Summary of major changes.'):], bold_prefix='Summary of major changes.')

blk = [copy.deepcopy(P[i]._p) for i in (30, 31, 32, 33, 34)]
for p in list(d.paragraphs)[18:]:
    p._p.getparent().remove(p._p)

body = d.element.body
sectPr = body.find(W + 'sectPr')
for (rv, n, concern, resp, act) in R:
    els = [copy.deepcopy(e) for e in blk]
    for e in els:
        sectPr.addprevious(e)
    ps = [docx.text.paragraph.Paragraph(e, d._body) for e in els]
    label = f'Reviewer#{rv}, Concern # {n}: ' if not (rv == 2 and n == 8) else 'Reviewer#2, Additional comment (references): '
    set_text(ps[0], concern, bold_prefix=label)
    set_text(ps[1], ' ' + resp, bold_prefix='Author response:')
    set_text(ps[2], ' ' + act, bold_prefix='Author action:')
d.save(OUT + 'Response_to_Reviewers_DRAFT.docx')

# ---------------- Manuscript: safe editorial fixes, yellow highlighted ----------------
m = docx.Document(UP + '1b8260d3-Poisson-SNS_IEEE_Access_manuscript_2_1.docx')
MP = m.paragraphs

def hl_replace(p, old, new):
    """Replace `old` (inside one run) with `new`, highlighting the new text."""
    for r in p.runs:
        if old in r.text:
            before, after = r.text.split(old, 1)
            r.text = before
            nr = copy.deepcopy(r._r); r._r.addnext(nr)
            nrun = docx.text.run.Run(nr, p); nrun.text = new
            nrun.font.highlight_color = WD_COLOR_INDEX.YELLOW
            ar = copy.deepcopy(r._r); nr.addnext(ar)
            arun = docx.text.run.Run(ar, p); arun.text = after
            arun.font.highlight_color = None
            return True
    raise SystemExit(f'not found: {old!r} in {p.text[:60]!r}')

def find(prefix):
    hits = [p for p in MP if p.text.startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits)); return hits[0]

def drop_math(p, texts):
    M = '{http://schemas.openxmlformats.org/officeDocument/2006/math}'
    for om in list(p._p.findall(M + 'oMath')):
        t = ''.join(x.text or '' for x in om.iter(M + 't'))
        if t in texts:
            p._p.remove(om); texts.remove(t)
    assert not texts, texts

# R3.1 SNS
rs = MP[6].runs
k = [j for j, r in enumerate(rs) if r.text == 'Poisson-SNS,'][0]
assert rs[k+2].text == 'a' and rs[k+4].text == 'simulator'
hl_replace(MP[6], 'simulator', 'social networking service (SNS) simulator') if False else None
rs[k+4].text = 'social networking service (SNS) simulator'
rs[k+4].font.highlight_color = WD_COLOR_INDEX.YELLOW
hl_replace(find('We address this by treating'), 'We build Poisson-SNS, a simulator', 'We build Poisson-SNS, an SNS (social networking service) simulator')
# R3.4 + R1.8 stray equation fragments
p84 = find('Study 1 compared the schedulers with references')
drop_math(p84, ['κ', 'Smax', 'pview'])
hl_replace(p84, 'which is an assumption about where most of their users are.', 'on the assumption that most of their users are in North America.')
p90 = find('Table VI, Table VII, and Fig. 4 show')
drop_math(p90, ['Smax', 'pview'])
# R3.2 table references
hl_replace(find('Concentrating the campaign on three influencers'), 'Concentrating the campaign on three influencers produced', 'Table III summarizes the outcomes. Concentrating the campaign on three influencers produced')
hl_replace(find('The substantive conclusions were the same under all three oracles'), 'The substantive conclusions were the same under all three oracles', 'Table IV shows that the substantive conclusions were the same under all three oracles')
hl_replace(find('On the preferential-attachment and community networks'), 'On the preferential-attachment and community networks', 'Table V reports the results. On the preferential-attachment and community networks')
# single author
hl_replace(find('Use of generative AI'), 'The authors reviewed and edited all content and take full', 'The author reviewed and edited all content and takes full')
m.save(OUT + 'Poisson-SNS_manuscript_rev1_editorial_HIGHLIGHTED.docx')
print('ok')
