// Builds response_round2_reviewer2.docx. Usage: node make_response_round2b.js response_round2_reviewer2.docx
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
C.push(new Paragraph({ children: [new TextRun({ text: 'Response to Reviewer 2 (Second Round)', bold: true, size: 32 })], alignment: AlignmentType.CENTER, spacing: { after: 200 } }));
C.push(P('**Manuscript:** electronics-4717002, "A Stochastic Maintenance-Scheduling Framework for Deployed Large Language Models"', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Journal:** *Electronics* (MDPI)', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Authors:** Ook Lee and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));

C.push(P('We thank the reviewer for a second careful reading and for comments that go to the heart of what the paper can claim. We have not tried to argue them away. Where the reviewer is right, we have changed the claims of the paper. Where a test was missing, we have run it. The main changes are:'));
C.push(item('**A closed loop with the real model** (new Section 8.6). Qwen2.5-0.5B is retrained at the times each policy selects over 150 days, with three seeds, including a variant with delayed and failed updates.'));
C.push(item('**Published baselines in the experiments.** The cost-aware retraining policies of Mahadevan and Mathioudakis (CARA-T, CARA-CT, CARA-P) are implemented and tuned on data independent of the evaluation, in all closed-loop comparisons (Tables 14 and 15).'));
C.push(item('**A restated central conclusion.** It now locates the practical value of the framework where the evidence puts it (Comment 1).'));
C.push(item('**New analyses.** These cover mechanisms that differ in all attributes at once (Section 5.5, Table 5 [new]), partial maintenance combined with clustered drift (Section 8.3, Table 10 [new]), and an independent verification of the relative value iteration (Section 8.3).'));
C.push(item('**Reproducibility.** Internal script names have been removed from the tables, and all numbers now come from a single reproduction pipeline.'));
C.push(P('**Note on numbering.** Numbers below refer to the revised manuscript. Relative to the version reviewed, the revision adds Table 5 (Section 5.5), Table 6 and Sections 7.3–7.4 (operational rule for retrieval, added for another reviewer), Table 10 (Section 8.3), Table 13 (Section 8.4), Table 16 (Section 8.5), and Section 8.6 with Table 17, as well as Equations (19) and (28). The former Tables 5–12 are therefore now Tables 7–9, 11, 12, 14, 15, and 18; in particular, the former Tables 9, 10, and 11 cited by the reviewer are now Tables 12, 14, and 15. The former Section 8.6 (Summary of Findings) is now Section 8.7.'));

// ---------------------------------------------------------------- Comment 1
C.push(H('Comment 1'));
C.push(comment('The central conclusion of the paper is seriously compromised. None of the eight measured configurations uses a graduated escalation; the closed-form threshold comes within 0.6 per cent of the full solution, and the best calendar comes within 0.1–1.1 per cent of the optimal policy. In other words, the decision process and the structural theorem together bring no additional benefit in practice, and the 32–52 per cent saving attributed in the abstract to the optimal policy derives in fact from a single cost-effectiveness comparison, namely replacing full fine-tuning with LoRA.'));
C.push(label('Response'));
C.push(P('We agree with the reviewer’s reading of our own results, and we have revised the central conclusion accordingly. Three statements in the revised paper make this explicit:'));
C.push(item('**No escalation with single-application measurements.** When each mechanism is measured after a single application, as in the 40-run case study, the optimal policy is a single threshold on one mechanism in every configuration. Graduated escalation appears there only off the operating path, and the policy costs exactly as much as the best single mechanism.'));
C.push(item('**The saving comes from mechanism choice.** The 32–52% saving is no longer attributed to "the optimal policy". The abstract and Section 8.5 now attribute it to the choice of mechanism. We also show that the published CARA policy, which has a single retraining action, costs 32–52% more for the same reason. What the framework contributes to that comparison is that it is made from measured effectiveness, cost, and forgetting under one objective, which single-mechanism retraining policies do not model.'));
C.push(item('**Given the mechanism, the policy structure adds little under steady drift.** The closed-form threshold is within 0.6% of the optimum and the untuned square-root calendar within 1.1%. The tuned CARA policies and drift alarm are within 0.6%, and an untuned cumulative-cost rule within 0.4%.'));
C.push(P('We do not, however, conclude that the decision process brings no benefit, because the revision also identifies when it does. The decision process adds value when its state carries information beyond the excess error:'));
C.push(item('**Accumulated forgetting (real closed loop).** Repeated LoRA updates accumulate forgetting in the real loop (Comment 2). With this in the state, the optimal policy escalates on its operating path, applying LoRA three times and a full fine-tune at the fourth update. It costs 14% less than full fine-tuning alone and half as much as the LoRA policy that ignores accumulated forgetting. Proposition 1’s graduated menu is thus used once mechanisms are measured over repeated application rather than once.'));
C.push(item('**Bursty drift.** Busy and quiet periods alternate with the same mean rate. The MDP solved for Poisson drift is then misspecified, and the cumulative-cost rules beat it by 10.7%. The MDP whose state includes the drift regime costs 18.2% less than the regime-blind MDP and 8.4% less than the best cost-aware rule. It maintains at 6.7 percentage points of excess error in quiet periods and waits until 23.6 in busy ones.'));
C.push(item('**Hazard-dependent drift.** The same "wait while the hazard is high" structure gives savings of 5.7–10.5% under clustered drift in Section 8.3, also with partial maintenance (Comment 5).'));
C.push(P('The revised abstract therefore reads:'));
C.push(quote('"... In closed loop, choosing the mechanism saves 32–52% where adaptation works; given the mechanism, the closed-form threshold and tuned cost-aware retraining rules come within 1% of the optimal policy, which gains 8% only under bursty drift. Retraining the real model confirms this ranking but shows that repeated low-rank adaptation accumulates forgetting."'));
C.push(label('Changes'));
C.push(item('**Abstract, Section 1.3, Section 8.5 (first to sixth results), Section 8.7, and Conclusions**: restated as above.'));
C.push(item('**Section 8.5**: the regime-aware MDP under bursty drift.'));

// ---------------------------------------------------------------- Comment 2
C.push(H('Comment 2'));
C.push(comment('The reviewer asked for a small-scale closed-loop experiment. What the authors provide is a simulation in which the measured parameters are substituted into the decision problem, not a loop in which the real model is retrained at the times the policy selects. The difference is substantial: the former cannot test whether repeated application of LoRA preserves its effect, and cannot test the robustness of the policy to real delays and failures.'));
C.push(label('Response'));
C.push(P('We agree, and we have now run the experiment the reviewer describes (new Section 8.6). The deployed Qwen2.5-0.5B model is evaluated every day against the current state of the synthetic world. Each policy decides from the measured excess error whether to act, and the chosen update is actually applied to the model. LoRA adapters are merged after each update, so repeated applications accumulate in the weights. Each policy runs for 150 days with three seeds, and the thresholds and period are taken from the simulation without any tuning on the real loop. The four policies are:'));
C.push(item('the threshold policy with LoRA;'));
C.push(item('the square-root calendar with LoRA;'));
C.push(item('the threshold policy with the full fine-tune;'));
C.push(item('the LoRA threshold policy in which every update takes effect two days after the decision and fails, at full cost, with probability 0.2.'));
C.push(P('The results (Table 17) answer both of the reviewer’s questions.')); C.push(item('**The ranking holds.** The LoRA policies cost 18–24% less than the full-fine-tune policy in the real loop, against 23–25% in the simulation.')); C.push(item('**Repeated LoRA does not keep its effect.** Each unreplayed LoRA update adds on average 2.1 percentage points of error on the retention suite (1.7, 1.9, and 2.8 for the three seeds), which later LoRA updates do not remove. After five or six updates the retention error has risen from 0.7–3.3% to 11–17%, and the share of the excess error that an update removes falls from about 1.0 to 0.8. The full fine-tune, which replays the retention suite, keeps its effect. As a result, the real costs lie 6–12% above the simulation’s predictions.')); C.push(item('**Delays and failures.** A two-day delay with 20% failures raises the cost of the LoRA threshold policy by 17% (42.6 against 36.4). This is within the spread the simulation predicts for the same delays and failures (38.0 with a standard deviation of 4.4 across runs), and the policy still costs less than the full-fine-tune policy without delays.')); C.push(P('The second finding has a consequence that bears on Comment 1. The forgetting that accumulates over repeated updates is a state dependence that the MDP can represent and single-mechanism policies cannot. With the state extended by the number of LoRA updates since the last full fine-tune, and with the measured 2.1 points of forgetting per update, the optimal policy becomes a graduated escalation on its operating path: it applies LoRA at about 13 percentage points of excess error for the first three updates of a cycle and a full fine-tune at the fourth. Its long-run cost is 14% below that of full fine-tuning alone. The LoRA threshold policy that ignores accumulated forgetting costs twice as much in the long run, because the retention error grows without bound, although it looks cheapest over a 150-day horizon. The extended model predicts the real cost of the LoRA threshold policy to within 2% (35.7 against 36.4 observed), against 32.4 for the simulation that ignores accumulated forgetting.')); C.push(P('We state the limitations of the real loop in Section 8.6: one model, one world, three seeds, and 150 days, so differences between the LoRA threshold and calendar policies are within the seed-to-seed spread.'));
C.push(label('Changes'));
C.push(item('**Section 8.6** (new) and **Table 17** (new): the real closed loop.'));
C.push(item('**Section 10.5**: the remaining limitations of the closed loop.'));

// ---------------------------------------------------------------- Comment 3
C.push(H('Comment 3'));
C.push(comment('The reviewer asked for a comparison with existing maintenance heuristics. The authors still compare with no published LLM maintenance or retraining-scheduling method: the budget-constrained retraining of Beytur et al. and the cost-aware retraining of Mahadevan and Mathioudakis are cited in the introduction only and do not enter the experiments. The external baseline therefore remains weak, and superiority over existing methods is not demonstrated.'));
C.push(label('Response'));
C.push(P('We agree that these methods belong in the experiments. We have implemented the three cost-aware retraining policies of Mahadevan and Mathioudakis (now cited in its published version, Knowledge-Based Systems 2024) in every closed-loop comparison:'));
C.push(item('**CARA-T** retrains when the staleness cost exceeds a threshold.'));
C.push(item('**CARA-CT** retrains when the staleness cost accumulated since the last retraining exceeds a threshold.'));
C.push(item('**CARA-P** retrains periodically.'));
C.push(P('As in the original paper, each parameter is tuned offline, here on runs whose random numbers are independent of the evaluation runs. We also include an untuned version of CARA-CT, which acts when the accumulated staleness cost reaches the cost of the action, and CARA-T restricted, as published, to a single retraining action. The results (Tables 14 and 15) do not show superiority over these methods under steady drift, and we now say so:'));
C.push(item('**Same mechanism.** Given the same mechanism, the tuned CARA policies come within 0.6% of the optimal policy, and the untuned cumulative rule within 0.4%.'));
C.push(item('**Where the framework is better.** It is better in two respects. First, CARA with its single retraining action costs 32–52% more wherever a cheaper mechanism is effective, because CARA does not model mechanism choice. Second, under bursty drift, the regime-aware MDP costs 8.4% less than the best CARA policy (Comment 1).'));
C.push(item('**History length.** Tuned on one year of history (synthetic world) or five years (the length of the recorded Wikidata history), CARA-T costs on average 0.4–2.5% more than the optimum, and up to 9.5% more. The framework’s thresholds come from measured inputs and need no tuning history.'));
C.push(P('The policy of Beytur et al. decides a continuous training rate within each concept episode under a budget, not discrete update times, so it does not translate into a scheduling baseline in our setting; we explain this in Section 8.5. Its structural result is the counterpart of our hazard-rate result, which Section 8.3 now discusses: front-load training when concept durations have decreasing mean residual life, back-load it when they have increasing mean residual life.'));
C.push(label('Changes'));
C.push(item('**Section 8.5, Tables 14 and 15**: CARA-T, CARA-CT, CARA-P, the untuned cumulative rule, and CARA-T with a single action; the discussion of Beytur et al.'));
C.push(item('**Section 8.3**: relation of the hazard-rate result to the front- and back-loading results of Beytur et al.'));
C.push(item('**References**: the published version of Mahadevan and Mathioudakis.'));

// ---------------------------------------------------------------- Comment 4
C.push(H('Comment 4'));
C.push(comment('The reviewer noted that the claim that safer mechanisms should be applied more often may hold only for a single parameter. The authors need to add a comparison in which both parameters vary at once, because the real mechanisms — localised edit, LoRA and full fine-tuning — vary in both, and Table 9 is precisely such a case.'));
C.push(label('Response'));
C.push(P('We agree, and the result confirms the reviewer’s concern. From Equation (18), the effect of all three attributes varying at once is given exactly by the new Equation (19):'));
C.push(quote('d ln T* = dρ / (ρ(2 − ρ)) + (dc + β dG) / (2(c + βG)).'));
C.push(P('The interval is shorter for a mechanism that is less effective, cheaper, or, when β > 0, forgets less; when the attributes move in opposite directions, the sign of the sum decides. The statement that safer mechanisms should be applied more often is therefore a ceteris paribus statement about the last term, and Section 5.5 now says so.'));
C.push(P('The new Table 5 substitutes the measured profiles of LoRA and the full fine-tune into Equation (18), with a large one-off forgetting cost (β = 100), and decomposes the difference in log interval. Three findings follow:'));
C.push(item('**Forgetting contributes least.** Its term is the smallest in every configuration (0.00–0.20, against 0.32–0.52 for cost and 0.02–0.88 for effectiveness).'));
C.push(item('**Its sign runs against the claim.** The full fine-tune, which replays the retention suite and forgets nothing, is the safer mechanism, yet its optimal interval is longer (38–44 against 11–29 time units), because it is more expensive and more effective.'));
C.push(item('**The mean-path cost rates agree with the MDP.** They pick the same mechanism as the MDP in all eight configurations.'));
C.push(label('Changes'));
C.push(item('**Section 5.5**: Equation (19), the ceteris paribus qualification, and Table 5 (new).'));
C.push(item('**Section 9.4**: the qualification carried into the practical recommendation.'));

// ---------------------------------------------------------------- Comment 5
C.push(H('Comment 5'));
C.push(comment('The result that the scheduler waits while the drift hazard is high rests on two assumptions: that a drift event raises the degradation index, and that maintenance removes it completely. If maintenance removes it only in part, that is, if effectiveness is below one, or if drift events are correlated, as they are around elections and season ends, the direction of the conclusion may reverse. The authors need to add the cross numerical check that combines partial removal with clustered drift.'));
C.push(label('Response'));
C.push(P('We have added the cross check. The hazard-rate MDP of Section 8.3 now allows maintenance to remove only a fraction ρ of the degradation index, and is solved for ρ ∈ {1, 0.7, 0.4} combined with four drift shapes: strongly clustered (Weibull shape 0.5); the shape fitted to the recorded head-coach changes in our Wikidata dataset (0.87, which are clustered around season ends); memoryless (1); and nearly regular (2).'));
C.push(P('In none of the twelve cases does the direction of the conclusion reverse (Table 10): under clustered drift the optimal threshold is highest immediately after a drift event and falls with the time since it (for example 9.0 at u = 0 against 3.0 at u = 30 for shape 0.5 and ρ = 0.7), under nearly regular drift it rises, and under Poisson drift it does not depend on the age. Partial maintenance reduces the value of tracking the age under strong clustering, from 10.5% at ρ = 1 to 7.2% at ρ = 0.7 and 5.7% at ρ = 0.4, because a retraining that leaves part of the degradation in place is less sensitive to its timing. For the clustering actually measured in the recorded head-coach changes (shape 0.87) the direction is the same but the saving is small (0.5–0.8%), which we now state. We also note that with ρ < 1 the optimal policy is no longer an exact threshold in X at a few grid states near the threshold, because the post-maintenance state depends on the pre-maintenance one.'));
C.push(P('Correlated drift around elections and season ends is also tested directly in Section 8.5 (Comment 1). There, the regime-aware MDP waits until 23.6 percentage points in busy periods and maintains at 6.7 in quiet ones.'));
C.push(label('Changes'));
C.push(item('**Section 8.3 and Table 10** (new): the cross check of partial maintenance and clustered drift, including the shape fitted to real changes.'));

// ---------------------------------------------------------------- Comment 6
C.push(H('Comment 6'));
C.push(comment('Table 4 carries the footnote "Computed with revision_numbers.py" and Table 10 the footnote "closed_loop.py". A journal table should not carry the authors’ internal script names, and these scripts are not supplied with the manuscript. This is a trace of the revision stage that has not been removed, and it suggests that some numbers were recomputed ad hoc rather than within a single reproducible pipeline.'));
C.push(label('Response'));
C.push(P('We agree and thank the reviewer. All script names have been removed from table and figure notes. The reviewer’s inference was partly right. The script named in Table 4 also contained computations for an earlier version of the case study that are no longer used; we have removed them and kept only the computation of Table 4.'));
C.push(P('All numbers in the paper are now produced by a single script in the public repository. It runs, in order, the dataset construction and checks, the GPU experiments (or reuses their stored per-run result files), the case-study statistics, the hazard-rate model with its cross check and verification, the analysis of mechanisms, the closed-loop evaluation, and the generation of all table rows. Appendix A.5 now states that no number in the paper is computed outside this pipeline. The repository link is given in the Data Availability Statement.'));
C.push(label('Changes'));
C.push(item('**Table notes**: script names removed.'));
C.push(item('**Appendix A.5**: the single reproduction pipeline.'));
C.push(item('**Repository**: obsolete computations removed; one script reproduces everything.'));

// ---------------------------------------------------------------- Comment 7
C.push(H('Comment 7'));
C.push(comment('Figure 1 is checked against the analytical solution in the Poisson case only, which is a single-point check; the DMRL and IMRL curves are not checked against any independent method. A single-point check is not sufficient evidence for a conclusion about the shape dependence, and the convergence residuals of relative value iteration under the three shapes, or a comparison with discrete dynamic programming, should be given.'));
C.push(label('Response'));
C.push(P('We agree and have added both checks for all three shapes (Section 8.3):'));
C.push(P('**Convergence residuals.** For each of the three shapes, relative value iteration stops when the span of the last Bellman update is below 10^{-9} (1.0 × 10^{-9}, 0.99 × 10^{-9}, and 0.99 × 10^{-9} for shapes 0.5, 1, and 2), which bounds the error of the computed optimal cost.')); C.push(P('**Independent evaluation of the computed policies.** For every shape, the cost of the computed policy is obtained independently from the stationary distribution of the Markov chain that the policy induces, computed by power iteration on the chain rather than on the Bellman operator. It agrees with the value from relative value iteration to within 10^{-8} relative error.')); C.push(P('**Monte Carlo simulation.** A simulation of 2 × 10^{6} days draws Weibull inter-arrival times directly, rather than through the discretized hazard. It gives costs within 0.42%, 0.23%, and 0.09% of the computed values for shapes 0.5, 1, and 2; the remaining difference reflects simulation noise and the lumping of ages beyond 150 days into one state.')); C.push(P('The Poisson case additionally reproduces the memoryless structure exactly. Together, these checks verify the DMRL and IMRL curves of Figure 1 by two methods that do not share the iteration of the original computation.'));
C.push(label('Changes'));
C.push(item('**Section 8.3**: convergence residuals and the two independent checks for every shape.'));

// ---------------------------------------------------------------- Comment 8
C.push(H('Comment 8'));
C.push(comment('The best calendar in Tables 10 and 11 is obtained by a grid search over simulated outcomes, which amounts to selecting a hyperparameter on the evaluation sample; if the search and the evaluation use the same common random numbers, the performance of the calendar is overstated. In addition, the baselines are restricted to the cheaper of the two mechanisms chosen globally, whereas the policy under evaluation may switch between mechanisms; this asymmetry favours the proposed method, and the rule by which the baselines select a mechanism should be stated.'));
C.push(label('Response'));
C.push(P('We checked both points.'));
C.push(P('**Selection on the evaluation sample.** For Poisson drift, the search already used random numbers independent of the evaluation runs (20 tuning runs with a different seed, against 50 evaluation runs). For the replay of real Wikidata drift and for the bursty-drift experiment, however, the tuning runs reused part of the evaluation sample. We have corrected this: all tuned baselines are now tuned on a separate sample of resampled histories, and the text states this rule. We have also added a calendar whose period comes from the square-root rule with the measured inputs and involves no tuning; it costs within 1.1% of the optimum.'));
C.push(P('**Mechanism selection.** The rule is now stated: each baseline may use LoRA or the full fine-tune, and uses whichever gives the lower cost on its own tuning runs. The asymmetry the reviewer is concerned about does not arise in our results. In every configuration the baselines select the same mechanism as the MDP, and the MDP never switches between mechanisms. We also report the published single-action form of CARA (Comment 3).'));
C.push(label('Changes'));
C.push(item('**Section 8.5**: the tuning rule (independent samples for all drift models), the mechanism-selection rule, and the untuned square-root calendar (Tables 14 and 15).'));

// ---------------------------------------------------------------- Comment 9
C.push(H('Comment 9'));
C.push(comment('The timeliness and authority of the references remain weak. The authors are encouraged to engage with the following recent results [...]: "Heterogeneous secure transmissions in IRS-Assisted NOMA communications: CO-GNN approach"; "Outage performance analysis of UAV-cooperative vehicular communication systems"; and "Safe human-centric shared control for consumer service robots in smart home environments via observer-based ADP".'));
C.push(label('Response'));
C.push(P('We have strengthened the timeliness of the reference list with work that bears directly on the revised content:'));
C.push(item('Mahadevan and Mathioudakis, *Knowledge-Based Systems* 2024 (published version), now implemented as baselines;'));
C.push(item('Xu et al., a survey of knowledge conflicts in LLMs (EMNLP 2024), cited in the new discussion of conflicts between retrieved evidence and parametric knowledge (Section 7.4);'));
C.push(item('Jang et al., TemporalWiki (EMNLP 2022), and Kasai et al., RealTime QA (NeurIPS 2023), benchmarks of temporally changing knowledge, cited with the construction of our Wikidata world (Section 8.4).'));
C.push(P('We read the three suggested papers carefully:'));
C.push(item('the first concerns graph-neural-network design for secure transmission in reconfigurable-surface NOMA wireless systems;'));
C.push(item('the second concerns outage probability in UAV-assisted vehicular communication;'));
C.push(item('the third concerns shared control of consumer service robots, which we also considered in the previous round.'));
C.push(P('We could not identify a connection between these works and the scheduling of maintenance for deployed language models. In particular, "reliability" in the second paper is the outage probability of a wireless link, not the reliability theory of deteriorating systems on which our framework rests, and citing it would not support any statement in the paper. We have therefore not included them, and we respectfully ask the reviewer and the editor to accept this decision.'));
C.push(label('Changes'));
C.push(item('**References**: one entry updated to its published version and three entries added, all renumbered in order of first citation.'));

C.push(P('We thank the reviewer again. The comments have made the paper more modest in its claims and stronger in its evidence. The real closed loop, the published baselines, and the cross checks now test what the earlier version only asserted.', { spacing: { before: 240, after: 140 } }));
C.push(P('Sincerely,', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));
C.push(P('Ook Lee (corresponding author) and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));
C.push(P('Department of Information Systems, Hanyang University, Seoul 04763, Republic of Korea', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));

const doc = new Document({
  creator: 'Ook Lee and Hannah Park',
  title: 'Response to Reviewer 2 (Second Round)',
  styles: { default: { document: { run: { font: FONT, size: 22 } } } },
  numbering: { config: [{ reference: 'bullets', levels: [{ level: 0, format: 'bullet', text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 567, hanging: 284 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1304, bottom: 1304, left: 1304, right: 1304 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18 })] })] }) },
    children: C,
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2], b); console.log('ok'); });
