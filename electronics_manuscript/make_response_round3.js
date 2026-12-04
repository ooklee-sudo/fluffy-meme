// Builds response_round3.docx. Usage: node make_response_round3.js response_round3.docx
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
C.push(new Paragraph({ children: [new TextRun({ text: 'Response to the Reviewer (Third Round)', bold: true, size: 32 })], alignment: AlignmentType.CENTER, spacing: { after: 200 } }));
C.push(P('**Manuscript:** electronics-4717002, "A Stochastic Maintenance-Scheduling Framework for Deployed Language Models: Theory and a Case Study on Small Pretrained Models" (formerly "… for Deployed Large Language Models")', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Journal:** *Electronics* (MDPI)', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Authors:** Ook Lee and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));

C.push(P('We thank the reviewer for a third detailed report. Several of its points are fair, and we have revised the manuscript accordingly. The main changes are:'));
C.push(item('**Title and scope.** The title no longer claims results for large models. A new Scope paragraph in Section 1.3 and the abstract state that the measurements come from models of 70M–0.5B parameters.'));
C.push(item('**The hazard-rate result.** Section 8.3, the contributions, Section 8.7, and the Conclusions now state plainly that its saving is below 1% under the drift clustering we measured.'));
C.push(item('**The transfer from reliability engineering.** A new paragraph in Section 3.4 states what carries over and what does not.'));
C.push(item('**Measured and simulated results.** The abstract and Conclusions now separate what the real closed loop measured from what the simulation extrapolates.'));
C.push(P('Where we believe a point does not describe the manuscript, we say so and quote the relevant text, so that the reviewer and the editor can check it. Each point is reproduced below in italics, followed by our response and the changes made. Section, table, and equation numbers refer to the revised manuscript; no tables or sections were added or renumbered in this round.'));

C.push(H('General comment'));
C.push(comment('The authors did not engage seriously with the first-round review comments; this revision shows no sign that the authors have revisited those points.'));
C.push(label('Response'));
C.push(P('We respectfully disagree. In the first round we answered each of the reviewer’s comments point by point and changed the manuscript in response to each:'));
C.push(item('the policy was evaluated in closed loop for the first time (Section 8.5), as the reviewer asked;'));
C.push(item('retrieval was added to the action set (Section 6.1);'));
C.push(item('calendar and alarm baselines were added, and the claims of superiority were restricted;'));
C.push(item('the "optimal-control" terminology was removed, as suggested.'));
C.push(P('The case study was also rebuilt on four pretrained models, two worlds, and five seeds (40 runs; Section 8.4 and Appendix A). In the second round we added, in response to this reviewer:'));
C.push(item('the real closed loop (Section 8.6);'));
C.push(item('the published CARA baselines, tuned on independent samples;'));
C.push(item('mechanisms differing in all attributes (Table 5);'));
C.push(item('the cross check of partial maintenance and clustered drift (Table 10);'));
C.push(item('an independent verification of the dynamic program;'));
C.push(item('a single reproduction pipeline.'));
C.push(P('In this round we have again changed the manuscript where the reviewer’s points apply, as detailed below.'));

C.push(H('Comment 1'));
C.push(comment('The response letter (Comment 1) itself states that […] the closed-form threshold differs from the full solution by 0.6%, and the optimal calendar differs by 0.1–1.1%; the so-called 32–52% "savings" arise from replacing full fine-tuning with LoRA. This amounts to an admission that the MDP and the structural theorems yield no measurable benefit in the paper’s own main experiments. The authors have merely changed "optimal policy" to "mechanism selection" in wording, without altering the substance of the conclusion.'));
C.push(label('Response'));
C.push(P('We agree with the factual part of this point, and the manuscript states it in the abstract: "given the mechanism, the closed-form threshold and tuned cost-aware rules come within 1% of the optimal policy." We did not change only the wording. We changed the conclusion. The earlier version attributed the saving to the optimal policy. The revised version states that, under steady drift and with each mechanism measured after one application, the structure of the optimal policy adds less than 1%. It then reports separately the two conditions under which it adds more.'));
C.push(P('We would add one qualification to "the savings arise from replacing full fine-tuning with LoRA." LoRA is cheaper per update in every configuration, but it is the right choice only in some. For Pythia-70M and Pythia-160M in both worlds, and for Pythia-410M in the Wikidata world, it is far less effective, and the full fine-tune is optimal despite its cost (Tables 12 and 15). The saving therefore comes from choosing the mechanism by its measured effectiveness, forgetting, and cost under one objective, not from always taking the cheaper one. We present this as what the framework contributes in practice under steady drift, and we no longer present the structural theorems as a source of savings.'));
C.push(label('Changes'));
C.push(item('**Abstract and Conclusions**: the separation of measured and simulated results (see Comment 3); the conclusion that, given the mechanism, the policy structure adds less than 1% under steady drift is unchanged.'));

C.push(H('Comment 2'));
C.push(comment('The core question raised in Comment 1, namely whether the decision process provides any benefit in practice, has received only a conditional answer. The benefits reported by the authors appear solely in the two deliberately constructed settings of "bursty drift" and "cumulative forgetting entering the state", and the reported gains (8.4%, 14%) derive from comparisons against "mechanism-blind" or "forgetting-blind" policies rather than against well-tuned strong baselines.'));
C.push(label('Response'));
C.push(P('We agree that the answer is conditional, and the manuscript presents it as such. Two of the statements in this point, however, do not match the manuscript:'));
C.push(item('**The 8.4% gain under bursty drift is measured against the best tuned cost-aware rule.** The rules (CARA-T, CARA-CT, CARA-P, and the drift alarm) were tuned on samples independent of the evaluation runs (Section 8.5). It is not a comparison with a regime-blind policy.'));
C.push(item('**Accumulated forgetting was not constructed. It was measured.** It was observed on the real model in the closed loop that the reviewer requested, in every seed: about 2.1 percentage points of retention error per unreplayed LoRA update. The escalation policy was derived from that measurement before it was run. It was predicted to cost 37.2 per day over 150 days and cost 38.9 (standard deviation 2.4) on the real model.'));
C.push(P('We agree that the 14% figure compares escalation with full fine-tuning alone. We also agree that over the 150 days of the real loop, the tuned drift alarm and the calendar cost less than escalation (34.0–34.3 against 38.9). Section 8.6 reports both. The advantage of escalation lies in the retention error it leaves behind: 2.7%, against 6.7–13.1% for the unreplayed LoRA policies. The resulting long-run ranking comes from simulation, which the revised abstract and Conclusions now make explicit.'));
C.push(label('Changes'));
C.push(item('**Abstract and Conclusions**: measured and simulated results separated.'));

C.push(H('Comment 3'));
C.push(comment('Both the response letter and the main text confirm a single model (Qwen2.5-0.5B), a single world, three random seeds and 150 days. […] A closed-loop study of this scale is insufficient to test the key proposition that cumulative forgetting under repeated LoRA application causes the optimal policy to be upgraded.'));
C.push(label('Response'));
C.push(P('We agree that the loop cannot establish the long-run ranking, and Section 8.6 says so. It does establish the input on which that ranking rests: unreplayed LoRA adds forgetting that later LoRA updates do not remove, in all three seeds of the LoRA threshold policy and in most runs of the other policies that use LoRA without replay. The upgrade itself follows from this input in the model and is supported by simulation. We have revised the text so that this distinction is stated in the abstract and Conclusions rather than only in the limitations.'));
C.push(label('Changes'));
C.push(item('**Abstract**: "Retraining a real model shows that repeated low-rank adaptation accumulates forgetting, which, once modeled, makes the optimal policy escalate to full fine-tuning."'));
C.push(item('**Conclusions**: the predicted costs match the real ones "over the 150 days of the loop, and in simulation over longer horizons" escalation or replay becomes necessary.'));

C.push(H('Comments 4 and 5'));
C.push(comment('With regard to Comment 3, the method of Beytur et al. has never entered the experiments […] the decision space adopted in this paper is not comparable with that of the existing optimal training-control literature, and the claim of "outperforming existing methods" cannot therefore be established. […] Only the CARA family of Mahadevan–Mathioudakis has been implemented; no runnable comparison with the work of Beytur et al. has been provided. The selection of baselines is too narrow.'));
C.push(label('Response'));
C.push(P('The manuscript does not claim to outperform existing methods. It reports that the tuned CARA-T, CARA-CT, and CARA-P policies and the tuned drift alarm all come within 0.6% of the optimal policy (Section 8.5), and the abstract summarizes this.'));
C.push(P('We agree that the decision spaces differ, and this is why Beytur et al. is not a baseline. Their policy chooses a continuous training rate within each concept episode under a training budget. Ours chooses discrete update times among mechanisms that differ in cost, effectiveness, and forgetting. Implementing their policy here would require changing the problem it solves, which would not be a fair test of their method. We therefore compare structural results instead (Section 8.3): their front- and back-loading results correspond to our hazard-dependent thresholds.'));
C.push(P('The baselines we do implement are the published discrete retraining-scheduling policies of Mahadevan and Mathioudakis, a rent-or-buy rule, a drift alarm, and calendars. They appear in both the simulation and the real closed loop. We acknowledge that this set is limited.'));
C.push(label('Changes'));
C.push(P('None beyond the existing statements. We would add any further published discrete scheduling method that the reviewer can identify.'));

C.push(H('Comment 6'));
C.push(comment('For the dominant shape actually measured (head-coach change, shape 0.87), the authors acknowledge that "the direction is the same but the savings are small (0.5–0.8%)". […] the reliance of Section 8.3 on strong clustering (shape 0.5) as the principal illustration is misleading, and the authors should acknowledge plainly that this structural finding is essentially inapplicable under real drift.'));
C.push(label('Response'));
C.push(P('We agree, and we have made the change the reviewer asks for. Shape 0.5 is now introduced as a stylized case, and every statement of the result reports the saving under the measured clustering.'));
C.push(label('Changes'));
C.push(item('**Section 8.3, first paragraph**: "Shape 0.5 is a stylized case of strong clustering, chosen to make the structure visible. The clustering measured in real changes is much weaker (shape 0.87; see the cross check below), and under it the structure persists but its practical value is negligible."'));
C.push(item('**Section 8.3, cross check**: "For the clustering measured in real changes the saving is only 0.5–0.8%, which is negligible in practice: under the drift we measured, the dependence on the hazard is a structural property of the optimal policy, not a source of savings."'));
C.push(item('**Section 1.3 (fourth contribution), Section 8.7 (second finding), and Conclusions**: the saving under the measured clustering (below 1%) is stated next to the saving under strong clustering.'));

C.push(H('Comment 7'));
C.push(comment('The revisions offered in response to the questions of "novelty" are confined to a contraction of the claim and do not supply any new evidence of novelty. […] The point raised in the review comments, that the experiments cannot support the subject stated in the title, has not been supplemented by the authors at any point.'));
C.push(label('Response'));
C.push(P('On the title, we agree, and we have changed it to "A Stochastic Maintenance-Scheduling Framework for Deployed Language Models: Theory and a Case Study on Small Pretrained Models". We have also added a Scope paragraph to Section 1.3 stating that the measurements come from models of 70M–0.5B parameters and do not establish results for deployed models of billions of parameters.'));
C.push(P('On novelty, we agree that narrowing a claim is not new evidence. The contribution we claim is not the narrowed conclusion. It is set out in Section 1.3, and it consists of what classical maintenance theory must be extended with to describe a language model, and what follows from that extension:'));
C.push(item('forgetting as an imperfect repair whose cost depends on the mechanism;'));
C.push(item('retrieval as both a compensator and an action, with a break-even rule;'));
C.push(item('the screening rule that makes the threshold theorem applicable to measured mechanisms;'));
C.push(item('the finding on a real model that repeated parameter-efficient updates accumulate forgetting, which changes the optimal policy.'));
C.push(P('The last of these is new evidence obtained in the previous round in response to this reviewer.'));
C.push(label('Changes'));
C.push(item('**Title**, **abstract**, and **Section 1.3** (new Scope paragraph).'));

C.push(H('Comment 8'));
C.push(comment('Concerning the fundamental question of whether the transfer of reliability engineering is valid, the revised manuscript offers no methodological argumentation whatsoever. The authors analogise the performance degradation of physical devices with the knowledge staleness of LLMs through a common "degradation index".'));
C.push(label('Response'));
C.push(P('Section 3.4 already defined the degradation index as the expected error rate over the query distribution, rather than by analogy with physical wear, and stated the three conditions under which staleness and forgetting add exactly. Table 17 measures the effect of relaxing one of them. We agree, however, that the manuscript did not state the argument for the transfer itself. We have added a paragraph at the end of Section 3.4 that states:'));
C.push(item('**What carries over.** Degradation is a shock-driven, monitored, non-decreasing process. Maintenance reduces it imperfectly at a cost. The decision trades running degradation cost against lumpy maintenance cost. Each element has a measured counterpart (Tables 11 and 12).'));
C.push(item('**What does not carry over.** A language model does not wear with use or age, so the shock process belongs to the environment and must be estimated from it. Repair can damage the system elsewhere; this is the forgetting term, which classical imperfect-repair models lack.'));
C.push(item('**Where the transfer can fail.** The paragraph points to the sections that treat these cases (Section 6.5 and Table 17).'));
C.push(label('Changes'));
C.push(item('**Section 3.4**: new paragraph "What carries over from reliability engineering, and what does not."'));

C.push(H('Originality point 1 (model scale and title)'));
C.push(comment('The title reads "Deployed Large Language Models", whereas the experimental models are Pythia-70M/-160M/-410M and Qwen2.5-0.5B […]. A model of this scale plainly does not possess the cost structure, forgetting behaviour and engineering constraints of a deployed large model.'));
C.push(label('Response'));
C.push(P('We agree. The title has been changed, and the new Scope paragraph of Section 1.3 states exactly this limitation (see Comment 7). The cost model of Section 3.5 is stated per parameter and token and therefore applies at any scale; the measured effectiveness and forgetting do not, which Section 10.5 also states.'));

C.push(H('Originality point 2 (established theory)'));
C.push(comment('Degradation processes, control-limit policies and update-reward optimisation constitute established theory; the work in this paper consists in filling LLM-specific quantities into an existing template.'));
C.push(label('Response'));
C.push(P('We agree that these components are established, and Section 1.3 says so in its first sentence. What the paper adds is not a list of filled-in quantities. Describing a language model requires extending the template in ways it does not anticipate (see Comment 7), and these extensions have consequences that the template alone does not predict, such as the escalation induced by accumulated forgetting. Applying established reliability methods to a new class of systems, together with the domain-specific results this requires, is in our view within the scope of *Electronics*.'));

C.push(H('Originality point 3 (benefit of the framework)'));
C.push(comment('As the authors themselves demonstrate, the benefit contributed by the decision framework in the main experiments is negligible; the only finding shown to be effective is the known fact that LoRA is cheaper than full fine-tuning.'));
C.push(label('Response'));
C.push(P('Please see Comment 1. The finding is not that LoRA is cheaper, which holds in every configuration. It is that LoRA is the right choice only where its measured effectiveness justifies it, which is the case in only three of the eight configurations of model and world. In addition, repeated LoRA accumulates forgetting on the real model, which erodes its advantage over repeated updates. Neither is known before measurement.'));

C.push(H('Originality point 4 (size of the real data)'));
C.push(comment('Beyond the synthetic facts, the real data comprise only 435 time-varying facts and 670 changes; the sample size is disproportionate to "deployment-level" conclusions, and the number of change events is too small to support the fitting of hazard-rate shapes and the comparison of policies.'));
C.push(label('Response'));
C.push(P('We agree that the real data do not support deployment-level conclusions, and the revised title and Scope paragraph no longer claim them. The real facts are used to measure staleness, retrieval coverage, and mechanism effects, with 95% confidence intervals and paired tests over five seeds. The fitted shape serves only to place one real case within the cross check of Section 8.3, and under that shape we now state that the hazard-rate result has negligible practical value (Comment 6). No policy comparison rests on the fitted shape.'));

C.push(H('Originality point 5 (abstract)'));
C.push(comment('The abstract is packed with an excessive number of formula symbols and is poorly readable. It should present the problem, the method and the main conclusions rather than listing symbols.'));
C.push(label('Response'));
C.push(P('The abstract of the revised manuscript contains no formula symbols. It presents, in order, the problem (models degrade as the world drifts but are maintained by fixed calendars), the method (maintenance scheduling with forgetting and retrieval), the measurements, and the main conclusions. In this round we have further simplified it by replacing the list of model names with "four small pretrained language models (70M–0.5B parameters)". The full abstract now reads:'));
C.push(quote('Large language models (LLMs) degrade as the world drifts away from their training data, yet are maintained by fixed calendars. This paper casts LLM maintenance as a stochastic maintenance-scheduling problem. Staleness is a shock-and-wear process, forgetting a Fisher-weighted imperfect repair, and scheduling an average-cost Markov decision process; retrieval-augmented generation (RAG) is a compensator and an action. A square-root law links update cost, drift, and interval. We measure the inputs on four small pretrained language models (70M–0.5B parameters) over five seeds, on synthetic facts and 435 time-varying real facts with 670 recorded changes from Wikidata (2020–2024), scored by error on drifting and unchanging facts. Staleness grows nearly linearly; RAG covering 60% of facts absorbs 56–58% of synthetic drift but 11–59% of real drift, by model; low-rank adaptation matches full fine-tuning for some models at half the cost; a localized edit increases error. In closed loop, choosing the mechanism lowers cost by 24–34% where adaptation works; given the mechanism, the closed-form threshold and tuned cost-aware rules come within 1% of the optimal policy, which gains 8% only under bursty drift. Retraining a real model shows that repeated low-rank adaptation accumulates forgetting, which, once modeled, makes the optimal policy escalate to full fine-tuning.'));

C.push(P('We thank the reviewer again. The changes of this round make the scope of the evidence explicit in the title, the abstract, and the introduction, and they state the practical weight of each result where the result is presented.', { spacing: { before: 240, after: 140 } }));
C.push(P('Sincerely,', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));
C.push(P('Ook Lee (corresponding author) and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));
C.push(P('Department of Information Systems, Hanyang University, Seoul 04763, Republic of Korea', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));

const doc = new Document({
  creator: 'Ook Lee and Hannah Park',
  title: 'Response to the Reviewer (Third Round)',
  styles: { default: { document: { run: { font: FONT, size: 22 } } } },
  numbering: { config: [{ reference: 'bullets', levels: [{ level: 0, format: 'bullet', text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 567, hanging: 284 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1304, bottom: 1304, left: 1304, right: 1304 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18 })] })] }) },
    children: C,
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2], b); console.log('ok'); });
