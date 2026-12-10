import sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

d = Document()
sec = d.sections[0]
sec.page_width = Inches(8.5); sec.page_height = Inches(11)
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, m, Inches(1))
st = d.styles['Normal']
st.font.name = 'Times New Roman'; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
st.paragraph_format.space_after = Pt(10); st.paragraph_format.line_spacing = 1.15

TITLE = ('Labeling AI-Generated Content When Entry Is Free: '
         'The Disclosure Paradox on Streaming Platforms')

def para(text='', bold=False, italic=False, align=None, after=None):
    p = d.add_paragraph()
    if text:
        r = p.add_run(text); r.bold = bold; r.italic = italic
    if align: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p

def mixed(parts, after=None):
    p = d.add_paragraph()
    for txt, sty in parts:
        r = p.add_run(txt)
        r.italic = 'i' in sty; r.bold = 'b' in sty
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p

def placeholder(p):
    for r in p.runs:
        r.font.color.rgb = RGBColor(0xC0, 0x00, 0x00)

para('December 10, 2026', after=14)
for line in ('[Name of Editor-in-Chief]', 'Editor-in-Chief, Marketing Science',
             'INFORMS'):
    p = para(line, after=0)
    if line.startswith('['): placeholder(p)
para(after=6)
mixed([('Re: Submission of “', ''), (TITLE, 'i'), ('”', '')], after=12)
p = para('Dear [Professor Name],'); placeholder(p)

mixed([('We are pleased to submit our manuscript, “', ''), (TITLE, 'i'),
       (',” for consideration as a research article in ', ''), ('Marketing Science', 'i'), ('.', '')])

para('Content platforms are under growing pressure to label AI-generated content. On one '
     'major streaming service, AI-generated tracks rose from under 1% of weekly new releases '
     'in early 2024 to more than 40% by late 2025, and in November 2026 an AI-assisted ballad '
     'reached No. 1 on Melon, South Korea’s largest music chart, without any label for '
     'listeners. Labels are usually defended on behalf of consumers. Our paper asks what a '
     'label actually does once the supply of AI content responds to it: when anyone can '
     'generate and upload a song for about two cents, AI creators keep entering until the '
     'marginal track just breaks even.')

para('Using a logit model of a streaming platform with free entry of AI creators and '
     'congested consumer attention, we obtain four results:', after=4)
items = [
    'A label always raises human creators’ revenue, by the factor e^π, where π is consumers’ '
    'premium for human authorship, independent of the cost of AI or the size of the catalog.',
    'Without congestion, a label lowers consumer welfare even though every consumer dislikes '
    'AI content (the disclosure paradox): free entry ties the value of the whole catalog to the '
    'perceived appeal of the marginal AI track.',
    'Labels benefit consumers only when attention congestion exceeds a closed-form threshold, '
    'γ*(π) = π/(e^π − 1).',
    'A platform paid by engagement labels less than its consumers would like, and because a '
    'label is equivalent to a ranking demotion, it can partly undo a label mandate through its '
    'recommender.',
]
for i, t in enumerate(items, 1):
    p = d.add_paragraph(style='List Number')
    segs = t.split('e^π')
    for j, sgm in enumerate(segs):
        p.add_run(sgm)
        if j < len(segs) - 1:
            p.add_run('e'); s_ = p.add_run('π'); s_.font.superscript = True
    p.paragraph_format.space_after = Pt(3)
d.paragraphs[-1].paragraph_format.space_after = Pt(10)

para('A calibration to current generation costs, streaming payouts, and published estimates '
     'places music streaming deep in the cheap-AI regime, where a label is close to a pure '
     'transfer to human creators and an engagement-driven platform will not label voluntarily. '
     'The calibration also shows that public data cannot sign the small consumer effect of a '
     'label, and we describe the platform experiments that would identify the decisive '
     'parameter, the congestion elasticity.')

mixed([('We believe the paper is a good fit for ', ''), ('Marketing Science', 'i'),
       ('. It speaks to three conversations that the journal’s readers lead: consumer response '
        'to AI-generated content and its disclosure, platform design and the effect of rankings '
        'on choice (e.g., Ursu 2018), and product proliferation in digital creative markets '
        '(e.g., Datta et al. 2018). Its implications are directly relevant to managers who '
        'design disclosure and recommendation policies and to regulators who are drafting '
        'labeling rules.', '')])

para('The manuscript is original, has not been published, and is not under review elsewhere. '
     'The authors have no conflicts of interest to declare. Code that reproduces every number '
     'in the paper will be made available to reviewers through an anonymized repository.')

p = para('[AI-use statement — edit to describe your actual use and check it against the current '
         'INFORMS policy: “In preparing this manuscript, the authors used generative AI tools to '
         'assist with restructuring and language editing. The authors reviewed and verified all '
         'content, including the analysis and every reported number, and take full '
         'responsibility for the manuscript.”]')
placeholder(p)

p = para('[Optional — keep only if the submission form asks about prior submissions: “An earlier '
         'and much broader version of this work was desk-rejected at Information Systems '
         'Research. Following the editor’s feedback, we narrowed the paper to the disclosure '
         'model, reduced the number of propositions from nineteen to five, and grounded each '
         'modeling assumption in market evidence.”]')
placeholder(p)

para('Thank you for considering our manuscript. We look forward to hearing from you.')
para('Sincerely,', after=24)
for line in ('[Corresponding author name]', '[Affiliation]', '[Email address]'):
    p = para(line, after=0); placeholder(p)
p = para('on behalf of all authors', italic=True, after=0)

d.save(sys.argv[1])
