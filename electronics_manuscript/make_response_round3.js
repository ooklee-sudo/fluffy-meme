// Builds response_round3_appeal.docx. Usage: node make_response_round3.js response_round3_appeal.docx
const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, AlignmentType, BorderStyle, Footer, PageNumber } = require('docx');

const FONT = 'Times New Roman';
const J = AlignmentType.JUSTIFIED;
// **bold** and *italic* segments -> runs
// _{x} -> subscript, ^{x} -> superscript, inside any segment
function sub(text, base) {
  return text.split(/(_\{[^}]*\}|\^\{[^}]*\})/).filter(Boolean).map(s =>
    s.startsWith('_{') ? new TextRun({ ...base, text: s.slice(2, -1), subScript: true })
      : s.startsWith('^{') ? new TextRun({ ...base, text: s.slice(2, -1), superScript: true })
        : new TextRun({ ...base, text: s }));
}
function runs(text, base = {}) {
  return text.split(/(\*\*[^*]+\*\*|\*[^*]+\*)/).filter(Boolean).flatMap(s =>
    s.startsWith('**') ? sub(s.slice(2, -2), { ...base, bold: true })
      : s.startsWith('*') ? sub(s.slice(1, -1), { ...base, italics: !base.italics })
        : sub(s, base));
}
const P = (t, o = {}) => new Paragraph({ children: runs(t), spacing: { after: 140 }, alignment: J, ...o });
const H = t => new Paragraph({ children: [new TextRun({ text: t, bold: true, size: 24 })], spacing: { before: 300, after: 120 }, keepNext: true });
const comment = t => new Paragraph({
  children: runs(t, { italics: true }), spacing: { after: 140 }, alignment: J, keepNext: true,
  indent: { left: 340 }, border: { left: { style: BorderStyle.SINGLE, size: 12, color: '999999', space: 8 } },
});
const label = t => new Paragraph({ children: [new TextRun({ text: t, bold: true })], spacing: { before: 60, after: 80 }, keepNext: true });
const quote = t => new Paragraph({
  children: runs(t, { size: 20 }), spacing: { after: 120 }, alignment: J, indent: { left: 567, right: 340 },
  shading: { type: 'clear', color: 'auto', fill: 'F2F2F2' },
});
const item = t => new Paragraph({ children: runs(t), numbering: { reference: 'bullets', level: 0 }, spacing: { after: 80 }, alignment: J });


const C = [];
C.push(new Paragraph({ children: [new TextRun({ text: 'Response to the Decision and Request for Reconsideration', bold: true, size: 32 })], alignment: AlignmentType.CENTER, spacing: { after: 200 } }));
C.push(P('**Manuscript:** electronics-4717002, "A Stochastic Maintenance-Scheduling Framework for Deployed Large Language Models"', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Journal:** *Electronics* (MDPI)', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Authors:** Ook Lee and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));

C.push(P('Dear Editor,'));
C.push(P('We thank you for handling our manuscript through three rounds of review. We understand that the two other reviewers have recommended acceptance of the revised manuscript, and that the recommendation to reject comes from one reviewer. We respectfully ask that, in reaching the final decision, the report of this reviewer be weighed together with the two recommendations to accept, and in light of the points below.'));
C.push(P('We thank the reviewer for the assessment of our revised manuscript. We have read the report carefully. Several of its criticisms are fair, and we accept them below without reservation. Several others, however, rest on statements about the manuscript that do not match its text, and the recommendation appears to depend on them. We therefore respectfully ask you to reconsider the decision in light of the points below. If reconsideration is possible, we propose the specific changes listed in Part A, which we can make within a short revision. If the decision stands, we will use the report to improve the paper before submitting it elsewhere.'));

// ------------------------------------------------------------- Part A
C.push(H('Part A. Criticisms we accept, and the changes we propose'));
C.push(P('**A1. Title and scale (originality point 1; second-round point 7).** The reviewer is right that models of at most 0.5B parameters do not show the cost structure, forgetting behavior, and engineering constraints of a deployed large model, and that the title promises more than the experiments test. We propose to retitle the paper "A Stochastic Maintenance-Scheduling Framework for Deployed Language Models: Theory and a Case Study on Small Pretrained Models" and to state in the first sentence of the abstract and in Section 1.3 that the framework is general but its measurements come from models of 70M–0.5B parameters. The cost model of Section 3.5 is stated per parameter and token and therefore applies at any scale; the measured effectiveness and forgetting do not, and Section 10.5 already says so.'));
C.push(P('**A2. The hazard-rate result under the measured drift shape (point 6).** We accept the reviewer’s reading. For the clustering actually measured in our Wikidata data (Weibull shape 0.87), the direction of the result holds but the saving is 0.5–0.8%, which is of no practical consequence. We propose to say this plainly in Section 8.3 and in the contributions, to present shape 0.5 explicitly as a stylized illustration rather than as the principal case, and to describe the result as structural insight whose practical value under the drift we measured is negligible.'));
C.push(P('**A3. The benefit of the decision process given the mechanism (points 1 and 2; originality point 3).** We agree, and the revised manuscript already says so in the abstract, Section 8.5, and Section 8.7: given the update mechanism and steady drift, the closed-form threshold and tuned cost-aware rules come within 1% of the optimal policy. We do not claim otherwise. We also agree that in the real closed loop over 150 days, the tuned drift alarm and the calendar (34.0–34.3 per day) were cheaper than the escalation policy (38.9), and Section 8.6 reports this.'));
C.push(P('**A4. Scale of the real closed loop (point 3).** We agree that one model, one world, three seeds, and 150 days cannot establish the long-run advantage of escalation, and the manuscript states this limitation. What the loop does establish is the input on which that advantage rests: every unreplayed LoRA update added about 2.1 percentage points of retention error that later LoRA updates did not remove (1.7, 1.9, and 2.8 in the three seeds, rising from 0.7–3.3% to 11–17% after five or six updates). We propose to make the distinction between this measured fact and the simulated long-run ranking more prominent in the abstract and conclusions.'));
C.push(P('**A5. Breadth of baselines (point 5).** We accept that the external baselines are limited to the cost-aware retraining policies of Mahadevan and Mathioudakis, the rent-or-buy rule, the drift alarm, and calendars. We do not claim superiority over existing methods (see B3).'));

// ------------------------------------------------------------- Part B
C.push(H('Part B. Statements in the report that do not match the manuscript'));
C.push(P('**B1. "The authors did not engage seriously with the first-round review comments."** In the first round we answered each of the reviewer’s comments point by point and changed the manuscript in response to each:'));
C.push(item('the policy itself was evaluated in closed loop for the first time (new Section 8.5), as the reviewer asked;'));
C.push(item('retrieval was added to the action set (Section 6.1);'));
C.push(item('calendar and alarm baselines were added, and the claims of superiority were restricted;'));
C.push(item('the "optimal-control" terminology was removed, as suggested.'));
C.push(P('The case study was also rebuilt on four pretrained models, two worlds, and five seeds (40 runs, Section 8.4 and Appendix A). In the second round we added the real closed loop, the published CARA baselines tuned on independent samples, the analysis of mechanisms that differ in all attributes (Table 5), the cross check of partial maintenance and clustered drift (Table 10), the independent verification of the dynamic program, and a single reproduction pipeline, all in response to this reviewer.'));
C.push(P('**B2. "The benefits appear solely in two deliberately constructed settings, and the gains derive from comparisons against mechanism-blind or forgetting-blind policies rather than well-tuned baselines."** Two of these statements are not accurate:'));
C.push(item('**Accumulated forgetting was not constructed. It was measured.** It was observed on the real model in the closed loop the reviewer requested, in every seed. The escalation policy was derived from that measurement *before* it was run, predicted to cost 37.2 per day over 150 days, and cost 38.9 (standard deviation 2.4) when run on the real model, applying the full fine-tune at the fourth update in every seed as planned.'));
C.push(item('**The 8.4% gain under bursty drift is measured against the best tuned cost-aware rule, not against a regime-blind policy.** The CARA policies and the drift alarm were tuned on samples independent of the evaluation runs (Section 8.5).'));
C.push(P('We agree that the 14% figure for escalation compares it with full fine-tuning alone, and that over 150 days of the real loop the tuned drift alarm and the calendar cost less (A3). The manuscript reports both.'));
C.push(P('**B3. "The claim of outperforming existing methods cannot be established."** The manuscript makes no such claim. The abstract states that "given the mechanism, the closed-form threshold and tuned cost-aware retraining rules come within 1% of the optimal policy," and Section 8.5 reports that the tuned CARA-T, CARA-CT, and CARA-P policies and the tuned drift alarm all come within 0.6% of the optimal policy, and the untuned cumulative rule within 0.4%. As for Beytur et al., their policy chooses a continuous training rate within each concept episode under a training budget. It does not choose discrete update times among mechanisms of different cost, effectiveness, and forgetting. Implementing it here would require changing the problem it solves, which would not be a fair test of their method. We therefore relate its structural result to ours in Section 8.3 (front-loading under decreasing and back-loading under increasing mean residual life). We do not use it as a baseline.'));
C.push(P('**B4. "The revised manuscript offers no methodological argumentation whatsoever for the transfer of reliability engineering."** Section 3.4 does not rest on an analogy with physical wear. It defines the degradation index as the expected error rate over the query distribution, and states the three conditions under which staleness and forgetting add exactly:'));
C.push(item('(i) staleness and forgetting are error rates on disjoint sets of queries;'));
C.push(item('(ii) both are weighted by their share of traffic;'));
C.push(item('(iii) an error costs the same whatever its cause.'));
C.push(P('It also states how the case study meets these conditions, and Table 17 measures the sensitivity of the optimal policy when condition (iii) fails. Assumption A1 (Section 3.7) and the caveats after Proposition 1 state where the transfer can fail, for example when forgetting depends on the state. We would gladly expand this argument, but it is present.'));
C.push(P('**B5. "The only finding shown to be effective is the known fact that LoRA is cheaper than full fine-tuning."** The finding is different, and in two respects it is not known in advance:'));
C.push(item('**LoRA is cheaper per update in every configuration, but it is the right choice only in some.** It nearly matches full fine-tuning for Qwen2.5-0.5B and is far less effective for Pythia-70M and Pythia-160M, where the full fine-tune is optimal despite its cost (Tables 12 and 15). The choice therefore requires measured effectiveness and forgetting under a common objective, not the price of the update alone.'));
C.push(item('**Repeated LoRA accumulates forgetting on the real model.** This erodes its advantage over time, so a comparison based on a single application overstates it (Section 8.6).'));
C.push(P('**B6. "The abstract is packed with an excessive number of formula symbols."** The abstract of the revised manuscript contains no formula symbols. It states the problem, the method, the measurements, and the main conclusions in words. We are happy to simplify it further if you wish.'));
C.push(P('**B7. Originality (originality point 2).** We agree that degradation processes, control-limit policies, and renewal-reward optimization are established theory, and the paper presents them as such. Its contribution lies in what this theory has to be extended with to describe a language model, and in what follows from that extension:'));
C.push(item('forgetting as an imperfect repair whose cost depends on the mechanism;'));
C.push(item('retrieval as both a compensator and an action, with a break-even rule for when it pays;'));
C.push(item('the measurement of these quantities on real models and real drift;'));
C.push(item('the finding, on a real model, that accumulated forgetting changes the optimal policy.'));
C.push(P('Applying established reliability methods to a new class of systems, with the domain-specific results that this requires, is within the scope of *Electronics*.'));
C.push(P('**B8. Size of the real dataset (originality point 4).** The 435 time-varying facts with 670 recorded changes are used to measure staleness, retrieval coverage, and mechanism effects, with 95% confidence intervals and paired tests across five seeds. The shape fitted to head-coach changes serves only to place a real case within the cross check of Section 8.3. We agree that it cannot support deployment-level conclusions, and A1 and A2 above restrict the claims accordingly.'));

C.push(P('**B9. A note on the citation requests.** In both previous rounds, this reviewer asked us to cite three recent papers unrelated to the subject of the manuscript. In the first round these were on the real-time detection of small objects in images, secure UAV–satellite communication, and shared control of consumer service robots. In the second round they were on IRS-assisted NOMA communications, UAV-cooperative vehicular communications, and shared control for service robots. We explained in each response why we could not connect these works to the maintenance scheduling of language models, and we did not cite them. We mention this only so that you have the full context of the review history. We make no inference from it, and we would accept your guidance on these citations.'));

// ------------------------------------------------------------- closing
C.push(H('Request'));
C.push(P('In summary, we accept the criticisms of the title, of the practical weight of the hazard-rate result, and of the scale of the evidence, and we propose concrete changes for each. We respectfully submit, however, that the central objections of the report do not describe the current manuscript. The manuscript does not claim superiority over existing methods. It does present a methodological basis for the degradation index. Accumulated forgetting was measured rather than constructed, and the bursty-drift gain is measured against tuned baselines. With two of the three reviewers recommending acceptance, we would be grateful if you would accept the manuscript subject to the changes of Part A, or, if you consider the remaining concerns substantive, allow a further revision along those lines or seek an additional opinion.'));
C.push(P('Thank you for your time and consideration.', { spacing: { before: 200, after: 140 } }));
C.push(P('Sincerely,', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));
C.push(P('Ook Lee (corresponding author) and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));
C.push(P('Department of Information Systems, Hanyang University, Seoul 04763, Republic of Korea', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));

const doc = new Document({
  creator: 'Ook Lee and Hannah Park',
  title: 'Response to the Decision and Request for Reconsideration',
  styles: { default: { document: { run: { font: FONT, size: 22 } } } },
  numbering: { config: [{ reference: 'bullets', levels: [{ level: 0, format: 'bullet', text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 567, hanging: 284 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1304, bottom: 1304, left: 1304, right: 1304 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18 })] })] }) },
    children: C,
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2], b); console.log('ok'); });
