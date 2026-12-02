// Builds response_round2_reviewer3.docx. Usage: node make_response_round2c.js response_round2_reviewer3.docx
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
C.push(new Paragraph({ children: [new TextRun({ text: 'Response to Reviewer 3 (Second Round)', bold: true, size: 32 })], alignment: AlignmentType.CENTER, spacing: { after: 200 } }));
C.push(P('**Manuscript:** electronics-4717002, "A Stochastic Maintenance-Scheduling Framework for Deployed Large Language Models"', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Journal:** *Electronics* (MDPI)', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Authors:** Ook Lee and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));

C.push(P('We thank the reviewer for the careful second review and for recognizing the improvements. We have addressed every point. The main changes are:'));
C.push(item('**Public replication package.** It is deposited on Zenodo and linked in the Data Availability Statement.'));
C.push(item('**Real closed loop with existing policies.** A closed loop that retrains a real model in sequence, compared with existing maintenance policies (new Section 8.6).'));
C.push(item('**Fisher-information validation.** The predicted forgetting is compared with the measured forgetting for every update.'));
C.push(item('**LoRA-with-replay control.** LoRA is trained on the same data as the full fine-tune.'));
C.push(item('**Statistics.** 95% confidence intervals for all key metrics and paired statistical tests.'));
C.push(item('**Corrections and clarifications.** We corrected the percentages and clarified the limitations and the dataset size.'));
C.push(P('Each comment is reproduced below in italics, followed by our response and the changes made.'));
C.push(P('**Note on numbering.** Numbers below refer to the revised manuscript. New tables have been added, so the former Tables 8, 9, 10, and 11 cited by the reviewer are now Tables 11, 12, 15, and 16. The replay control is Table 13, the measured-inputs table Table 14, and the real closed loop (new Section 8.6) Table 18. The former Section 8.6 (Summary of Findings) is now Section 8.7.'));

// ---------------------------------------------------------------- Comment 1
C.push(H('Comment 1'));
C.push(comment('In response to my previous Comment 6, the authors stated that the source code and datasets had been shared through GitHub and Zenodo. However, no repository links are provided in the Data Availability Statement. The source code, datasets, configuration files, and experimental results should be made publicly available, and the corresponding repository links should be included in the manuscript.'));
C.push(label('Response'));
C.push(P('The reviewer is right, and we apologize. Our previous response described the repository as already public, but the links had not been inserted in the manuscript, and the deposit had not yet been made. This was an error on our part. The replication package is now openly available on Zenodo:'));
C.push(item('**Persistent DOI (all versions, resolves to the latest):** https://doi.org/10.5281/zenodo.24738216'));
C.push(item('**Version DOIs:** version 2 (current, matching the revised manuscript), https://doi.org/10.5281/zenodo.24740260; version 1, https://doi.org/10.5281/zenodo.24738217. Version 2 adds the control runs and the real closed loop of this revision.'));
C.push(P('Both DOIs are given in the Data Availability Statement. The package contains:'));
C.push(item('**Code.** All code for the 40 case-study runs, the real closed loop, the control runs, and every analysis.'));
C.push(item('**Data.** The Wikidata dataset and the raw SPARQL results from which it is built, so it can be rebuilt without querying Wikidata.'));
C.push(item('**Configuration.** All hyperparameters, defined in one file and recorded in every result file, and the package versions.'));
C.push(item('**Results.** The per-run result files of every experiment, and a single script that reproduces every number, table, and figure of the paper.'));
C.push(item('**Documentation.** A README that maps each file to the tables and figures it produces.'));
C.push(P('The code is released under the MIT license and the data and results under CC BY 4.0.'));
C.push(label('Changes'));
C.push(item('**Data Availability Statement**: Zenodo DOIs.'));
C.push(item('**Appendix A.5**: the single reproduction pipeline.'));

// ---------------------------------------------------------------- Comment 2
C.push(H('Comment 2'));
C.push(comment('The closed-loop evaluation in Section 8.5 relies on simulations rather than actual model updates. The proposed maintenance policy should be evaluated through sequential updates on at least one LLM and compared with existing maintenance policies.'));
C.push(label('Response'));
C.push(P('We agree that this was the most important gap, and we have closed it with a new experiment (Section 8.6, Table 18). Qwen2.5-0.5B is deployed in the synthetic world and evaluated every day for 150 days against the current state of the world, with three drift events per day. Each policy observes the measured excess error and decides whether to update. The chosen update is then actually trained, and LoRA adapters are merged into the weights after each update, so successive updates act on the model left by the previous ones. Every policy starts from the same deployed model and is run with three seeds. Thresholds and periods are taken from the simulation; nothing is tuned on the real loop.'));
C.push(P('Eight policies are compared:'));
C.push(item('**Existing maintenance policies.** The periodic (CARA-P) and staleness-threshold (CARA-T) rules of Mahadevan and Mathioudakis, which correspond to our calendar and threshold policies; the rent-or-buy rule (untuned cumulative-staleness CARA-CT), which updates when the staleness cost accumulated since the last update reaches the update cost; and a drift alarm that updates after 60 logged drift events, the setting tuned in Section 8.5.'));
C.push(item('**Our policies.** The full-fine-tune threshold policy; the LoRA threshold policy with a two-day delay and 20% update failures; the escalation policy derived from the extended MDP; and the LoRA threshold policy with LoRA trained with replay (the control of Comment 4).'));
C.push(P('The results (cost per day, mean over three seeds, standard deviation in parentheses) are:'));
C.push(item('**Calendar (CARA-P) 34.0 (1.8); drift alarm 34.3 (3.1); threshold (CARA-T) 36.4 (2.4); LoRA with replay 36.7 (4.0).** These are the cheapest over 150 days, and their differences are within the seed-to-seed spread.'));
C.push(item('**Escalation 38.9 (2.4); rent-or-buy (CARA-CT) 41.5 (7.3); delayed and failing updates 42.6 (1.8); full fine-tune 44.5 (5.1).**'));
C.push(P('The experiment yields three findings that the simulation alone could not.'));
C.push(item('**Repeated LoRA does not keep its effect.** Each LoRA update without replay adds about 2.1 percentage points of retention error, which later LoRA updates do not remove. After five or six updates the retention error has risen from 0.7–3.3% to 11–17%, and the share of the excess error an update removes falls from about 1.0 to 0.8 (0.6 at the tenth update of the rent-or-buy policy). LoRA with replay keeps both its effectiveness and its retention error at zero, at 29% more cost per update.'));
C.push(item('**The model predicts the real costs once forgetting is included.** The simulation with constant update effects underpredicts the real costs by 5–11%. With the measured accumulated forgetting added, it predicts the real cost within 6% for seven of the eight policies. The exception is the rent-or-buy rule, whose frequent small updates forget less per update.'));
C.push(item('**The proposed policy changes, and the change is confirmed on the real model.** With accumulated forgetting in the state, the optimal policy of the extended MDP escalates: LoRA for three updates, then a full fine-tune. This policy was derived before the run and predicted to cost 37.2 per day over the 150 days. On the real model it cost 38.9, applied the full fine-tune at the fourth update in every seed as planned, and left 2.7% retention error, against 6.7–13.1% for the policies that use LoRA without replay.'));
C.push(P('We report the comparison with existing policies as it came out. Over 150 days the simple calendar, drift-alarm, and threshold rules are as cheap as any policy, and the escalation policy costs 6–14% more. Their low cost is borrowed from the future, however: they leave a growing retention error behind. Run for 1500 days, the simulation with accumulated forgetting gives 40.3 per day for the escalation policy and 39.5 for LoRA with replay. It gives 47.1 for full fine-tuning and 73–75 for the calendar and drift alarm with unreplayed LoRA. The threshold and rent-or-buy rules with unreplayed LoRA break down, because forgetting alone eventually reaches their triggers.'));
C.push(P('The limitations are stated in the revised section. The loop covers one model in one world with three seeds and 150 days. The long-horizon ranking rests on the simulation, which the real loop confirms over 150 days but not beyond. The existing policies are run with our update menu rather than in the systems for which they were proposed.'));
C.push(label('Changes'));
C.push(item('**Section 8.6** (new) and **Table 18**: the real closed loop with sequential updates, including existing policies.'));

// ---------------------------------------------------------------- Comment 3
C.push(H('Comment 3'));
C.push(comment('The Fisher-information-based forgetting model proposed in Section 5 has not been experimentally validated. The theoretically predicted forgetting values should be compared with the experimentally measured values.'));
C.push(label('Response'));
C.push(P('We agree that the model needed a direct test, and we ran one (Section 8.4). In 40 additional runs (four models, two worlds, five seeds), we computed the gradient g and the diagonal empirical Fisher information F of the static-suite loss at the deployed parameters. The static-suite loss is the mean summed negative log-likelihood of the correct values of the retained facts. For each of the 320 updates, we compared the predicted forgetting ½ΔᵀFΔ of Equation (14) with the measured increase of the static-suite loss, where Δ is the actual parameter displacement of the update.')); C.push(P('The result does not support the quadratic model as a quantitative predictor for updates of this size, and we report it as such:')); C.push(item('**Updates that do not train on the retained facts (localized edit and LoRA).** The prediction orders forgetting correctly across models and worlds (Spearman correlation 0.55 over 160 updates). Within a configuration, however, it orders forgetting only weakly (between −0.56 and 0.66), and it underestimates the magnitude by about three orders of magnitude (median ratio of predicted to measured forgetting 0.0013).')); C.push(item('**Updates that replay the retained facts (LoRA with replay and full fine-tuning).** The measured static loss decreases, while the quadratic term predicts an increase. Adding the first-order term gᵀΔ, which the expansion drops by assuming the deployed model is at a minimum of the old loss, restores the sign in 80% of these updates and a rank correlation of 0.51.')); C.push(P('The explanation is that a fine-tuning displacement lies far outside the region in which a second-order expansion around the deployed parameters is accurate, and the deployed model is not at a minimum of the loss on the retained facts. We have revised the paper accordingly:')); C.push(item('Section 5.1 now states that the expansion is local and that Section 8.4 finds it inaccurate, even in order of magnitude, for fine-tuning updates.')); C.push(item('The quadratic form is retained only as a model of the geometry of forgetting, that is, which directions of displacement forget most, which is what the Pareto-frontier argument of Section 5.3 uses.')); C.push(item('Forgetting enters the scheduling problem only as a measured quantity, and all scheduling results use measured forgetting, which we now state explicitly.')); C.push(item('The contribution statement and the summary of findings were revised in the same way.')); C.push(P('We thank the reviewer for asking for this test. It corrected an overstatement in the earlier version.'));
C.push(label('Changes'));
C.push(item('**Section 8.4**: predicted against measured forgetting; **Section 5.1**: the expansion stated as local; **Section 1.3 and Section 8.7**: revised accordingly.'));

// ---------------------------------------------------------------- Comment 4
C.push(H('Comment 4'));
C.push(comment('LoRA is trained exclusively on dynamic facts, whereas full fine-tuning uses both dynamic and static facts. Control experiments using LoRA with replay should be conducted to determine the impact of differences in training data on forgetting.'));
C.push(label('Response'));
C.push(P('We agree, and we ran the control in the same 40 additional runs, with a fourth mechanism: LoRA trained on the same data as the full fine-tune (the current dynamic facts and the static facts), with the same adapter configuration, learning rate, and epochs as LoRA (Section 8.4, Table 13). The difference in training data explains LoRA’s forgetting:')); C.push(item('**Forgetting disappears with replay.** The change in retention error falls from between −0.1 and +2.6 percentage points to between −3.3 and −0.7 in seven of the eight configurations. The direction is the same in all seven, and the reduction is significant after Holm correction where LoRA forgets most (Pythia-70M and Pythia-160M in the synthetic world, adjusted p = 0.03 and 0.04). The exception is Pythia-160M in the Wikidata world, where the spread across seeds is large.')); C.push(item('**Effectiveness does not suffer.** Except for that same configuration, LoRA with replay removes at least as much error as LoRA alone (significantly more in four configurations). It removes as much as the full fine-tune in five of the eight configurations (Holm-adjusted p ≥ 0.15); the exceptions are Pythia-70M in the synthetic world and the two smallest models in the Wikidata world.')); C.push(item('**It costs more.** Replay processes the static facts too, so it costs 548–670 units under the forward-inclusive accounting, against 346–523 for LoRA alone and 1000 for the full fine-tune.')); C.push(P('Replay therefore turns LoRA into a mechanism that forgets as little as the full fine-tune at about 60% of its cost, and, for the larger models, with nearly the same effectiveness. This control also bears on the real closed loop of Comment 2, where LoRA without replay accumulated forgetting over repeated updates; we included LoRA with replay there as well.'));
C.push(label('Changes'));
C.push(item('**Section 8.4** and **Table 13**: the LoRA-with-replay control.'));

// ---------------------------------------------------------------- Comment 5
C.push(H('Comment 5'));
C.push(comment('The Abstract has been revised in response to my previous Comment 8. However, the reported cost reduction of 2–1240% is mathematically incorrect. All percentage-based cost comparisons throughout the manuscript should be corrected based on the results presented in Tables 10 and 11.'));
C.push(label('Response'));
C.push(P('We agree, and thank the reviewer for catching this. A cost reduction cannot exceed 100%. The figures in Tables 10 and 11 [now Tables 15 and 16] are excess costs of each policy relative to the optimal policy, and we had turned them into "reductions" incorrectly.'));
C.push(P('We have checked every percentage comparison in the manuscript and now use one convention throughout. A policy’s cost is reported as a percentage more than the optimal policy’s cost; a reduction is reported only as a fraction of the larger cost, so it cannot exceed 100%. In particular:'));
C.push(item('**Fixed calendars.** The former "2–1240% less than fixed calendars" is replaced by "fixed calendars cost up to 269% (synthetic world) and 1808% (Wikidata world) more than the optimal policy". This figure no longer appears in the abstract.'));
C.push(item('**Mechanism choice.** The former "the optimal policy costs 32–52% less than full fine-tuning alone" is corrected. A policy restricted to full fine-tuning costs 32–52% more than the optimum; equivalently, choosing the mechanism lowers the cost by 24–34%.'));
C.push(P('Both statements are now given in this form in the abstract, Section 8.5, the Summary of Findings, and the Conclusions.'));
C.push(label('Changes'));
C.push(item('**Abstract, Sections 8.5 and 8.7, Section 9.2, and Conclusions**: all percentage comparisons corrected.'));

// ---------------------------------------------------------------- Comment 6
C.push(H('Comment 6'));
C.push(comment('The confidence intervals requested in my previous Comment 5 have not been reported for all key experimental metrics. The 95% confidence intervals should be provided for staleness slope, error removed, and retention change in Tables 8 and 9. Performance comparisons between methods should also be supported by appropriate statistical analyses.'));
C.push(label('Response'));
C.push(P('We agree. The confidence intervals and the comparisons are now reported as follows.'));
C.push(item('**Tables 8 and 9 [now Tables 11 and 12].** They now report the mean and the Student-t 95% confidence interval over the five seeds for the staleness slope (with and without retrieval), the absorbed share, the error removed, and the change in retention error.'));
C.push(item('**Comparisons between mechanisms.** These are now tested with paired t-tests over seeds, with Holm correction across the eight configurations. The error removed by LoRA and by the full fine-tune does not differ significantly for Qwen2.5-0.5B in either world or for Pythia-410M in the synthetic world (adjusted p = 0.08–0.80). LoRA removes significantly less error for Pythia-70M in the synthetic world and for all three Pythia models in the Wikidata world (adjusted p ≤ 0.02). The localized edit’s effect differs significantly from zero only for Pythia-70M in the Wikidata world, where it adds error (adjusted p = 0.049).'));
C.push(item('**Closed-loop simulation.** Comparisons in Tables 15 and 16 use common random numbers over 50 runs, and the 95% confidence intervals of the excess costs are given in the table notes (within ±0.6 percentage points for the policies compared with the optimum, within ±4.3 for fixed calendars and mis-set thresholds).'));
C.push(item('**Real closed loop.** Results are given as mean and standard deviation over the three seeds, together with the simulation’s prediction from 5000 runs; the text notes where differences are within the seed-to-seed spread.'));
C.push(label('Changes'));
C.push(item('**Tables 11 and 12**: mean (95% confidence interval) for all key metrics.'));
C.push(item('**Section 8.4**: paired tests with Holm correction.'));

// ---------------------------------------------------------------- Comment 7
C.push(H('Comment 7'));
C.push(comment('Tables 10 and 11 indicate that the cost advantage of the proposed approach over optimized calendar-based and drift-alarm policies is relatively limited under certain conditions. This finding should be discussed more clearly and objectively.'));
C.push(label('Response'));
C.push(P('We agree, and the revised Section 8.5 now states this finding directly, in the abstract as well. We also added the published cost-aware retraining policies of Mahadevan and Mathioudakis (CARA-T, CARA-CT, CARA-P), at the request of another reviewer. The discussion now separates where the framework’s advantage lies from where it does not:'));
C.push(item('**Limited advantage under steady drift.** Given the update mechanism, the tuned calendar, the tuned drift alarm, and the tuned CARA policies all come within 0.6% of the optimal policy, and an untuned cumulative-cost rule within 0.4%. Under steady drift, the structure of the optimal policy therefore adds little over a well-tuned cost-aware rule.'));
C.push(item('**Tuning needs history.** Tuned on one year (synthetic world) or five years (Wikidata world) of history, CARA-T costs on average 0.4–2.5% more than the optimum, and up to 9.5% more.'));
C.push(item('**Where the advantage lies.** First, choosing the mechanism: a single-mechanism policy costs 32–52% more where LoRA is effective. Second, setting the threshold value: a threshold off by a factor of two costs 20–27% more. Third, the cases where the state carries information beyond the excess error. Under bursty drift, the regime-aware policy costs 8.4% less than the best cost-aware rule. With the forgetting that accumulates over repeated LoRA updates in the real loop, the optimal policy escalates to full fine-tuning and costs 14% less than full fine-tuning alone.'));
C.push(item('**The same holds in the real closed loop (Comment 2).** Over 150 days, the existing calendar, threshold, and drift-alarm rules are as cheap as any policy. The advantage of escalation (or of replay) appears in the retention error those rules leave behind, and so in the long-run cost.'));
C.push(P('The abstract now reads: "given the mechanism, the closed-form threshold and tuned cost-aware retraining rules come within 1% of the optimal policy, which gains 8% only under bursty drift."'));
C.push(label('Changes'));
C.push(item('**Abstract, Section 8.5 (third result), Section 8.7, and Conclusions**: the limited advantage stated explicitly, with the conditions under which it is larger.'));

// ---------------------------------------------------------------- Comment 8
C.push(H('Comment 8'));
C.push(comment('In Section 8.4, some models fail to achieve the target initial accuracy of 95%. The impact of differences in initial performance on staleness, forgetting, and update effectiveness should be evaluated.'));
C.push(label('Response'));
C.push(P('We agree and have evaluated it in two ways (Section 8.4).'));
C.push(P('**Excluding the runs.** Five of the 40 runs reached the 150-epoch cap without meeting the 95% criterion, all in the synthetic world: four for Pythia-70M (deployed accuracy 76–94%) and one for Pythia-160M (85%). Excluding them changes the staleness slopes of the two models by at most 0.014 percentage points per day and the absorbed shares by at most 0.024, and leaves the signs of all mechanism effects unchanged.'));
C.push(P('**Correlation across runs.** Within each world, we removed model means and correlated the lowest deployment accuracy with each quantity across the 20 runs:'));
C.push(item('**Update effectiveness depends on it.** A lower deployed accuracy goes with more error removed by LoRA and by the full fine-tune in the synthetic world (r = −0.85 and −0.75, p < 0.001). This is because an update also corrects facts that the deployed model had not learned. The effectiveness ρ used in the closed loop is measured against the floor reached by the full fine-tune and is therefore less affected.'));
C.push(item('**Retrieval and forgetting do not.** The deployed accuracy is not significantly related to the absorbed share or to the forgetting caused by LoRA in either world (|r| ≤ 0.20, p ≥ 0.39).'));
C.push(item('**Staleness depends on it only in the Wikidata world.** There, a higher deployed accuracy goes with a steeper staleness slope (r = 0.57, p = 0.008), since a model that knows more facts has more to lose when they change. In the synthetic world the relation is not significant (r = 0.38, p = 0.10).'));
C.push(label('Changes'));
C.push(item('**Section 8.4**, paragraph "Screening rule and failed cases": the exclusion analysis and the correlations.'));

// ---------------------------------------------------------------- Comment 9
C.push(H('Comment 9'));
C.push(comment('The Wikidata dataset is limited to three relation types, and the evaluation protocol relies on selecting an answer from eight predefined candidates. The implications of these limitations for the generalizability of the results should be discussed.'));
C.push(label('Response'));
C.push(P('We agree. Section 10.5 now discusses both limitations explicitly.'));
C.push(item('**Three relations.** All three relations map an entity to a person whose identity changes at discrete times. Drift in other kinds of knowledge may have different arrival patterns and may be retrieved and learned differently: numerical facts that change continuously, relations with many simultaneous values, or knowledge that is not a fact at all, such as conventions, formats, and norms. The absorbed share in particular depends on how much the model already knows about the entities, which differs across domains.'));
C.push(item('**Eight candidates.** Choosing among eight candidates by log-probability makes errors unambiguous and comparable across models. However, it measures recognition rather than generation. Open-ended error rates are likely to be higher and noisier, and a retrieved note may help less when the model must produce the answer rather than recognize it.'));
C.push(P('We also state that the framework does not depend on either feature, since staleness, forgetting, and effectiveness can be measured with any scoring rule and evaluation suite. The numerical values reported in the paper, however, should be re-measured on the relations and scoring rule of the deployment at hand.'));
C.push(label('Changes'));
C.push(item('**Section 10.5**: new paragraph on the generalizability of the measured values.'));

// ---------------------------------------------------------------- Comment 10
C.push(H('Comment 10'));
C.push(comment('The Abstract reports 870 real-world facts, whereas Section 1.3 reports 435. The distinction between dynamic and static facts should be clarified, and the dataset size should be reported consistently throughout the manuscript.'));
C.push(label('Response'));
C.push(P('We agree and thank the reviewer. The Wikidata world contains 435 time-varying (dynamic) facts with 670 recorded changes, and 435 static facts (the inception years of the same entities) that serve as the retention suite, 870 facts in total. The manuscript now reports the dataset size consistently:'));
C.push(item('the abstract and Section 1.3 refer to "435 time-varying real facts";'));
C.push(item('Section 8.4 states both numbers and the total, and that "435 facts" refers to the time-varying facts throughout the paper;'));
C.push(item('Table A1 lists the dynamic and static facts separately.'));
C.push(label('Changes'));
C.push(item('**Abstract, Section 1.3, Section 8.4, and Table A1**: consistent reporting of the dataset size.'));

C.push(P('We thank the reviewer again. The comments led us to run the experiments that the earlier versions lacked: sequential updates of a real model, a direct test of the Fisher-information forgetting model, and a replay control. We believe the paper is now considerably stronger and its claims better supported.', { spacing: { before: 240, after: 140 } }));
C.push(P('Sincerely,', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));
C.push(P('Ook Lee (corresponding author) and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));
C.push(P('Department of Information Systems, Hanyang University, Seoul 04763, Republic of Korea', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));

const doc = new Document({
  creator: 'Ook Lee and Hannah Park',
  title: 'Response to Reviewer 3 (Second Round)',
  styles: { default: { document: { run: { font: FONT, size: 22 } } } },
  numbering: { config: [{ reference: 'bullets', levels: [{ level: 0, format: 'bullet', text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 567, hanging: 284 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1304, bottom: 1304, left: 1304, right: 1304 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18 })] })] }) },
    children: C,
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2], b); console.log('ok'); });
