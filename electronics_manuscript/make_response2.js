// Builds response_to_reviewer2.docx. Usage: node make_response2.js response_to_reviewer2.docx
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
C.push(new Paragraph({ children: [new TextRun({ text: 'Response to Reviewer 2', bold: true, size: 32 })], alignment: AlignmentType.CENTER, spacing: { after: 200 } }));
C.push(P('**Manuscript:** A Stochastic Maintenance-Scheduling Framework for Deployed Large Language Models (previously titled "... A Stochastic Optimal-Control Framework for Retraining Scheduling, Knowledge Retention, and Alignment Preservation")', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Journal:** *Electronics* (MDPI)', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Authors:** Ook Lee and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));

C.push(P('We thank the reviewer for the careful summary of our work and for the critical comments, which identified the most important gap in the original submission: the scheduling policy itself had not been evaluated. In response, we have added a closed-loop evaluation of the policy against calendar-based and drift-alarm baselines (new Section 8.5 and Tables 10 and 11) and formulated retrieval as an action in the decision problem. We have also changed the title, no longer present the "safer mechanisms" result as a main novelty, and updated the references. In response to another reviewer, we have also rebuilt and extended the case study of Section 8.4, which now uses four pretrained models of two architectures, a second world of 435 real facts with their recorded changes from Wikidata, and five random seeds. The closed-loop evaluation requested here is calibrated to these measurements, for all eight combinations of model and world. Each comment is reproduced below in italics, followed by our response and the changes made.'));
C.push(P('**Note on numbering.** Numbers below refer to the revised manuscript. Relative to the version reviewed, the revision adds Table 1 (Section 2.6), Section 5.5 with Equation (18) and Table 4, Section 8.5 with Tables 10 and 11, and Appendix A. The original Table 6 is therefore now Table 9, and the original Section 8.5 (Summary of Findings) is now Section 8.6.'));

// ---------------------------------------------------------------- Comment 1
C.push(H('Comment 1'));
C.push(comment('The claim that safer update mechanisms should be used more frequently, rather than less frequently, is presented as a counter-intuitive core prediction, but it is in fact an intuitive expectation that is widely recognized. Strict theorem conditions, numerical verification, and experimental evidence are required; otherwise, it should not be presented as a main novelty.'));
C.push(label('Response'));
C.push(P('We agree that the direction of this result matches practitioners’ intuition, and we no longer present it as counter-intuitive or as a main novelty. It has been removed from the list of novelties in the Introduction, from the abstract, and from the main results listed in the Conclusions. Section 5.4 now states explicitly that the result agrees with intuition.'));
C.push(P('We have kept the result as a modeling result with stated conditions, because what the model adds is the size of the effect and the conditions under which it holds. The conditions are now explicit: the mean-path approximation of Section 4.2, α, γ > 0, and β ≥ 0. Under these conditions, the closed form (18) shows that the optimal interval decreases as effectiveness ρ decreases, and as forgetting G decreases whenever the one-off cost of forgetting β is positive; with β = 0, forgetting does not change the interval. We corrected Section 5.4, which had stated the G-dependence without this condition. The numerical verification in the new Section 5.5 and Table 4 shows that this frequency result is robust, but that the *preference* for a safer mechanism is not. A forgetting-free mechanism beats full retraining with forgetting G_{A} = 1 only if it removes at least 81% of the degradation per application (51% if it costs half as much); below that, the preference reverses.'));
C.push(P('We do not have experimental evidence that isolates this specific prediction beyond the case study. In line with the reviewer’s recommendation, we therefore present it as a conditional modeling result rather than as a main contribution.'));
C.push(label('Changes'));
C.push(item('**Section 1.3**: the novelty paragraph no longer calls the prediction counter-intuitive. The first novelty is now "the identification of update-induced forgetting with imperfect-repair damage that is charged both once and as a flow, which makes the long-run cost of forgetting explicit and gives the conditions, including partial effectiveness (Section 5.5), under which a safer mechanism should be preferred."'));
C.push(item('**Section 5.4**: "This agrees with practitioners’ intuition; what the model adds is the size of the effect and the conditions under which it holds."'));
C.push(item('**Section 5.5** (new) and **Table 4**: conditions, closed form (18), and break-even effectiveness at which the preference reverses.'));
C.push(item('**Abstract and Conclusions**: the result is no longer listed among the main findings.'));

// ---------------------------------------------------------------- Comment 2
C.push(H('Comment 2'));
C.push(comment('RAG is placed outside the action set as a compensator, but RAG corpus maintenance, retriever updates, and retrieval errors also involve costs and risks. Please explain why RAG is not included in the action set, and avoid artificial simplification for the purpose of obtaining closed-form conditions.'));
C.push(label('Response'));
C.push(P('We agree, and we have now included retrieval in the action set. The original reason for treating it separately was that retrieval acts differently from parametric updates. It does not remove degradation already accumulated in the parameters; it lowers the rate at which new staleness registers. We accept, however, that keeping it outside the action set was a simplification. It also hid exactly the costs and risks the reviewer mentions.'));
C.push(P('Section 6.1 now gives both formulations. In the joint formulation, the decision to keep the store current is taken at every epoch together with the parametric action, so the action set becomes A × {retrieval on, retrieval off}. Corpus upkeep and retriever maintenance enter the one-step cost, and retrieval errors enter the transition kernel as additional staleness. The new Section 8.5 solves this joint problem with the measured parameters, and the results confirm the reviewer’s concern:'));
C.push(item('**The joint formulation is better.** At an upkeep cost equal to the break-even value of condition (25), where the outer decision is indifferent, including retrieval in the action set lowers the average cost by 5.9–6.3% in the synthetic world and 3.3–4.3% in the Wikidata world (Qwen2.5-0.5B, the model whose retrieval absorption and LoRA effectiveness are highest). At half that upkeep, it lowers the cost by 1.2–1.9% and 0.1–0.5%.'));
C.push(item('**Retrieval errors matter.** If misretrieved evidence adds error events at 10% of the drift rate while the store is on, keeping retrieval always on becomes worse than no retrieval (43.8 against 41.7 cost units per day). The joint policy, which can switch the store off, still gains (40.4).'));
C.push(P('The closed-form conditions (25) and (26) are retained only as a quick screening test, and the text now states that they are conservative: retrieval can pay off even where they fail.'));
C.push(label('Changes'));
C.push(item('**Section 6.1**: the paragraph on retrieval is rewritten. It now presents the outer and joint formulations and how upkeep, retriever maintenance, and retrieval errors enter the joint one.'));
C.push(item('**Section 7.2**: condition (25) is described as sufficient but conservative, with a pointer to Section 8.5.'));
C.push(item('**Section 8.5** (new): numerical solution of the joint problem, including the retrieval-error case.'));

// ---------------------------------------------------------------- Comment 3
C.push(H('Comment 3'));
C.push(comment('The paper does not compare the proposed framework with any existing maintenance heuristic. The motivational claim that the framework is superior to calendar-based retraining and ad hoc judgment therefore lacks the most direct baseline.'));
C.push(label('Response'));
C.push(P('We agree, and the new Section 8.5 adds these baselines. With the measured parameters, the optimal policy is compared with:'));
C.push(item('calendar retraining every 7, 30, and 90 days;'));
C.push(item('calendar retraining at the best period found by search;'));
C.push(item('a drift-alarm trigger that retrains after k logged drift events, with the best k found by search;'));
C.push(item('the closed-form threshold of Equation (12).'));
C.push(P('To make the comparison fair, each baseline may use either LoRA or the full fine-tune, whichever is cheaper for the model. Each policy is simulated in 50 runs over at least 40 maintenance cycles (10 years with daily decisions in the synthetic world, 100 years with monthly decisions in the Wikidata world). The results (Tables 10 and 11) support the motivational claim against fixed calendars but also show its limits, which we now report:'));
C.push(item('**Fixed calendars are costly and fragile.** Weekly, monthly, and quarterly maintenance cost 2–220% more than the optimal policy in the synthetic world, and monthly, quarterly, and yearly maintenance 2–1240% more in the Wikidata world. Which calendar is least bad depends on the cost of error α and on the model.'));
C.push(item('**A well-tuned calendar is nearly optimal under steady drift.** For Qwen2.5-0.5B in the synthetic world, its best period (46, 25, and 14 days for α = 1, 3, 10) agrees with the square-root rule (45, 26, and 14 days). In all eight configurations it comes within 1.1% of the optimum. In this case the framework’s value lies in choosing the mechanism and setting the cadence.'));
C.push(item('**The same holds under real drift.** When the recorded monthly changes of the Wikidata world are replayed instead of Poisson arrivals, the best calendar costs 0.2–1.0% more than the optimal policy: at the time scale of the optimal interval (15–25 months), the bursts in real drift average out.'));
C.push(item('**Monitoring helps when drift is uneven on the time scale of the interval.** With the same mean drift rate but alternating busy and quiet periods of 10 and 25 days, the best calendar costs 2.9% (±0.6%) more than the optimal policy, and monthly maintenance 3.8% more.'));
C.push(P('We have revised the related statements accordingly. The paper now claims superiority over fixed, untuned calendars, and over tuned calendars only when drift is uneven on the time scale of the maintenance interval.'));
C.push(label('Changes'));
C.push(item('**Section 8.5** (new) and **Tables 10 and 11**: closed-loop comparison with calendar, drift-alarm, and closed-form baselines for all eight configurations, including a replay of real drift.'));
C.push(item('**Section 8.6** (seventh finding), **Section 9.2**, **Abstract**, and **Conclusions**: the baseline results and their limits.'));

// ---------------------------------------------------------------- Comment 4
C.push(H('Comment 4'));
C.push(comment('The title "Stochastic Optimal-Control Framework" is inconsistent with the content: the paper develops an average-cost MDP and relative value iteration (Sections 6.2 and 6.4), without continuous-time optimal control or derivation of a control law. It is recommended to change the title to "A Stochastic Maintenance-Scheduling Framework" or a title more consistent with the topic.'));
C.push(label('Response'));
C.push(P('We agree and have adopted the reviewer’s suggestion. We have also removed the remaining descriptions of the problem as an optimal-control problem. The term now appears only where it refers to prior work.'));
C.push(label('Changes'));
C.push(item('**Title**: "A Stochastic Maintenance-Scheduling Framework for Deployed Large Language Models". The title follows the reviewer’s suggestion, shortened further at the request of another reviewer.'));
C.push(item('**Abstract**: "as a constrained stochastic optimal-control problem" is replaced by "as a constrained stochastic maintenance-scheduling problem".'));
C.push(item('**Section 10.4 and Conclusions**: "optimal-control problems" and "stochastic control problem" are replaced by "scheduling problems" and "stochastic maintenance-scheduling problem".'));

// ---------------------------------------------------------------- Comment 5
C.push(H('Comment 5'));
C.push(comment('The most central problem is that the scheduling policy itself is never tested. Sections 8.2 and 8.3 are model self-computations with stylized parameters, and Section 8.4 measures only inputs. None of these sections substitutes the measured costs in Table 6 back into the decision problem in Section 6 to solve it and compare it with other policies. A small-scale closed-loop experiment should be added.'));
C.push(label('Response'));
C.push(P('We agree that this was the most important gap, and the new Section 8.5 closes it as the reviewer describes. For each of the eight combinations of model and world, the measured parameters of Section 8.4 are substituted into the MDP of Section 6:'));
C.push(item('the staleness growth per drift event and the share absorbed by retrieval (Table 8);'));
C.push(item('the fraction of the excess error each mechanism removes, from Table 6 [now Table 9];'));
C.push(item('their costs under the forward-inclusive accounting.'));
C.push(P('The MDP is solved by relative value iteration, and the resulting policy is run in closed loop in 50 runs against the baselines listed under Comment 3. Besides the comparison with other policies, the closed loop shows four things the input measurements alone could not:'));
C.push(item('**The measured menu screens itself.** The localized edit, which increases error in the extended case study, is never selected, which confirms numerically the screening argument after Proposition 1. In every configuration the optimal policy is a single threshold on one action: LoRA where it is effective (Qwen2.5-0.5B in both worlds and Pythia-410M in the synthetic world) and the full fine-tune elsewhere.'));
C.push(item('**The choice of mechanism matters most.** Where LoRA is effective, restricting the menu to the no-op and the full fine-tune raises the cost by 32–52%. This assumes that repeated LoRA updates keep their measured effect, which we state as untested.'));
C.push(item('**The closed-form threshold of Equation (12) is accurate.** It comes within 0.6% of the MDP optimum in every configuration.'));
C.push(item('**Retrieval as an action lowers cost by up to 6%** (see Comment 2).'));
C.push(P('We state one limitation explicitly in Sections 8.5 and 10.5. The closed loop is a simulation driven by the measured inputs, not a loop that retrains the real model at each decision. A closed loop with the real model remains future work.'));
C.push(label('Changes'));
C.push(item('**Section 8.5** (new, "Closed-Loop Evaluation of the Scheduling Policy") and **Tables 10 and 11**.'));
C.push(item('**Sections 8.1 and 8.4**: pointers to the closed-loop evaluation.'));
C.push(item('**Section 10.5**: the limitation stated above.'));

// ---------------------------------------------------------------- Comment 6
C.push(H('Comment 6'));
C.push(comment('The reference format is inconsistent, and there are many arXiv preprints, some of which are outdated. It is recommended to include the latest literature in the field to enhance authority and timeliness, such as 10.1016/j.eswa.2026.133831; the multi-dimensional joint optimization framework in 10.1109/JIOT.2026.3685201; and the real-time adaptive weight adjustment strategy in 10.1109/TCE.2026.3718874. Incorporating these works would not only enrich the methodological comparison but also better demonstrate the broader applicability of the proposed method.'));
C.push(label('Response'));
C.push(P('We have revised the reference list in three ways.'));
C.push(P('**Format.** All references now follow the MDPI style, and each reference with a DOI lists it. Every DOI was checked against Crossref or DataCite.'));
C.push(P('**Preprints replaced by published versions.** Four references cited as arXiv preprints have since been formally published, and we now cite the published versions:'));
C.push(item('Hoffmann et al., *Advances in Neural Information Processing Systems* 35 (2022);'));
C.push(item('Luo et al., *IEEE Transactions on Audio, Speech and Language Processing* 33 (2025);'));
C.push(item('Shi et al., *ACM Computing Surveys* 58 (2025);'));
C.push(item('Poenaru-Olaru et al., *Proceedings of ICT4S 2025*.'));
C.push(P('The remaining preprints (for example, the RAG survey of Gao et al. and the scaling-law study of Kaplan et al.) have no published version that we could find.'));
C.push(P('**Recent literature added.** We added six recent works, each cited where it bears on the argument:'));
C.push(item('Zhao, Chen, and Tang, a 2025 review of condition-based maintenance via Markov decision processes (*Front. Eng. Manag.*), cited with the CBM foundations of the framework (Section 1.1);'));
C.push(item('Yang et al., a 2025 survey of continual learning with foundation language models (*ACM Comput. Surv.*), Section 2.2;'));
C.push(item('Hu et al., *Knowledge in Superposition* (AAAI 2025), on the failure of lifelong knowledge editing, cited in Section 2.3 and in Section 8.4 as a limit on repeated edits;'));
C.push(item('Bagui et al., drift-triggered model retraining (*Future Internet*, 2025), cited with drift-triggered retraining in Section 2.4;'));
C.push(item('Xiong and Xie, *OPLoRA* (AAAI 2026), which shows that LoRA forgets when its updates interfere with the dominant singular directions of the pretrained weights, consistent with the forgetting we measure for LoRA on the smaller models (Section 8.4);'));
C.push(item('Roux et al., condition-based maintenance under imperfect condition monitoring as a POMDP (*Reliab. Eng. Syst. Saf.*, 2027), cited in Section 10.1 on noisy monitoring.'));
C.push(P('**Suggested references.** We read the three suggested papers carefully. They address real-time detection of extremely small objects in images (10.1016/j.eswa.2026.133831), secure UAV–satellite communication against eavesdropping (10.1109/JIOT.2026.3685201), and shared control of consumer service robots in smart homes (10.1109/TCE.2026.3718874). We could not identify a methodological or topical connection between these works and the maintenance of deployed language models, and citing them would not support any statement in the paper. We have therefore not included them, and have added the recent works listed above instead, which bear directly on the methods and claims of the paper.'));
C.push(label('Changes'));
C.push(item('**References**: four entries updated to published versions, six entries added (37 references in total), all renumbered in order of first citation.'));
C.push(item('**Sections 1.1, 2.2, 2.3, 2.4, 8.4, 8.5, and 10.1**: citations of the added works.'));

C.push(P('We thank the reviewer again. The closed-loop evaluation in particular has substantially strengthened the paper, both by testing the policy and by showing where its advantage over simpler heuristics is large and where it is small.', { spacing: { before: 240, after: 140 } }));
C.push(P('Sincerely,', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));
C.push(P('Ook Lee (corresponding author) and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));
C.push(P('Department of Information Systems, Hanyang University, Seoul 04763, Republic of Korea', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));

const doc = new Document({
  creator: 'Ook Lee and Hannah Park',
  title: 'Response to Reviewer 2',
  styles: { default: { document: { run: { font: FONT, size: 22 } } } },
  numbering: { config: [{ reference: 'bullets', levels: [{ level: 0, format: 'bullet', text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 567, hanging: 284 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1304, bottom: 1304, left: 1304, right: 1304 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18 })] })] }) },
    children: C,
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2], b); console.log('ok'); });
