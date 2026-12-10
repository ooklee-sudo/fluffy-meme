"""Build the revised manuscript (IEEE Access Word template) from manuscript.md and the result files.

The original submission (template_original.docx) supplies the styles, front matter, section layout, the
architecture figure, the references and the biography. The body is rebuilt from manuscript.md: pandoc converts
text and LaTeX math (to native Word equations); tables and figures are generated from ../code/results.
Text in [[...]] is highlighted in yellow.

usage: python3 build_ms.py   -> Poisson-SNS_manuscript_revised.docx
"""
import copy, json, os, re, subprocess, sys, tempfile
import docx
from docx.shared import Pt, Inches
from docx.enum.text import WD_COLOR_INDEX, WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, '..', 'code', 'results')
FIG = os.path.join(RES, 'figures')
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
M = '{http://schemas.openxmlformats.org/officeDocument/2006/math}'
ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI']


def J(name):
    p = os.path.join(RES, name)
    return json.load(open(p)) if os.path.exists(p) else None


S = J('seeding_summary.json') or {}
T = J('timing.json')
LLM = J('llm_reliability.json')
PEND = '[[pending]]'


# ------------------------------------------------------------------ number formatting
def f(x, d=2):
    if x is None or (isinstance(x, float) and x != x):
        return '–'
    return f'{x:.{d}f}'.replace('-', '−')


def sg(x, d=1):
    if x is None or (isinstance(x, float) and x != x):
        return '–'
    return f'{x:+.{d}f}'.replace('-', '−')


def ci(c, d=1):
    return '[' + ', '.join(f(v, d) for v in c) + ']'


def g(dct, *keys):
    for k in keys:
        if dct is None or k not in dct:
            return None
        dct = dct[k]
    return dct


# ------------------------------------------------------------------ tables (title, header, rows, note)
def tables():
    out = {}
    out['personas'] = ('PERSONA PARAMETERS',
        ['Persona', 'Share', 'Base rate *λ*^{0} (1/h)', 'Gain *g*', 'Peak hour', 'P(post / comment / repost / like)'],
        [['Early adopter', '15%', '0.45', '1.3', '22', '.30 / .20 / .25 / .25'],
         ['Cynic', '15%', '0.30', '0.8', '23', '.20 / .45 / .05 / .30'],
         ['Trend follower', '25%', '0.40', '1.2', '21', '.15 / .15 / .40 / .30'],
         ['Lurker', '30%', '0.12', '0.6', '21', '.05 / .10 / .10 / .75'],
         ['News junkie', '15%', '0.70', '1.0', '20', '.40 / .20 / .20 / .20']],
        'Note. When an agent selects an action that requires a feed item and none is eligible, it posts instead.')
    out['surrogate'] = ('TERMS AND COEFFICIENTS OF THE SURROGATE ORACLE',
        ['Term', 'Definition', 'Coefficient'],
        [['Intercept', '–', '*b*_{0} = −2.87'],
         ['Leisure *L*(*t*)', '0.2 (0–6 h), 0.5 (6–12 h), 0.6 (12–18 h), 1.0 (18–24 h)', '*b*_{L} = 1.6'],
         ['Feed volume', 'min(*n*, 3)/3; *n* = relevant items in the feed during the past hour', '*b*_{V} = 0.9'],
         ['Relevance *ρ*', '0.25, 0.50, 0.75 (low, medium, high); 0.50 for feedback', '*b*_{R} = 1.4'],
         ['Notification *N*', '1 if the stimulus is a notification, else 0', '*b*_{N} = 1.1'],
         ['Emotion *s*(*e*)', '0.9 excited, 0.6 angry, 0.8 happy, 0 indifferent', '*b*_{E} = 0.8']],
        'Note. I = 5σ(·), Eq. (3). b0 was set so that a 24-h, 800-agent run produced about 14,830 events (likes included). The simplified version used in Study 3 evaluates (3) at 3, 9, 15 and 21 h, at the feed-volume and relevance category of the state, and with ρ = 0.25 when no relevant item is present.')
    # ---- Study 1
    order = [('IPP (proposed)', 'IPP (proposed)'), ('HPP', 'HPP'), ('Polling', 'Polling'), ('HPP (rate-matched)', 'HPP, rate-matched'),
             ('Polling (rate-matched)', 'Polling, rate-matched'), ('IPP, circadian only (no stimuli)', 'IPP, no stimuli'),
             ('IPP, flat baseline + stimuli', 'IPP, flat baseline')]
    net = 'N = 2,000, m = 3'
    if T and net in T:
        rows = [[lab, f(T[net][k]['posting_events'] / 1000, 1), f(T[net][k]['r_ref']), f(T[net][k]['ks_ref']), f(T[net][k]['median_delay']),
                 f(100 * T[net][k]['within5'], 1), f(T[net][k]['vmr_detrended'], 1)] for k, lab in order]
        rows.append(['Reference (assumed)', '–', '–', '–', f(T['reference']['delay_median']), f(100 * T['reference']['delay_within5'], 1), '–'])
    else:
        rows = [[lab, PEND, '', '', '', '', ''] for _, lab in order]
    out['study1'] = ('SCHEDULER COMPARISON AGAINST THE ASSUMED REFERENCES (STUDY 1)',
        ['Scheduler', 'Posting events (k)', 'Profile *r*', 'Delay *D*', 'Median delay (h)', '≤ 5 min (%)', 'VMR'],
        rows, 'Note. Means over five 72-h replications, N = 2,000, m = 3. r: Pearson correlation of the hour-of-day profile with the reference; D: Kolmogorov–Smirnov statistic of reply delays against the reference; VMR: variance-to-mean ratio of hourly counts after removing the run\'s mean daily profile. Rate-matched baselines fire at each agent\'s realized IPP rate.')
    # ---- Study 2
    rows = []
    for k, lab in (('IPP', 'IPP (proposed)'), ('HPP', 'HPP'), ('Polling', 'Polling'), ('HPP (rate-matched)', 'HPP, rate-matched'), ('Polling (rate-matched)', 'Polling, rate-matched')):
        o = g(S, 'study2', k)
        if o:
            rows.append([lab, f(o['conc']['adopters']['mean'], 1), f(o['dist']['adopters']['mean'], 1), f"{sg(o['diff']['adopters']['mean'])} {ci(o['diff']['adopters']['ci'])}",
                         f"{f(o['conc']['t50']['mean'])} / {f(o['dist']['t50']['mean'])}", f"{sg(o['diff']['t50']['mean'], 2)} {ci(o['diff']['t50']['ci'], 2)}"])
    r3 = [g(S, 'study2', k, 'rand3', 'adopters', 'mean') for k in ('IPP', 'HPP', 'Polling')]
    out['study2'] = ('SEEDING OUTCOMES UNDER EACH SCHEDULER (STUDY 2)',
        ['Scheduler', 'Conc. adopters', 'Dist. adopters', 'Difference [95% CI]', '*t*_{50} conc. / dist. (h)', '*t*_{50} difference [95% CI]'],
        rows, 'Note. Means over 40 paired replications (N = 2,000, m = 3). Differences are concentrated minus distributed; all Wilcoxon p < .001. The random-three control produced at most %s adopters on average under any scheduler, and the no-seed condition produced none.' % f(max(x for x in r3 if x is not None), 1) if any(r3) else '')
    o = g(S, 'study2', 'IPP')
    if o:
        rows = []
        for rule, lab in (('conc', 'Concentrated'), ('dist', 'Distributed, link-matched'), ('dist_unique', 'Distributed, audience-matched'), ('rand3', 'Random three')):
            r = o[rule]
            rows.append([lab, f(r['n_seeds']['mean'], 0), f(r['seed_links']['mean'], 0), f(r['seed_audience']['mean'], 0), f(r['adopters']['mean'], 1), f(100 * r['adoption_rate']['mean'], 1)])
        out['accounting'] = ('SEED ACCOUNTING AND AUDIENCE OVERLAP (IPP)',
            ['Condition', 'Seeds', 'Follower links', 'Unique audience', 'Adopters', 'Adoption rate (%)'], rows,
            'Note. Adopters exclude seed accounts; the adoption rate is adopters divided by the number of non-seed agents. Seeds that later reshared campaign content (%s concentrated, %s distributed on average) are not counted as adopters.' % (f(o['conc']['seed_adopters']['mean'], 1), f(o['dist']['seed_adopters']['mean'], 1)))
        rows = []
        for rule, lab in (('conc', 'Concentrated'), ('dist', 'Distributed')):
            for m, ml, d in (('adopters', 'Adopters', 1), ('t10', '*t*_{10} (h)', 2), ('t50', '*t*_{50} (h)', 2)):
                x = o[rule][m]
                rows.append([f'{lab}: {ml}', f(x['mean'], d), f(x['sd'], d), f(x['median'], d), f'{f(x["q1"], d)}–{f(x["q3"], d)}', f'{f(x["min"], d)}–{f(x["max"], d)}'])
        out['fig3stats'] = ('DISTRIBUTION OF SEEDING OUTCOMES ACROSS 40 REPLICATIONS (IPP)',
            ['Condition: outcome', 'Mean', 'SD', 'Median', 'IQR', 'Range'], rows,
            'Note. Statistics of the replications shown in Fig. 3. No concentrated replication fell below the distributed mean; paired effect size d_z = %s.' % f(o['diff']['adopters']['d_z']))
    # ---- LLM descriptive
    if LLM:
        rows = []
        names = {'period': 'Period', 'persona': 'Persona', 'emotion': 'Emotion', 'feed_items': 'Relevant items', 'relevance': 'Relevance', 'notification': 'Notification'}
        for var in ('persona', 'period', 'emotion', 'feed_items', 'relevance', 'notification'):
            for lab, x in LLM['descriptive'][var].items():
                rows.append([f'{names[var]}: {lab}', str(x['n']), f"{f(x['llm'])} ({f(x['llm_sd'])})", f(x['surrogate'])])
        ov = LLM['descriptive']['overall']
        rows.append(['All states', '1600', f"{f(ov['llm_mean'])} ({f(ov['llm_sd'])})", f(ov['surrogate_mean'])])
        out['llmdesc'] = ('LLM RATINGS BY STATE VARIABLE (PRIMARY TABLE)', ['Variable: level', 'States', 'LLM mean (SD)', 'Surrogate mean'], rows,
                          'Note. Primary table: Claude Sonnet 5.5, first of five runs. Relevance levels are averaged over states with at least one relevant item. The surrogate column is the simplified surrogate on the same states.')
    # ---- oracle comparison
    rows = []
    allo = []
    if g(S, 'study2', 'IPP'):
        allo.append(('Surrogate, full states', S['study2']['IPP']))
    for k, o in (S.get('oracle') or {}).items():
        allo.append(('Surrogate, simplified states', o))
    lab_map = {'claude-sonnet-5.5_r%d' % i: f'Sonnet 5.5, run {i + 1}' for i in range(5)}
    lab_map.update({'gemini-3.5-flash_r0': 'Gemini 3.5 Flash', 'gpt-5.6-terra_r0': 'GPT-5.6 Terra'})
    for k, o in sorted((S.get('oracle_llm') or {}).items()):
        allo.append((lab_map.get(k, k), o))
    for lab, o in allo:
        rows.append([lab, f(o['conc']['adopters']['mean'], 1), f(o['dist']['adopters']['mean'], 1), f"{sg(o['diff']['adopters']['mean'])} {ci(o['diff']['adopters']['ci'])}",
                     f"{sg(o['diff']['t50']['mean'], 2)} {ci(o['diff']['t50']['ci'], 2)}"])
    if not S.get('oracle_llm'):
        rows.append(['LLM tables (7)', PEND, '', '', ''])
    out['oracle'] = ('SEEDING COMPARISON UNDER EACH INTENSITY ORACLE (STUDY 3)',
        ['Oracle', 'Conc. adopters', 'Dist. adopters', 'Difference [95% CI]', '*t*_{50} difference (h) [95% CI]'], rows,
        'Note. 40 paired replications per oracle, IPP scheduler, N = 2,000, m = 3. Differences are concentrated minus distributed.')
    # ---- sensitivity
    rows = []
    sens = S.get('sensitivity') or {}
    sorder = ['Base case', 'kappa = 0.12', 'kappa = 0.20', 'S_max = 2', 'S_max = 4', 'p_view = 0.4', 'p_view = 0.6', 'Random network', 'Community network', 'N = 800, m = 5']
    pretty = {'kappa = 0.12': '*κ* = 0.12', 'kappa = 0.20': '*κ* = 0.20', 'S_max = 2': '*S*_{max} = 2', 'S_max = 4': '*S*_{max} = 4',
              'p_view = 0.4': '*p*_{view} = 0.4', 'p_view = 0.6': '*p*_{view} = 0.6', 'N = 800, m = 5': '*N* = 800, *m* = 5'}
    for k in sorder:
        o = sens.get(k)
        if not o or not o.get('diff'):
            rows.append([pretty.get(k, k), PEND, '', '', '', ''])
            continue
        a, t = o['diff']['adopters'], o['diff']['t50']
        rows.append([pretty.get(k, k), f"{f(o['conc']['adopters']['mean'], 0)} / {f(o['dist']['adopters']['mean'], 0)}",
                     f"{sg(a['mean'], 0)} {ci(a.get('ci_simultaneous', a['ci']), 0)}", a.get('verdict', '–')[:3].capitalize() + '.' if a.get('verdict') else '–',
                     f"{sg(t['mean'], 2)} {ci(t.get('ci_simultaneous', t['ci']), 2)}", t.get('verdict', '–')[:3].capitalize() + '.' if t.get('verdict') else '–'])
    out['sensitivity'] = ('ONE-AT-A-TIME SENSITIVITY OF THE SEEDING COMPARISON (40 PAIRED REPLICATIONS EACH)',
        ['Configuration', 'Adopters conc. / dist.', 'Adopter diff. [simult. CI]', 'Verdict', '*t*_{50} diff. (h) [simult. CI]', 'Verdict'], rows,
        'Note. Base case as in Table IV. Intervals are simultaneous 95% BCa intervals over the configurations; Sup. = interval excludes zero (supported), Dir. = same sign but interval includes zero (directional). Holm-adjusted Wilcoxon p-values are given in the supplementary results.')
    # ---- extensions
    rows = []
    ex = S.get('extensions') or {}
    for k, lab in (('Markov emotion, persistence 0.8/h', 'Persistent emotion (0.8 per h)'), ('Markov emotion, persistence 0.95/h', 'Persistent emotion (0.95 per h)'),
                   ('Fast + slow stimulus kernel', 'Fast + slow stimulus')):
        o = ex.get(k)
        if not o or not o.get('diff'):
            rows.append([lab, PEND, '', '']); continue
        rows.append([lab, f"{f(o['conc']['adopters']['mean'], 0)} ({f(o['conc']['adopters']['sd'], 0)}) / {f(o['dist']['adopters']['mean'], 0)} ({f(o['dist']['adopters']['sd'], 0)})",
                     f"{sg(o['diff']['adopters']['mean'])} {ci(o['diff']['adopters']['ci'])}", f"{sg(o['diff']['t50']['mean'], 2)} {ci(o['diff']['t50']['ci'], 2)}"])
    out['extensions'] = ('SEEDING COMPARISON WITH PERSISTENT EMOTIONS AND A FAST STIMULUS COMPONENT',
        ['Variant', 'Adopters (SD) conc. / dist.', 'Difference [95% CI]', '*t*_{50} difference (h) [95% CI]'], rows,
        'Note. 40 paired replications each, IPP scheduler, N = 2,000, m = 3.')
    # ---- Study 4
    if T and net in T:
        rows = []
        for lab, o in T['real'].items():
            rows.append([lab, f"{o['n'] / 1000:,.0f} k", f(o['amp']), f(o['ptr'], 1), f(o['median_delay']), f(100 * o['within5'], 1)])
        for k, lab in order[:5]:
            o = T[net][k]
            rows.append([lab + ' (sim.)', f"{o['posting_events'] / 1000:.1f} k", f(o['amp']), f(o['ptr'], 1), f(o['median_delay']), f(100 * o['within5'], 1)])
        out['public'] = ('ACTIVITY STATISTICS OF PUBLIC PLATFORM DATA AND SIMULATED SCHEDULERS (STUDY 4)',
            ['Source', 'Posting events', 'Diurnal amplitude', 'Busiest / quietest', 'Median delay (h)', '≤ 5 min (%)'], rows,
            'Note. Bluesky in UTC; Stack Exchange (SE) sites converted to US Eastern time; simulations on one local clock (N = 2,000, m = 3; per run, means over five 72-h runs). Diurnal amplitude: twice the modulus of the first Fourier harmonic of the hourly profile divided by its mean. Delays truncated at 48 h.')
        rows = []
        short = {'Bluesky (UTC)': 'Bluesky', 'Money.SE (US Eastern)': 'Money.SE', 'Law.SE (US Eastern)': 'Law.SE', 'Workplace.SE (US Eastern)': 'Workplace.SE'}
        for lab in T['real']:
            rows.append([short[lab]] + [f(T[net][k][lab]['r_star']) for k in ('IPP (proposed)', 'HPP (rate-matched)', 'Polling (rate-matched)')]
                        + [f(T[net][k][lab]['ks']) for k in ('IPP (proposed)', 'HPP (rate-matched)', 'Polling (rate-matched)')])
        out['publicsim'] = ('SIMILARITY OF THE SIMULATED SCHEDULERS TO PUBLIC DATA (STUDY 4)',
            ['Source', '*r** IPP', '*r** HPP', '*r** Poll.', '*D* IPP', '*D* HPP', '*D* Poll.'], rows,
            'Note. HPP and polling are rate-matched. r*: largest Pearson correlation between hourly profiles over circular shifts; D: Kolmogorov–Smirnov statistic between reply-delay distributions truncated at 48 h. Larger r* and smaller D indicate closer agreement.')
    else:
        out['public'] = ('ACTIVITY STATISTICS OF PUBLIC PLATFORM DATA AND SIMULATED SCHEDULERS (STUDY 4)',
                         ['Source', 'Posting events', 'Diurnal amplitude', 'Busiest / quietest', 'Median delay (h)', '≤ 5 min (%)'], [[PEND, '', '', '', '', '']], '')
        out['publicsim'] = ('SIMILARITY OF THE SIMULATED SCHEDULERS TO PUBLIC DATA (STUDY 4)',
                            ['Source', '*r** IPP', '*r** HPP', '*r** Poll.', '*D* IPP', '*D* HPP', '*D* Poll.'], [[PEND, '', '', '', '', '', '']], '')
    # ---- decision guide
    o = g(S, 'study2', 'IPP')
    out['decision'] = ('DECISION GUIDE DERIVED FROM THE SIMULATIONS',
        ['Objective', 'Favored plan in this study', 'Evidence'],
        [['Maximize expected adopters', 'Concentrate on a few high-degree accounts', f"{sg(o['diff']['adopters']['mean'])} adopters on average (Table IV); same sign on heavy-tailed networks and all oracles (Tables VIII, IX)" if o else PEND],
         ['Reach half of the eventual audience quickly', 'Distribute across many ordinary accounts', f"*t*_{{50}} {f(o['diff']['t50']['mean'])} h earlier (Table IV); only 0.24 h with a fast stimulus (Table X)" if o else PEND],
         ['Predictable outcome', 'Distribute across many ordinary accounts', f"SD of adopters {f(o['dist']['adopters']['sd'], 0)} vs. {f(o['conc']['adopters']['sd'], 0)} (Table VI)" if o else PEND],
         ['Network without heavy-tailed followers', 'No clear preference', 'Random network: −2.6 adopters, CI includes zero (Table IX)']], '')
    out['params'] = ('GLOBAL SIMULATION PARAMETERS AND ASSUMPTIONS',
        ['Parameter', 'Value', 'Remarks'],
        [['Stimulus scale *κ*', '0.16', 'Set manually; Sections III-E, IV-E'],
         ['Stimulus decay *τ*', '1 h', 'Single exponential; Section IV-F adds a 5-min component'],
         ['Stimulus cap *S*_{max}', '3.0 per h', 'Synthetic saturation'],
         ['Exposure probability *p*_{view}', '0.5', 'Posts and reposts'],
         ['Comment visibility factor', '0.4', 'Multiplies *p*_{view}'],
         ['Feed capacity', '40 items', 'Most recent items'],
         ['Recency weight', 'exp(−age / 2 h)', 'For comments and reposts; assumption'],
         ['Daily profile *c*_{i}(*t*)', 'Floor 0.12 + evening Gaussian (SD 2.2 h) + midday Gaussian at 12.5 h (weight 0.45, SD 1.8 h)', 'Mean one; assumption'],
         ['Emotions', 'Excited / angry / happy / indifferent with probabilities .20 / .15 / .30 / .35, drawn at each oracle call', 'Assumption; Section IV-F tests persistence'],
         ['Relevance level', 'Low < 0.10 ≤ medium < 0.30 ≤ high (interest weight)', 'Assumption'],
         ['Surrogate oracle', 'Eq. (3), Table II', '*b*_{0} calibrated'],
         ['Network', '*N* = 2,000, *m* = 3 (all studies); *N* = 800, *m* = 5 (robustness)', 'Preferential attachment on in-degree'],
         ['Ordinary accounts', 'Outside the top 1% by follower count', 'Pool for distributed and random seeds'],
         ['Horizon', '72 h (Studies 1, 4); 18 h warm-up + 48 h (seeding)', 'Campaign at 18:00'],
         ['Replications', '5 (Studies 1, 4); 40 (seeding); 10 per cell (Fig. 4)', 'Paired by network and seed']], '')
    return out


# ------------------------------------------------------------------ rich text in cells/notes: *italic*, _{sub}, ^{sup}
TOK = re.compile(r'(\*[^*]+\*|_\{[^}]*\}|\^\{[^}]*\})')


def add_rich(p, text, size=None, bold=False, hl=False):
    for part in TOK.split(text):
        if not part:
            continue
        r = p.add_run()
        if part.startswith('*') and part.endswith('*') and len(part) > 2:
            r.text = part[1:-1]; r.italic = True
        elif part.startswith('_{'):
            r.text = part[2:-1]; r.font.subscript = True
        elif part.startswith('^{'):
            r.text = part[2:-1]; r.font.superscript = True
        else:
            r.text = part
        if size: r.font.size = size
        if bold: r.bold = True
    highlight_brackets(p)


def highlight_brackets(p):
    on = False
    for r in p.runs:
        t = r.text
        if '[[' in t or on:
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW
        if '[[' in t:
            on = True
        if ']]' in t:
            on = t.rfind('[[') > t.rfind(']]')


# ------------------------------------------------------------------ build
def main():
    md = open(os.path.join(HERE, 'manuscript.md')).read()
    meta = {k: v for k, v in re.findall(r'@@(TITLE|ABSTRACT|INDEX):(.*?)@@', md, re.S)}
    body_md = re.sub(r'@@(TITLE|ABSTRACT|INDEX):.*?@@\s*', '', md, flags=re.S)
    tmp = tempfile.mkdtemp()
    subprocess.run(['pandoc', '-f', 'markdown-auto_identifiers', '-t', 'docx', '-o', os.path.join(tmp, 'b.docx')], input=body_md.encode(), check=True)
    pd_doc = docx.Document(os.path.join(tmp, 'b.docx'))

    doc = docx.Document(os.path.join(HERE, 'template_original.docx'))
    body = doc.element.body
    els = list(body)
    proto = {k: copy.deepcopy(els[i]) for k, i in dict(h1first=9, h1=17, h2=18, para=19, indent=11, ttitle=37, tbl=38, note=39,
                                                        archfig=31, figcap=32, h1plain=117, eq=42).items()}
    # front matter
    def set_par(el, lead, text):
        p = docx.text.paragraph.Paragraph(el, doc._body)
        keep = []
        for r in p.runs:
            keep.append(r)
            if r.text.strip() == lead:
                break
        proto_run = copy.deepcopy(p.runs[-1]._r)
        for r in p.runs[len(keep):]:
            r._r.getparent().remove(r._r)
        # drop equation objects left from the original text (e.g. p<.001, r=0.84 in the old abstract)
        for m in p._p.findall('.//' + M + 'oMath') + p._p.findall('.//' + M + 'oMathPara'):
            if m.getparent() is not None:
                m.getparent().remove(m)
        nr = copy.deepcopy(proto_run); p._p.append(nr)
        docx.text.run.Run(nr, p).text = (' ' if lead else '') + text
        highlight_brackets(p)
    tp = docx.text.paragraph.Paragraph(els[2], doc._body)
    for r in tp.runs[1:]:
        r._r.getparent().remove(r._r)
    tp.runs[0].text = meta['TITLE']
    set_par(els[6], 'ABSTRACT', ' '.join(meta['ABSTRACT'].split()))
    set_par(els[7], 'INDEX TERMS', meta['INDEX'])
    # remove old body (keep REFERENCES heading onward)
    for el in els[9:131]:
        body.remove(el)
    anchor = els[131]

    def put(el):
        anchor.addprevious(el); return el

    def new_par(kind, text=None):
        el = copy.deepcopy(proto[kind])
        for c in list(el):
            if c.tag != W + 'pPr':
                el.remove(c)
        if text is not None:
            p = docx.text.paragraph.Paragraph(el, doc._body)
            add_rich(p, text)
        return put(el)

    TBL = tables()
    h1n = [0]
    tcount, fcount = [0], [0]

    def make_table(key):
        title, head, rows, note = TBL[key]
        tcount[0] += 1
        el = new_par('ttitle')
        p = docx.text.paragraph.Paragraph(el, doc._body)
        p.add_run(f'TABLE {ROMAN[tcount[0] - 1]}'); p.add_run().add_break(); p.add_run(title)
        t = doc.add_table(rows=1 + len(rows), cols=len(head))
        tblPr_old = proto['tbl'].find(W + 'tblPr')
        t._tbl.remove(t._tbl.tblPr); t._tbl.insert(0, copy.deepcopy(tblPr_old))
        tp_ = t._tbl.tblPr
        for tag in ('tblW', 'tblLayout'):
            for x in tp_.findall(W + tag):
                tp_.remove(x)
        tw = tp_.makeelement(W + 'tblW', {W + 'w': '5000', W + 'type': 'pct'}); tp_.append(tw)
        for ri, row in enumerate([head] + rows):
            for ci_, val in enumerate(row):
                cell = t.rows[ri].cells[ci_]
                cp = cell.paragraphs[0]
                cp.paragraph_format.space_after = Pt(0)
                if ci_ > 0 and key not in ('surrogate', 'decision', 'params', 'personas'):
                    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                add_rich(cp, str(val), size=Pt(7), bold=(ri == 0))
        # header bottom border + top/bottom rule
        put(t._tbl)
        if note:
            el = new_par('note'); add_rich(docx.text.paragraph.Paragraph(el, doc._body), note)

    FIGS = {'arch': None, 'profile': ('fig2_hourly_profile.png', 'Hourly distribution of posting events: assumed reference profile, the proposed IPP scheduler, and the rate-matched baselines (mean of five 72-h runs, N = 2,000, m = 3).'),
            'seeding': ('fig3_seeding.png', 'Adopters within 48 h (left) and time to half of the eventual adopters (right) by seeding strategy under the IPP scheduler; points are the 40 replications and bars are means.'),
            'grid': ('fig5_smax_kappa_grid.png', 'Mean event volume per 66-h run (top) and mean concentrated-minus-distributed difference in adopters (bottom) over a grid of the stimulus cap S_max and scale κ (10 paired replications per cell).'),
            'public': ('fig4_public_data.png', 'Comparison with public data. (a) Hourly share of posting events for the simulated schedulers (local clock), Bluesky (UTC), and Money.SE (US Eastern). (b) Cumulative distribution of reply delays truncated at 48 h; delays under one minute are plotted at one minute.')}

    def make_fig(key):
        if key == 'arch':
            put(copy.deepcopy(proto['archfig']))
            new_par('figcap', 'Architecture of the Poisson-SNS simulator.')
            return
        fn, cap = FIGS[key]
        path = os.path.join(FIG, fn)
        el = new_par('archfig')
        p = docx.text.paragraph.Paragraph(el, doc._body)
        if os.path.exists(path):
            p.add_run().add_picture(path, width=Inches(3.4))
        else:
            add_rich(p, f'[[Figure pending: {fn}]]')
        new_par('figcap', cap)

    # walk pandoc body
    prev = 'heading'
    first_h1 = True
    for child in list(pd_doc.element.body):
        if child.tag != W + 'p':
            continue
        p = docx.text.paragraph.Paragraph(child, pd_doc._body)
        sid = p.style.style_id if p.style is not None else ''
        txt = p.text.strip()
        mk = re.fullmatch(r'@@(TABLE|FIG|H1PLAIN):(.*?)@@', txt)
        if mk:
            kind, arg = mk.groups()
            if kind == 'TABLE':
                make_table(arg); prev = 'table'
            elif kind == 'FIG':
                make_fig(arg); prev = 'fig'
            else:
                new_par('h1plain', arg); prev = 'heading'
            continue
        if sid.startswith('Heading1'):
            new_par('h1first' if first_h1 else 'h1', txt); first_h1 = False; prev = 'heading'; h1n[0] += 1; continue
        if sid.startswith('Heading2'):
            el = new_par('h2', txt); prev = 'heading'
            # each section has its own list in the template (numId 43, 44, ...), so lettering restarts at A
            nid = el.find('.//' + W + 'numId')
            if nid is not None:
                nid.set(W + 'val', str(42 + h1n[0] - 1))
            continue
        if not txt and not child.findall('.//' + M + 'oMath'):
            continue
        is_eq = child.find(M + 'oMathPara') is not None
        el = copy.deepcopy(proto['eq' if is_eq else ('para' if prev in ('heading',) else 'indent')])
        for c in list(el):
            if c.tag != W + 'pPr':
                el.remove(c)
        for c in list(child):
            if c.tag == W + 'pPr':
                continue
            c2 = copy.deepcopy(c)
            for rpr in c2.iter(W + 'rStyle'):
                rpr.getparent().remove(rpr)
            el.append(c2)
        put(el)
        highlight_brackets(docx.text.paragraph.Paragraph(el, doc._body))
        prev = 'eq' if is_eq else 'para'

    # references [7]-[9] unchanged here; author bio kept
    outp = os.path.join(HERE, 'Poisson-SNS_manuscript_revised.docx')
    # reference updates checked at resubmission (Dec 2026): no peer-reviewed version of [7]-[9] found;
    # [7] cites its latest arXiv revision (v3, June 2025)
    for p in doc.paragraphs:
        for r in p.runs:
            if '2023, arXiv:2307.14984' in r.text:
                r.text = r.text.replace('2023, arXiv:2307.14984', '2025, arXiv:2307.14984v3')
    # give every math run the font size of its paragraph, so formulas are not drawn larger than the text
    from lxml import etree
    AFTER_SZ = {W + t for t in ('highlight', 'u', 'effect', 'bdr', 'shd', 'fitText', 'vertAlign', 'rtl', 'cs', 'em', 'lang', 'eastAsianLayout', 'specVanish', 'oMath')}
    def style_pt(st):
        while st is not None and st.font.size is None:
            st = st.base_style
        return st.font.size.pt if st is not None else 10.0
    def size_math(par, pt):
        for mr in par._p.iter(M + 'r'):
            rpr = mr.find(W + 'rPr')
            if rpr is None:
                rpr = etree.SubElement(mr, W + 'rPr'); mr.remove(rpr)
                mt = mr.find(M + 't'); (mt.addprevious(rpr) if mt is not None else mr.append(rpr))
            for tag in ('sz', 'szCs'):
                e = rpr.find(W + tag)
                if e is None:
                    e = etree.Element(W + tag)
                    later = [c for c in rpr if c.tag in AFTER_SZ]
                    (later[0].addprevious(e) if later else rpr.append(e))
                    if tag == 'szCs' and rpr.find(W + 'sz') is not None:
                        rpr.find(W + 'sz').addnext(e)
                e.set(W + 'val', str(int(round(pt * 2))))
    for par in doc.paragraphs:
        if par._p.find('.//' + M + 'oMath') is not None:
            size_math(par, style_pt(par.style))
    for t in doc.tables:
        for row in t.rows:
            for c in row.cells:
                for par in c.paragraphs:
                    if par._p.find('.//' + M + 'oMath') is not None:
                        size_math(par, 7.0)
    doc.core_properties.title = 'Event-Driven Agent Simulation with an LLM Intensity Oracle for Pre-Testing Social Media Seeding Strategies'
    doc.save(outp)
    print('saved', outp, 'tables', tcount[0])


if __name__ == '__main__':
    main()
