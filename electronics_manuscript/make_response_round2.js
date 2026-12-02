// Builds response_round2.docx (second-round report). Usage: node make_response_round2.js response_round2.docx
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
C.push(new Paragraph({ children: [new TextRun({ text: 'Response to the Reviewer (Second Round)', bold: true, size: 32 })], alignment: AlignmentType.CENTER, spacing: { after: 200 } }));
C.push(P('**Manuscript:** electronics-4717002, "A Stochastic Maintenance-Scheduling Framework for Deployed Large Language Models"', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Journal:** *Electronics* (MDPI)', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Authors:** Ook Lee and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));

C.push(P('We thank the reviewer for the positive assessment and for four constructive suggestions. We have revised the manuscript to address all of them. The revision adds two analyses and one baseline:'));
C.push(item('a sensitivity analysis of the additivity of the degradation index (new Table 17);'));
C.push(item('a table of all measured inputs with confidence intervals, including an identification of the drift decomposition γ = η + λμ_{M} (new Table 14);'));
C.push(item('a "right structure, wrong threshold" baseline in the closed-loop comparison (Tables 15 and 16).'));
C.push(P('It also adds an operational decision rule for retrieval with a discussion of hidden costs and knowledge conflicts (new Sections 7.3 and 7.4, Equation (28), and Table 6). It shortens Sections 1.3 and 2.6 so that the four new theoretical results stand out. Each comment is reproduced below in italics, followed by our response and the changes made.'));
C.push(P('**Correction found during this revision.** While adding the sensitivity analysis, we found an error in the closed-loop simulation of Section 8.5. The state of the simulation is the total error over both evaluation suites, but each drift event raised it by the staleness slope measured on the drifting suite alone, without converting it to total error. This overstated the drift cost by a factor of 1.33 in the synthetic world and 2 in the Wikidata world, which is equivalent to a larger cost of error α. We have corrected the conversion and rerun all closed-loop results. The conclusions are unchanged:'));
C.push(item('the localized edit is never selected;'));
C.push(item('the optimal policy is a single threshold on LoRA or the full fine-tune;'));
C.push(item('restricting the menu to full fine-tuning costs 32–52% more where LoRA is effective;'));
C.push(item('a tuned calendar comes within 1% of the optimum.'));
C.push(P('Several numbers changed, and the text, the abstract, and the summary have been updated accordingly. Thresholds and optimal intervals shifted with the effective α. The worst fixed calendars now cost up to 269% (synthetic) and 1808% (Wikidata) more than the optimum, against 220% and 1240% before. The cost of an always-on store with misretrieval errors changed as well. All closed-loop numbers in the revised manuscript come from the corrected code, which is in the public repository.'));
C.push(P('**Note on numbering.** Relative to the version reviewed, the revision adds Table 6 and Sections 7.3 and 7.4 with Equation (28) (operational rule for retrieval), Table 14 (Section 8.4), Table 17 (Section 8.5), and, in response to another reviewer, Table 5 (Section 5.5), Table 10 (Section 8.3), Section 8.6 with Table 18, and Equation (19). Later tables and equations are renumbered, the former Section 7.3 is now Section 7.5, and the former Section 8.6 is now Section 8.7. Numbers below refer to the revised manuscript.'));

// ---------------------------------------------------------------- Comment 1
C.push(H('Comment 1'));
C.push(comment('The revised manuscript repeatedly explains in sections 1.3 and 2.6 that many components of the framework come from inventory theory, reliability theory, and CBM, but it also makes it difficult for readers to quickly identify the irreplaceable contributions of this article. Suggest further compressing the description of "classic tools+LLM new quantity" and highlighting the truly new theoretical results.'));
C.push(label('Response'));
C.push(P('We agree. Section 1.3 has been rewritten: the description of the classical tools is reduced to one sentence, and the six-item contribution list is replaced by a list of the four theoretical results that are new, each with the equation or proposition where it is derived.'));
C.push(quote('"The framework assembles classical tools—renewal-reward theory, imperfect maintenance, Fisher-information regularization, and threshold policies for Markov decision processes (MDPs)—and its contribution lies in the results that these tools yield only once the quantities specific to deployed LLMs are put into them. Four theoretical results are new."'));
C.push(item('**Forgetting as imperfect repair, charged once and as a flow**: closed-form optimal threshold, interval, and cost rate (17), and the break-even effectiveness at which a safer mechanism should replace a more effective one (18).'));
C.push(item('**Retrieval as a compensator with an operational test**: the interval-lengthening factor 1/√(1 − φ̄/γ) (25), the condition (26), and the new decision rule (28).'));
C.push(item('**Threshold structure for a graduated menu of mechanisms, with a screening rule**: Proposition 1 and the screening remark that follows it.'));
C.push(item('**Waiting while the drift hazard is high**: the optimal scheduler defers retraining while the near-term drift hazard is high (Section 8.3).'));
C.push(P('The empirical contribution follows in one sentence. In Section 2.6, the paragraph that restated the contributions is shortened to the comparison with the closest studies (Table 1), followed by a pointer to the four results in Section 1.3.'));
C.push(label('Changes'));
C.push(item('**Section 1.3**: rewritten around the four new theoretical results; the separate "novelty" paragraph is removed.'));
C.push(item('**Section 2.6**: the second paragraph shortened to the comparison with the closest studies and a pointer to Section 1.3.'));

// ---------------------------------------------------------------- Comment 2
C.push(H('Comment 2'));
C.push(comment('The additivity of the degradation management index (X=S+G) requires clearer applicable boundaries and sensitivity analysis. Suggestion: (a) Clearly provide the conditions for additivity in section 3.4 (such as two types of errors acting on disjoint subsets of samples, or calibrated with the same utility scale); (b) Add a sensitivity experiment in Section 8.'));
C.push(label('Response'));
C.push(P('**(a) Conditions.** Section 3.4 now states three conditions under which X = S + G is exact. When the third fails, the paper uses a weighted index; when the first fails, the sum is an upper bound:'));
C.push(quote('"(i) Disjoint supports: staleness and forgetting are error rates on disjoint sets of queries—queries whose correct answer has changed and queries whose answer has not—so that no query can be wrong for both reasons at once. (ii) Common weighting: each term is weighted by the share of traffic that falls on its set of queries, so that X is the expected error rate over the query distribution [...]. (iii) Common utility scale: an error costs the same whether it comes from drift or from forgetting. If (i) fails, the sum is an upper bound on the error rate (a union bound), so the model overstates degradation and maintains too early. If (iii) fails, the appropriate index is the weighted sum X_{w} = S + wG, where w is the cost of a forgetting error relative to a drift error; the derivations go through unchanged with wG in place of G."'));
C.push(P('In the case study, conditions (i) and (ii) hold by construction: the drifting and retention suites are disjoint, and X is their fact-weighted average. Condition (iii) is a business judgment, which the sensitivity experiment tests.'));
C.push(P('**(b) Sensitivity experiment.** Section 8.5 now replaces X with X_{w} = S + wG for w ∈ {0, 0.5, 2, 4}. For each of the eight combinations of model and world it does three things:'));
C.push(item('recomputes the measured effectiveness of each mechanism and the floor of the full fine-tune under the new weight;'));
C.push(item('solves the MDP again for the new weight;'));
C.push(item('evaluates the policy that is optimal for w = 1 under each weight.'));
C.push(P('Table 17 reports the result:'));
C.push(item('**The policy is insensitive in 30 of 32 cases.** Keeping the w = 1 policy costs at most 0.3% more than the optimum.'));
C.push(item('**The exception is a mechanism that forgets substantially.** For Pythia-160M in the synthetic world, LoRA forgets 4.3 percentage points of the retention suite. If forgetting is given little or no weight (w ≤ 0.5), LoRA becomes worth using alongside the full fine-tune, and the w = 1 policy costs 4.4–12.5% more than necessary.'));
C.push(item('**A higher weight changes the mix but not the cost.** When forgetting is weighted more heavily, the optimal policy adds the full fine-tune, which removes forgetting, for Pythia-410M (w ≥ 2) and Qwen2.5-0.5B (w = 4), but the cost of keeping the w = 1 policy stays within 0.3%.'));
C.push(P('The revised text concludes that the policy is insensitive to the relative weight of forgetting except when a mechanism forgets substantially; in that case the weight is a decision the operator must make explicitly.'));
C.push(label('Changes'));
C.push(item('**Section 3.4**: conditions (i)–(iii), the weighted index X_{w}, and how the case study meets the conditions.'));
C.push(item('**Section 8.5 and Table 17** (new): sensitivity of the optimal policy to w.'));

// ---------------------------------------------------------------- Comment 3
C.push(H('Comment 3'));
C.push(comment('The experimental part needs to strengthen the consistency test of "measurement input model hypothesis" and report the screening logic of failed cases. [...] Suggestion: (a) Use a table to provide estimates, confidence intervals, and measurement methods for each model/key parameter in the world, especially whether the decomposition of γ=η+λμ_M is identifiable; (b) Clearly state what the assumptions that have been excluded violate and whether the exclusion rules were set beforehand or afterwards, in order to avoid questioning of "selective reporting"; (c) In closed-loop comparison, in addition to calendar retraining and drift alarms, a "fixed threshold but not optimal" baseline is added to separate the benefits of the "threshold structure" and "threshold value".'));
C.push(label('Response'));
C.push(P('**(a) Table of measured inputs and identifiability of γ = η + λμ_{M}.** The new Table 14 reports, for every model and world, each input that enters the model, with its estimate, 95% confidence interval over five seeds, and the method of measurement given in the table note. The inputs are the event rate λ, the per-event staleness μ_{M}, the background leak η, the implied γ against the OLS slope, and the effectiveness ρ of the edit and of LoRA (with a seed-bootstrap interval). The absorbed share and the costs are in Tables 11 and 12.'));
C.push(P('To test identifiability, we regress the staleness increment over each 3-unit monitoring interval on the interval length and the number of drift events in it, ΔS_{j} = η Δt_{j} + μ_{M} N_{j} + ε_{j}. The decomposition is identified because the event counts vary across intervals. The result is a strong consistency check of the model:'));
C.push(item('**Background leak.** η is indistinguishable from zero in the synthetic world, as designed, and close to zero (−0.03 to −0.04 percentage points per month) in the Wikidata world.'));
C.push(item('**Per-event staleness.** μ_{M} is 0.19–0.23 percentage points for every model, which matches its theoretical value of one fact out of 450 or 435 (100/450 = 0.22, 100/435 = 0.23).'));
C.push(item('**Implied slope.** η̂ + λ̂μ̂_{M} agrees with the OLS slope to within 1% (synthetic) and about 5% (Wikidata).'));
C.push(P('The analysis also revealed a caution that we now state in Section 4.4. Drift events must be counted as changes that can invalidate a currently correct answer, here the first change of each fact. When all events are counted, including further changes of facts that are already stale, the Wikidata regression returns a spurious background leak of −0.17 to −0.21 percentage points per month and a per-event effect of only 0.10–0.11. This is saturation in a finite world: 61% of the real facts change, many of them more than once. We also note that in the Wikidata world all seeds share the single recorded history, so the intervals reflect variation in training but not in the drift sequence.'));
C.push(P('**(b) What was excluded, by which rule, and when the rule was set.** Section 8.4 now contains a paragraph "Screening rule and failed cases":'));
C.push(item('**One exclusion rule, written in advance.** Only one rule removes a mechanism from the menu: the screening remark after Proposition 1, which removes an action only if it is dominated (its one-step cost is at least that of another action and its next state is stochastically larger). It was written before the extended experiments were run, and no other exclusion was applied.'));
C.push(item('**Where it applied.** The rule removes the localized edit in five of the eight configurations: all four models in the synthetic world (for Qwen2.5-0.5B only at the point estimate, since its effect is indistinguishable from zero) and Pythia-70M in the Wikidata world.'));
C.push(item('**Where it did not.** For the other three models in the Wikidata world, the edit removes a small share of the error at the lowest cost. The menu is then ordered, condition (ii) holds, and the edit stays in the menu; relative value iteration simply never selects it.'));
C.push(item('**What the excluded cases violate.** Condition (ii) of Proposition 1, through a mechanism with negative effectiveness.'));
C.push(P('This analysis led us to correct one sentence of the previous version. It had said that the screen removes the edit in the Wikidata world because the edit is dominated "per unit of cost", which is not the pre-stated rule; the revised text describes what the rule actually does. The paragraph also reports the other assumption checks: staleness is affine with R^{2} ≥ 0.99 for synthetic drift but only 0.88–0.89 for real drift, and the absorbed share never exceeds the coverage beyond its confidence interval. It reports every failed run as well:'));
C.push(item('**No run was discarded.**'));
C.push(item('**Five runs missed the deployment criterion and are included.** Four Pythia-70M runs and one Pythia-160M run reached the 150-epoch cap without meeting the 95% criterion. Excluding them changes the staleness slopes and absorbed shares by at most 0.014 and 0.024 and leaves the signs of the mechanism effects unchanged.'));
C.push(item('**Five runs were restarted.** Runs that stopped with out-of-memory errors were restarted from the beginning with the same seed.'));
C.push(P('**(c) Separating the threshold structure from the threshold value.** We added the suggested baseline: a policy with the optimal structure and action but a threshold set at half or twice its optimal value. It costs 20–27% more than the optimum in every configuration (Tables 15 and 16), close to the 25% that the square-root law predicts for a factor-of-two error, ½(k + 1/k) − 1 with k = 2. By contrast, the optimal threshold and its closed-form approximation (12) come within 0.6% of the optimum. The structure alone therefore does not deliver the savings; the value of the threshold does. This is consistent with the finding that a calendar with the right period is nearly as good as the optimal threshold, whereas calendars with the wrong period are costly.'));
C.push(label('Changes'));
C.push(item('**Section 4.4**: identification of η and μ_{M} from logged events, and the saturation caution.'));
C.push(item('**Section 8.4 and Table 14** (new): measured inputs with confidence intervals and methods; the paragraph "Screening rule and failed cases"; the corrected sentence on the edit in the Wikidata world.'));
C.push(item('**Section 8.5 and Tables 15 and 16**: the mis-set-threshold baseline and its interpretation (fourth result).'));
C.push(item('**Repository**: identify_drift.py reproduces Table 14.'));

// ---------------------------------------------------------------- Comment 4
C.push(H('Comment 4'));
C.push(comment('The retrieval of closed criteria as compensators and the condition of "hybrid mechanism dominance" require actionable decision rules, and discuss the practical constraints of corpus maintenance costs. Section 7 is biased towards theory. Suggestion: (a) Translate closed form conditions into decision rules that can be used by operators [...]; (b) Clarify whether c_RAG includes implicit costs such as corpus cleaning, index reconstruction, retrieval delay, and error propagation. If not, explain within what cost range the conclusion is robust; (c) Discuss the interaction risks when using retrieval and parameter updates simultaneously (such as "knowledge fights" caused by conflicts between retrieval evidence and parameter knowledge), and explain in the MDP action set whether the composite action of "retrieval first, editing later" is allowed.'));
C.push(label('Response'));
C.push(P('We agree that Section 7 needed an operational counterpart and have added two subsections.'));
C.push(P('**(a) Decision rule (new Section 7.3, Equation (28), Table 6).** At the optimum of the renewal-reward problem, the parametric update spending per unit time is B = c_{r}/T* = J*/2. Substituting this into condition (26) gives a rule stated entirely in observable quantities:'));
C.push(quote('"maintain the retrieval store if c_RAG/B < 2(1 − √(1 − a)), a = φ̄/γ, and rely on parametric maintenance alone otherwise, where B is the current spending on parametric updates per unit time and a is the measured absorbed share."'));
C.push(P('Equivalently, a store whose upkeep is a fraction r of update spending pays only if it absorbs at least a_{min} = 1 − (1 − r/2)^{2} of the drift. Table 6 tabulates both forms:'));
C.push(item('a store that absorbs 60% of the drift pays as long as its upkeep is below 74% of current update spending;'));
C.push(item('a store that absorbs 10%, as measured for the two smallest models on real facts, pays only below 10%.'));
C.push(P('The text states the rule’s scope: it assumes a near-optimal parametric schedule; otherwise condition (26) or the joint MDP should be used.'));
C.push(P('**(b) What c_RAG includes, and robustness.** Section 7.3 now lists the components of the upkeep: corpus collection, cleaning, and verification; re-embedding and index reconstruction at each refresh (c_{1}/Δ_{R}); serving infrastructure and retrieval latency (c_{0}); and retriever engineering. Monetary costs enter c_RAG directly. Error propagation, meaning stale, irrelevant, or wrong evidence that the model follows, is instead an additional error rate h while the store is on, which reduces the effective absorbed share from a to a − h/γ. Because the rule is linear in c_RAG, the decision to maintain a store is robust to any omitted monetary cost smaller than the slack 2B(1 − √(1 − a)) − c_RAG. For example, for a = 0.58 (Qwen2.5-0.5B, synthetic facts) the threshold is 70% of update spending, and a misretrieval error rate of 10% of the drift rate lowers it to 56%. The closed-loop results show what such an error rate does in practice: an always-on store becomes worse than none (37.8 against 36.0 cost units per day), while a policy that can switch the store off still gains (34.9).'));
C.push(P('**(c) Knowledge conflicts and composite actions (new Section 7.4).** We discuss two forms of conflict between retrieved evidence and parametric knowledge:'));
C.push(item('**Store newer than the parameters.** The model must override what it learned in order to use the evidence. The case study measures this directly: on real facts, the smallest models use a correct note only 19% of the time when it contradicts their pre-training (ψ = 0.19), against 99% for the most recent model.'));
C.push(item('**Parameters newer than the store.** Stale evidence can undo a parametric update, so a store should be refreshed no later than each parametric update.'));
C.push(P('We also state the modeling consequence. If conflicts make ψ state-dependent, the absorption probability in the MDP kernel becomes state-dependent: relative value iteration still applies, but the closed forms do not.'));
C.push(P('Composite actions are allowed. The joint action set A × {retrieval on, retrieval off} contains every combination of a parametric action with keeping the store current in the same epoch. "Retrieval first, editing later" is not a separate action but a policy, and it is the form the optimal joint policy takes with the measured parameters. For Qwen2.5-0.5B at α = 3 and half the break-even upkeep, the store is on below about 6 percentage points of excess error, paused as degradation approaches the threshold, and LoRA is applied at 7–8 percentage points. A mechanism that uses the store to construct the training data of an edit would be a different action, entering the menu after the acceptance test of Section 9.3.'));
C.push(label('Changes'));
C.push(item('**Section 7.3** (new): decision rule (28), Table 6, components of c_RAG, error propagation, and robustness range.'));
C.push(item('**Section 7.4** (new): knowledge conflicts, refresh timing, state-dependent ψ, and composite actions.'));
C.push(item('**Section 6.1**: pointer to the composite actions in the joint action set.'));
C.push(item('**Section 9.5**: the operational rule and the refresh-timing recommendation for practitioners.'));

C.push(P('We thank the reviewer again. The suggestions have made the paper’s contributions easier to identify and its practical guidance more concrete, and the additional checks led us to find and correct an error in the closed-loop simulation.', { spacing: { before: 240, after: 140 } }));
C.push(P('Sincerely,', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));
C.push(P('Ook Lee (corresponding author) and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));
C.push(P('Department of Information Systems, Hanyang University, Seoul 04763, Republic of Korea', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));

const doc = new Document({
  creator: 'Ook Lee and Hannah Park',
  title: 'Response to the Reviewer (Second Round)',
  styles: { default: { document: { run: { font: FONT, size: 22 } } } },
  numbering: { config: [{ reference: 'bullets', levels: [{ level: 0, format: 'bullet', text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 567, hanging: 284 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1304, bottom: 1304, left: 1304, right: 1304 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18 })] })] }) },
    children: C,
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2], b); console.log('ok'); });
