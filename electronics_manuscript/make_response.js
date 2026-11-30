// Builds response_to_reviewers.docx. Usage: node make_response.js response_to_reviewers.docx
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
C.push(new Paragraph({ children: [new TextRun({ text: 'Response to Reviewer Comments', bold: true, size: 32 })], alignment: AlignmentType.CENTER, spacing: { after: 200 } }));
C.push(P('**Manuscript:** Mathematical Modeling of Large Language Model Maintenance: A Stochastic Maintenance-Scheduling Framework for Retraining, Knowledge Retention, and Alignment Preservation', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Journal:** *Electronics* (MDPI)', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Authors:** Ook Lee and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));

C.push(P('We thank the reviewer for the careful reading of our manuscript and for the positive assessment of its topic, structure, and theoretical contribution. The comments identified places where the assumptions of the structural result, the robustness of two conclusions, and the strength of the empirical claims needed to be stated more carefully. We have revised the manuscript to address all eight points. Below, each comment is reproduced in italics, followed by our response and the changes made, with the revised text quoted.'));
C.push(P('**Note on numbering.** The new Section 5.5 adds Equation (18) and Table 3, so later equations and tables are renumbered. Numbers below refer to the revised manuscript; where the reviewer cited an original number, the new number is given in brackets. In particular, the original Equation (24) is now Equation (25), and the original Table 6 is now Table 7.'));

// ---------------------------------------------------------------- Comment 1
C.push(H('Comment 1'));
C.push(comment('Proposition 1 requires the action set to be arranged in full order of "increasing effect, increasing cost" (condition ii), but in Section 8.4, it was found that LoRA is both the cheapest and causes 11.0 pp of forgetting, resulting in an increase in total error, which directly violates this order; the author removed it on the grounds of being dominated by no-op, which is logically valid, but it is equivalent to acknowledging that the applicability of this theorem to the real mechanism menu depends on prior acceptance testing screening.'));
C.push(label('Response'));
C.push(P('We agree, and we now state this explicitly. Condition (ii) restricts the menu rather than the logic of the proof, and for real mechanisms it holds only after screening. We added a remark after Proposition 1 that makes the screening step part of the result. Dominated actions can be deleted without changing the optimal average cost, so Proposition 1 applies to the menu that survives the screen, provided the surviving actions are ordered. The remark also names the case the screen cannot fix: two mechanisms that are not ordered and neither of which dominates the other. For such menus the threshold structure is not guaranteed, and the policy has to be computed numerically. Section 9.3 now states that the acceptance test is a precondition for applying Proposition 1.'));
C.push(label('Changes'));
C.push(item('**Section 6.3**, new paragraph after the proof (Remark, screened action menus):'));
C.push(quote('"Condition (ii) restricts the menu rather than the logic of the proof, and for real mechanisms it holds only after screening. An action whose one-step cost c(a) + βG(a) is at least that of another action and whose next state is stochastically larger is never strictly preferred to it, because the relative value function is non-decreasing in X whenever condition (i) holds; deleting such dominated actions leaves the optimal average cost unchanged. Proposition 1 therefore applies to the menu that survives this screen, provided that the surviving actions are ordered by both effectiveness and cost. Two mechanisms that are not ordered and neither of which dominates the other—for example, one that is cheaper and more effective but forgets more—violate condition (ii) without being removable; for such menus the threshold structure is not guaranteed, and the policy must be computed by relative value iteration (Section 6.4). [...] The proposition’s applicability to a real menu thus rests on an acceptance test of the kind specified in Section 9.3."'));
C.push(item('**Section 9.3**: "Mechanisms dominated by a lighter action are dropped, and the menu that passes the test is the one to which Proposition 1 applies."'));

// ---------------------------------------------------------------- Comment 2
C.push(H('Comment 2'));
C.push(comment('The counterintuitive conclusion that "safer mechanisms should be used more frequently" requires stronger practical limitations. Suggestion for supplementary discussion: when the effect of the mechanism ρ(a) also varies with G (security mechanisms usually have smaller ρ), is this conclusion robust; and provide a numerical example to illustrate within which parameter range the conclusion reverses.'));
C.push(label('Response'));
C.push(P('Thank you for this suggestion. We added a new Section 5.5 that lets a mechanism remove only a fraction ρ of the degradation index at each application, as in the MDP transition (20). The mean-path renewal analysis then gives a closed form, Equation (18):'));
C.push(quote('T*(ρ) = √[2ρ(c + βG) / (αγ(2 − ρ))],   J*(ρ) = √[2αγ(c + βG)(2 − ρ)/ρ] + αG/ρ,'));
C.push(P('which reduces to the original Equation (17) at ρ = 1. The analysis separates two claims that the original text did not distinguish:'));
C.push(item('**The frequency claim is robust.** T* decreases as ρ decreases, and as G decreases whenever β > 0 (with β = 0, forgetting does not affect T*), so a mechanism that is safer, less effective, or both should still be applied at least as often.'));
C.push(item('**The preference claim is not robust.** Lower forgetting lowers J*, but lower effectiveness raises it, through the factor (2 − ρ)/ρ and the residual term αG/ρ. The safer mechanism can therefore be the worse choice.'));
C.push(P('The new Table 3 gives the requested numerical example, using the parameters of Section 8.1 (c = 10², γ = 0.11, α = 1, β = 0). A forgetting-free mechanism is compared with full retraining (ρ = 1) that causes forgetting G_{A}. When both cost the same per application, the forgetting-free mechanism is preferred only if its effectiveness is at least 0.90, 0.81, or 0.66 for G_{A} = 0.5, 1, or 2. When it costs half as much, the thresholds fall to 0.58, 0.51, and 0.40. Below these values the preference reverses. Even then, the less effective mechanism is applied more often: its optimal interval at the break-even point is 15–39 days, against 43 days for full retraining.'));
C.push(label('Changes'));
C.push(item('**New Section 5.5** ("Mechanisms That Are Safer but Less Effective"), with Equation (18) and Table 3. Its closing sentence: "Safer mechanisms therefore justify more frequent maintenance, but they should replace a more effective mechanism only after their effectiveness ρ, and not just their forgetting G, has been measured."'));
C.push(item('**Section 5.4**, second consequence: added a pointer to Section 5.5 stating that the frequency result survives while the choice between mechanisms can reverse.'));
C.push(item('**Section 9.4**: "This holds even when the safer mechanism is also less effective, but such a mechanism should replace a more effective one only if its measured effectiveness exceeds the break-even level of Section 5.5."'));
C.push(item('**Section 9.3**: the acceptance test now measures effectiveness ρ in addition to cost and forgetting.'));

// ---------------------------------------------------------------- Comment 3
C.push(H('Comment 3'));
C.push(comment('The RAG modeling tends to be optimistic, and the assumptions of additivity and boundedness of φ need to be defended. Suggestion: (a) model φ as a function of corpus update frequency and coverage, rather than a constant; (b) analysis of the impact of confidence intervals for estimating φ̄ on the decision of equation (24).'));
C.push(label('Response'));
C.push(P('We agree on both points and have extended Section 7.2 and Section 8.4 accordingly.'));
C.push(P('**(a) φ̄ as a function of coverage and refresh frequency.** Total drift is now split into γ = γ_{R} + γ_{N}, where γ_{R} is drift that retrieval could correct (new or changed facts) and γ_{N} is drift it cannot (changes in reasoning, format, or norms). We then write φ̄ = ψκγ_{R}, where κ is the corpus coverage of retrievable drift and ψ is the probability that an indexed, refreshed fact is retrieved and used correctly. The refresh interval Δ_{R} enters through the lag before a covered drift event is absorbed: on average Δ_{R}/2, which adds a flow cost αφ̄Δ_{R}/2. With upkeep c_{0} + c_{1}/Δ_{R}, the optimal refresh interval is Δ_{R}* = √(2c_{1}/(αφ̄)), a further square-root rule. Condition (24) [now (25)] then generalizes to the new Equation (26):'));
C.push(quote('c_{0} + √(2αφ̄c_{1}) < √(2c_{r}γα) (1 − √(1 − φ̄/γ)),   φ̄ = ψκγ_{R}.'));
C.push(P('This form also answers the boundedness question: φ̄/γ ≤ γ_{R}/γ ≤ 1, with equality only for full coverage, perfect retrieval, and purely factual drift. We now also defend the additive form explicitly. The equation S̃ = S − φ defines the staleness that remains after retrieval. It assumes only that retrieval does not interact with forgetting, which holds because retrieval leaves the parameters unchanged, and that φ ≤ S, so that effective staleness is non-negative. The text now states that the case study, a closed-answer factual task with daily refresh, is a favorable case (ψ close to one, γ_{N} close to zero). For open-ended tasks, φ̄ should be estimated rather than set equal to the coverage.'));
C.push(P('**(b) Confidence interval and its effect on the decision.** We computed standard errors from the two OLS fits (21 points each). They are 0.014 and 0.006 pp/day, and the delta method gives φ̄/γ = 0.611 with a 95% confidence interval of 0.58–0.64, which contains the coverage of 0.60. Across this interval, the break-even upkeep in Equation (25) ranges from 0.93 to 1.07 times its value at the point estimate. The factor by which retrieval lengthens the parametric maintenance interval ranges from 1.54 to 1.67. The decision is therefore moderately sensitive to φ̄, and we recommend testing a retrieval investment at the lower end of the interval. We also state that this interval reflects only regression error within one drift sequence and one seed.'));
C.push(label('Changes'));
C.push(item('**Section 7.2**: new paragraph modeling φ̄ = ψκγ_{R} with refresh interval Δ_{R}, the optimal refresh interval, the new Equation (26), and the defense of boundedness and additivity.'));
C.push(item('**Section 8.4**: standard errors, the 95% confidence interval for φ̄/γ, and the resulting ranges for the break-even upkeep and the interval-lengthening factor.'));
C.push(item('**Section 9.5**: the confidence interval is reported, and coverage, retrieval quality, and refresh interval are named as the quantities to monitor, combined in Equation (26).'));

// ---------------------------------------------------------------- Comment 4
C.push(H('Comment 4'));
C.push(comment('The scale and statistical effectiveness of the empirical part are insufficient, and extrapolation of conclusions needs to be cautious. In Section 8.4, only a 70M model, a single random seed, 8 candidate closed answers, and a synthetic factual world were used. The author acknowledged this in Section 10.5, but the wording in many parts of the text (such as "retrieval absorbs the share it covers, and no more") is too strong. Suggested revision.'));
C.push(label('Response'));
C.push(P('We agree that several statements went beyond what a single-seed experiment on a 70M-parameter model can support. We have revised every such statement to describe the result as a measurement consistent with the model, rather than a confirmation of it. We also added the uncertainty quantification described under Comment 3, and an explicit warning against extrapolation. The case study is now framed as showing how the framework’s inputs can be measured, not as a validation of the framework. This revision does not add new experiments. Replication over several seeds and larger models remains listed as future work in Section 10.5.'));
C.push(label('Changes'));
C.push(item('**Section 8.4**: "retrieval absorbs the share of drift that it covers, and no more" is replaced by: "In this experiment, retrieval therefore absorbed approximately the share of drift it covered, as the bound of Section 7.2 permits; whether the same holds for open-ended tasks, imperfect retrieval, or non-factual drift is not tested here."'));
C.push(item('**Section 8.4**, closing paragraph: "validates the framework at the level of its measured inputs" is replaced by "shows how the framework’s inputs can be measured [...] and finds them consistent with the model’s assumptions for one small model with synthetic drift and a single seed."'));
C.push(item('**Section 9.5**: "Retrieval absorbs the share of drift that its corpus covers and no more" is replaced by "Retrieval can absorb at most the share of drift that its corpus covers [...] on a closed-answer task where retrieval is close to perfect."'));
C.push(item('**Abstract, Section 1.3, Section 8.6 (sixth finding), and Conclusions**: "confirms" is replaced by "is consistent with", and the single seed is stated.'));
C.push(item('**Section 10.5**, added: "The absorbed share, the per-mechanism costs, and the LoRA result should therefore not be extrapolated to larger models, open-ended tasks, or other adapter configurations without replication over several seeds."'));

// ---------------------------------------------------------------- Comment 5
C.push(H('Comment 5'));
C.push(comment('The trade-off between cost model equations (5) and (6) affects the core comparison and needs to be unified. It is recommended to report the results of both calibers in Table 6 and specify which caliber is recommended in the acceptance test specifications in Section 9.3.'));
C.push(label('Response'));
C.push(P('We agree. Table 6 [now Table 7] now reports cost under both accountings. Costs under the forward-inclusive accounting (5) follow from the trainable-parameter costs (6) as c = c_{tp} (p + p_{b} + N_{eff})/(3N_{eff}), with p = 70,426,624 parameters for Pythia-70M. Under (5), the localized edit costs 223–258 units rather than 14, and LoRA costs 128–339 rather than 2.6. Full fine-tuning costs 1000 under both, since the two accountings coincide for it. The comparison changes in size but not in direction. Under (5), the edit removes 14–16 pp of error per 1000 cost units, against 11.7 for full fine-tuning: an advantage of 1.2–1.4 times rather than about 22 times. The LoRA conclusion is unchanged, because LoRA is dominated by the no-op under either accounting.'));
C.push(P('Section 9.3 now specifies the caliber. Acceptance tests should report cost under the forward-inclusive accounting (5), which measures the compute an update actually consumes and is the cost that enters the MDP. The trainable-parameter accounting (6) may be reported alongside it as a lower bound, but the two can rank mechanisms differently.'));
C.push(label('Changes'));
C.push(item('**Table 7** (formerly Table 6): new column "Cost, (5)", with a footnote giving the conversion and the parameter count.'));
C.push(item('**Section 8.4**: the edit’s efficiency advantage is quantified under both accountings, and the LoRA cost is given under both.'));
C.push(item('**Section 9.3**: "Cost should be reported under the forward-inclusive accounting (5), which measures the compute an update actually consumes and is the cost c(a) that enters the MDP; the trainable-parameter accounting (6) can be reported alongside it as a lower bound, but the two can rank mechanisms differently."'));
C.push(item('**Section 8.6**, sixth finding: both factors (about 22 and 1.2–1.4) are reported.'));

// ---------------------------------------------------------------- Comment 6
C.push(H('Comment 6'));
C.push(comment('The conclusions in Sections 4.3 and 8.3 regarding "waiting at high hazard" and the "intuitive conflict" statement in Section 4.2 regarding the square-root law can be more precise. It is suggested to use a paragraph to clearly distinguish between the two different issues of "cross-sectional comparison of drift intensity γ" and "conditional strategy with respect to u given γ".'));
C.push(label('Response'));
C.push(P('We agree that the two questions were not separated clearly enough. We added the suggested paragraph at the end of Section 4.3, where the hazard-dependent policy is introduced. We also revised the sentence in Section 6.3 that spoke of intuition "misleading", so that it refers to this distinction.'));
C.push(label('Changes'));
C.push(item('**Section 4.3**, new closing paragraph:'));
C.push(quote('"Two different questions are easy to conflate here. The first is a cross-sectional comparison: how does the optimal policy change when the drift intensity γ is higher? The closed form (12) answers it: a higher γ shortens the optimal calendar interval T* and raises the optimal threshold s*, so a faster-drifting deployment is maintained more often but at a higher staleness level. The second is a conditional question for a given γ: within one deployment, how should the decision depend on the time u since the last drift event? Here the long-run drift rate is fixed and only the timing of the next drift event changes, and the answer (Section 8.3) is that the policy should wait while the near-term hazard is high and act when it is low. The two answers do not conflict: the first compares deployments with different drift rates, the second compares moments within one deployment."'));
C.push(item('**Section 6.3**: "the closed form of Section 4.2 shows why intuition can mislead here" is replaced by "the distinction drawn at the end of Section 4.3 matters here".'));

// ---------------------------------------------------------------- Comment 7
C.push(H('Comment 7'));
C.push(comment('The relaxation paths of A1 (scalar additive precision) and A2 (exogenous world) are discussed in Sections 10.2 and 10.3, but the threshold theorem and RAG condition in the main text depend on A1. It is recommended to add a remark after Proposition 1 to explain whether the threshold structure is established separately according to task clusters in the case of multi-task vectors.'));
C.push(label('Response'));
C.push(P('We added the requested remark after Proposition 1. It distinguishes two cases.'));
C.push(item('**Separable clusters.** If each mechanism acts on one task cluster at a time and costs and transitions are separable, the problem decomposes and Proposition 1 holds cluster by cluster, with separate thresholds.'));
C.push(item('**Shared clusters.** If a mechanism acts on several clusters at once, as parameter updates usually do through shared parameters and cross-cluster forgetting, the problem does not decompose. Monotonicity of the value function in the componentwise order survives under a stochastically monotone kernel. The optimal policy, however, is then described by switching surfaces rather than scalar thresholds and must be computed numerically.'));
C.push(P('The remark also states that the blending condition applies cluster by cluster. Section 10.2 now points to the remark.'));
C.push(label('Changes'));
C.push(item('**Section 6.3**, new paragraph (Remark, several task clusters), including: "The blending condition (25) likewise applies cluster by cluster, with φ̄_{j}/γ_{j}: retrieval is worth its upkeep only for the clusters whose drift it can absorb."'));
C.push(item('**Section 10.2**: "The second remark after Proposition 1 states when the threshold structure carries over to such a vector state."'));

// ---------------------------------------------------------------- Comment 8
C.push(H('Comment 8'));
C.push(comment('Section 9.2 "Halving the cost of an update lowers the optimal cost rate by only about 29%" should provide the derivation source (J ∝ √c, halved to 1/√2 ≈ 0.707, which is a decrease of about 29%, correct, but it is recommended to explicitly state it).'));
C.push(label('Response'));
C.push(P('Thank you; we now state the derivation explicitly. We also note that with forgetting the saving is smaller still, because only part of the optimal cost rate scales with the update cost.'));
C.push(label('Changes'));
C.push(item('**Section 9.2**:'));
C.push(quote('"By (12), J* = √(2c_{r}γα) is proportional to √c_{r}, so halving c_{r} multiplies J* by 1/√2 ≈ 0.707. The saving is smaller than the cost reduction because the scheduler responds by updating more often. With forgetting, the saving is smaller still, because halving c leaves βG and the permanent term αG in (17) unchanged."'));

C.push(P('We thank the reviewer again for these comments, which have clarified the scope of the structural result and the strength of the empirical claims.', { spacing: { before: 240, after: 140 } }));
C.push(P('Sincerely,', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));
C.push(P('Ook Lee (corresponding author) and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));
C.push(P('Department of Information Systems, Hanyang University, Seoul 04763, Republic of Korea', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));

const doc = new Document({
  creator: 'Ook Lee and Hannah Park',
  title: 'Response to Reviewer Comments',
  styles: { default: { document: { run: { font: FONT, size: 22 } } } },
  numbering: { config: [{ reference: 'bullets', levels: [{ level: 0, format: 'bullet', text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 567, hanging: 284 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1304, bottom: 1304, left: 1304, right: 1304 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18 })] })] }) },
    children: C,
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2], b); console.log('ok'); });
