---
title: "When Are LLM Digital Twins Worth Trusting? Incremental Validity and Decision Rules for Synthetic Evidence in Online Experimentation"
---

## 1. Introduction

Digital platforms run experiments continuously, testing defaults, price presentations, recommendation layouts, and headlines. Each test consumes traffic and time, so most candidate designs are never tested (Kohavi et al., 2020). Large language models (LLMs) suggest a shortcut. A "digital twin" conditions a model on a person's profile or past answers and asks how that person would respond (Argyle et al., 2023; Horton et al., 2023; Toubia et al., 2025). If twins behaved like users, a platform could screen many designs before spending human traffic.

The early evidence is mixed. Language models reproduce the direction of many classic effects (Aher et al., 2023; Horton et al., 2023), and fine-tuning on behavioral data improves prediction (Binz et al., 2025). Yet twins predict individuals poorly and behave as hyper-rational agents (Peng et al., 2026), and fidelity on one measure does not show that a twin can replace human measurement on another (Wang et al., 2026). Hullman et al. (2026) argue that simulations must be validated against held-out human data, and independent reports find weak LLM click prediction on headline tests and no benefit from personas (Maiorano, 2026; Persson et al., 2026).

A platform needs an answer for a specific kind of effect and a specific model configuration: is the twin informative about direction, about magnitude, or not at all, and is it informative enough to change a decision once the cost of human testing is counted? Current practice does not provide it. Validation is usually reported as agreement with human averages, which says nothing about whether a much cheaper predictor would agree just as well, and it is measured on whichever effects happen to be available.

We treat the twin as a measurement instrument and separate three questions: whether it ranks alternatives correctly (direction), whether it sizes effects correctly (calibration), and whether it improves decisions beyond an inexpensive alternative (incremental value). We evaluate these against a human A/B test that is itself noisy and consumes traffic. Exploratory simulations generated conjectures about boundary conditions, three pre-registered studies tested them, and a final decision study, designed after the confirmatory results and not pre-registered, evaluates 698 held-out headline A/B tests and twelve model versions.

The boundary-condition account is supported only in part. Default effects reverse with paradigm familiarity, naming a phenomenon in the prompt inflates canonical effects, and more reasoning lowers factual errors without lowering bias. In the field, twins rank headlines better than chance but compress differences to about a quarter of their size, personas make predictions worse, and twins do not detectably outperform a bag-of-words model trained on past tests. Validation on past tests helps choose a model but certifies little. We contribute a way of reading synthetic evidence that separates direction, calibration, and incremental value; evidence across effect types, persona architectures, and twelve model versions, including results that contradict our conjectures; and six design principles for experimentation pipelines.

## 2. Conceptual Framing

### 2.1 Synthetic agents as evidence instruments

Platform experimentation is an evaluation infrastructure (Hevner et al., 2004; Gregor, 2006), and a twin is a new instrument in it whose measurement properties are unknown. Validity is not a property of a test but of an interpretation of its scores for a purpose (Cronbach & Meehl, 1955), and what an experiment ultimately produces is a launch decision (Kohavi et al., 2020). We distinguish three kinds of evidence. A twin is direction-valid for an effect when the sign of its estimate matches the human sign with confidence that excludes zero, which suffices for ranking designs. It is magnitude-valid when its estimate falls inside the sampling uncertainty of the human effect. It has incremental value when it improves a decision beyond what an inexpensive predictor achieves (Sechrest, 1963). The decision-theoretic counterpart is the value of information: evidence is worth its cost to the extent that it reduces expected decision loss (Raiffa & Schlaifer, 1961; Howard, 1966). The reference point is a human test, which is neither free nor exact, and the same logic underlies the use of surrogate outcomes (Prentice, 1989; Persson et al., 2026).

### 2.2 Boundary conditions

An LLM answer draws on retrieved regularities about how people respond in text, on normative reasoning, and on conditioning on a persona. Defaults work partly because acting is costly (Jachimowicz et al., 2019; Lieder & Griffiths, 2020), framing and anchoring through cues in wording and numbers (Tversky & Kahneman, 1974; Kahneman & Tversky, 1979), the attraction effect through option structure (Huber et al., 1982), and fairness judgments through social preferences (Güth et al., 1982). Because training corpora describe the canonical experiments (Carlini et al., 2021; Carlini et al., 2023), a model may reproduce a canonical effect by recall. We derived four conjectures: a twin should be informative when the treatment operates through the text of the stimulus (V1), the effect is not mediated by effort or transaction costs (V2), the paradigm is not memorized (V3), and the agent's reasoning regime matches the human one (V4). Seven propositions follow (Table 1). They were formulated after exploratory simulations and tested on new data.

**Table 1.** Registered propositions and confirmatory verdicts

| | Registered prediction | Verdict |
|---|---|---|
| P1 | Cue-based effects (framing, anchoring) overshoot human effects on canonical paradigms (V1) | Not supported |
| P2 | Defaults: twin overshoots the canonical paradigm (organ donation), not the novel one (green energy) (V2, V3) | Supported |
| P3 | Twin discrepancy is larger on the canonical than on the novel default paradigm (V3) | Supported |
| P4 | Higher reasoning effort reduces cue-based effects and factual error (V4) | Error: supported; bias: not supported |
| P5 | Bias and factual error co-move positively within models (V4) | Not supported |
| P6 | Naming the phenomenon raises canonical effects (V3) | Supported |
| P7 | Field: twin winner agreement exceeds chance, is higher for cue-contrast tests, and overstates effects; no persona is no worse than persona (V1) | Chance and no-persona: supported; cue-contrast: not supported; overstates: not supported (effects are compressed) |

## 3. Research Design

### 3.1 Studies and status

Studies E1 and E2 were exploratory simulations that generated the propositions. Studies C1 (new simulated respondents, five models, three persona architectures), H6c (reasoning effort by temperature grid), and C2 (field test on public headline A/B tests) were run under two AsPredicted pre-registrations (#320110 and #320124) whose decision rules were fixed before the confirmatory output was analyzed. Study S (stability across two prompt templates and 13 model versions) is exploratory. Study D, the decision study, was designed after the confirmatory results were known and is not pre-registered. Departures from the registrations and corrections made during analysis are listed in the online appendix.

### 3.2 Human benchmarks, twins, and models

No new human data were collected. Benchmarks come from Twin-2K-500, which holds four survey waves of 2,058 US panelists (Toubia et al., 2025), from its mega-study of 19 pre-registered human studies (Peng et al., 2026), and from the Upworthy Research Archive of randomized headline tests (Matias et al., 2021). Human effects include an organ-donation default (+4.4 percentage points), a green-energy default (+24.7), loss framing (d = 0.76), anchoring, the attraction effect, and targeting fairness. Simulated respondents are Twin-2K-500 participants. Twins received demographics only, a persona summary, or demographics plus a research note naming the phenomena (a leakage check). The pre-registered studies used five model families (Claude Haiku 5.5, GPT-5.6 luna, Gemini 3.7 Flash, Grok 4.3, Llama 4 Maverick) at temperature 0.7 and low reasoning effort through one API aggregator. Study D used twelve model versions from eight developers with three draws per prompt and, for its persona arm, eight of them with the 14 demographic attributes of a randomly drawn panelist.

### 3.3 Measures in the field studies

Each test is one randomized headline experiment. The twin estimates the probability of clicking each variant, and its choice is the variant with the highest mean prediction. For Study D we applied the exclusion rules registered for C2: two to six variants, at least 1,000 impressions per variant, distinct headlines, and tests created outside the archive's documented randomization-problem window. A test is decisive when its two best variants differ at p < .05. We drew 250 validation and 1,000 evaluation decisive tests at random from separate archive packages and then applied the date and variant-count rules, which left 174 validation and 698 held-out tests. We first analyzed the unrestricted samples and re-ran every analysis when we noticed the omission; both versions are in the online appendix.

*Excess agreement* is the probability that the chosen variant is the observed best minus the chance rate 1/k. *Normalized regret* is the loss in click-through rate relative to the best variant, divided by the loss of a random choice (random = 1, perfect = 0). The reference predictors are a twelve-model ensemble, a bag-of-words model (ridge regression on TF-IDF features of headline and excerpt text, trained on 1,665 earlier tests), and a shortest-headline rule. A decision simulation gives a platform N impressions per test. It may run a human test on a set of variants with a share of the traffic, with binomial click noise and the clicks lost to inferior variants counted, and commit the rest to the observed winner. We vary N from 5,000 to 500,000 impressions and the testing share from 0 to 0.4, with 300 simulation draws per cell, and we repeat the analysis with each variant's deviation from its test mean shrunk by half and for the 112 tests with six variants. Uncertainty is quantified by bootstrapping over tests, and comparisons are paired.

## 4. Results

### 4.1 Laboratory-style paradigms and reasoning

The default dissociation is confirmed (Table 1). Twins overstate the canonical organ-donation default (pooled difference +8.7 points, interval 6.1 to 11.2; four of five models) and understate the novel green-energy default, where humans show 24.7 points (pooled −26.3, interval −29.8 to −22.8; five of five models). Naming the phenomenon raises canonical effects in all five models (+0.71 standardized units), which supports a leakage reading. Cue-based effects do not systematically overshoot: framing exceeds the human effect in two of five models and anchoring is on average below it. The attraction effect that was inflated in the exploratory simulations is near zero or negative for three of five models (−0.19, −0.36, and −0.29 log odds against a human effect of 0.37) and overshoots in two (0.90 and 1.91), and the sign of the fairness effect differs across models. The organ-donation overshoot depends on persona architecture: with demographics only it holds in three of five models and the pooled difference is negative (−4.0 points). Because the only cost-based effect we studied is also the one that varies in familiarity, V2 and V3 cannot be separated.

More reasoning reduces factual error (coefficient −0.025, interval −0.039 to −0.011; from about 7% to under 1% at high effort) but not bias. The bias index rises (+0.27, interval 0.08 to 0.46), and bias and error are negatively correlated within models (−0.19). Reasoning made twins more accurate about facts and not more like people.

### 4.2 Field headline tests

In the pre-registered test (C2), twins without a persona identify the winning headline more often than chance (+9.3 points, interval 6.6 to 12.1; five of five models). Personas remove the advantage (no persona minus persona +8.9 points, interval 6.5 to 11.6), and twin-predicted differences are about a quarter of the observed ones (disattenuated slope 0.26, interval 0.20 to 0.31). The theory-derived moderator is not supported (−1.6 points, interval −10.0 to 6.5).

Study D repeats the direction test with twelve models on 698 held-out decisive tests (Table 2). All models beat chance (excess agreement +0.082 to +0.225, normalized regret 0.686 to 0.884). The best twin closes about 31% of the gap between a random and a perfect choice and the typical twin about 23%. The twelve-model ensemble (regret 0.739) does not improve on the better single models. Persona conditioning lowers performance in every model: pooled excess agreement falls from +0.158 to +0.031 (difference −0.127, interval −0.148 to −0.105), and four of eight models end up at the level of a random choice. We cannot say whether personas mislead or merely add noise, because they are randomly drawn panelists and not the actual readers.

**Table 2.** Held-out headline tests (Study D): twin performance without a persona (698 decisive tests; validation on 174)

| Model | Validation excess | Held-out excess [95% CI] | Held-out regret |
|---|---|---|---|
| Qwen 3.8 Flash | +0.219 | +0.225 [0.189, 0.262] | 0.686 |
| DeepSeek V4.1 Flash | +0.185 | +0.214 [0.177, 0.249] | 0.705 |
| Gemma 4 31B | +0.168 | +0.207 [0.170, 0.244] | 0.707 |
| DeepSeek V4 Flash (Jul.) | +0.168 | +0.177 [0.141, 0.213] | 0.742 |
| Grok 4.3 | +0.122 | +0.161 [0.127, 0.197] | 0.764 |
| MiniMax M3.1 Flash | +0.139 | +0.165 [0.130, 0.200] | 0.765 |
| Qwen 3.7 Flash | +0.116 | +0.158 [0.124, 0.195] | 0.768 |
| GLM 5.3 Flash | +0.127 | +0.152 [0.116, 0.187] | 0.779 |
| Claude Haiku 5.5 | +0.168 | +0.136 [0.104, 0.169] | 0.810 |
| GPT-5.6 luna | +0.116 | +0.118 [0.082, 0.153] | 0.821 |
| Gemini 3.5 Flash Lite | +0.087 | +0.116 [0.083, 0.154] | 0.831 |
| GPT-6 luna | +0.036 | +0.082 [0.047, 0.116] | 0.884 |
| Twelve-model ensemble | | +0.187 [0.152, 0.224] | 0.739 |
| Bag-of-words (1,665 tests) | | +0.174 [0.137, 0.210] | 0.739 |
| Shortest-headline rule | | −0.034 | 1.058 |

*Notes.* Excess is agreement with the observed best variant minus the chance rate 1/k. Regret is normalized so that a random choice equals 1 and a perfect choice equals 0.

### 4.3 Incremental value and validation

The bag-of-words model reaches excess agreement of +0.174 and a regret of 0.739, the same as the ensemble. Its regret is not distinguishable from that of the average twin (−0.032, interval −0.087 to 0.023), of the ensemble (0.000, interval −0.068 to 0.066), or of the twin chosen on validation (+0.054, interval −0.013 to 0.123). The sample resolves differences of roughly 0.07, so we can neither show that a twin adds value over the baseline nor rule out a modest advantage. A shortest-headline rule does worse than chance (−0.034).

Validation on past tests predicts held-out performance: the rank correlation across the twelve models is 0.86. The twin chosen on validation (Qwen 3.8 Flash) is also the best on held-out tests, and it beats both the average model (difference −0.086, interval −0.122 to −0.050) and the ensemble (−0.054, interval −0.097 to −0.011). As a gate, however, validation discriminates little. A rule that trusts a model when the lower bound of its validation interval exceeds zero admits eleven of twelve models, and the one it rejects (GPT-6 luna) still beats chance on held-out tests. Validation is useful for choosing a model and only weakly useful for certifying one.

### 4.4 Decision value with noisy human tests

Promoting a twin's top variant without a human test has a normalized loss of 0.739 and is dominated by human testing at every traffic level. Pre-screening, in which a predictor sends its top three variants to a human test, beats testing all variants only when traffic per test is small (Table 3). At larger traffic the human test is precise enough on its own. The ensemble and bag-of-words pre-screens differ by no more than 0.005 in loss.

**Table 3.** Normalized decision loss by traffic per test (698 held-out decisive tests; random = 1, oracle = 0)

| Impressions per test | Human test, all variants | Ensemble pre-screen, top 3 | Bag-of-words pre-screen, top 3 |
|---|---|---|---|
| 5,000 | 0.550 | 0.513 (−0.037 [−0.058, −0.016]) | 0.509 (−0.041 [−0.061, −0.019]) |
| 20,000 | 0.317 | 0.359 (+0.043 [0.018, 0.068]) | 0.356 (+0.039 [0.015, 0.065]) |
| 100,000 | 0.133 | 0.238 (+0.105 [0.078, 0.133]) | 0.235 (+0.102 [0.076, 0.129]) |
| 500,000 | 0.054 | 0.184 (+0.131 [0.103, 0.161]) | 0.182 (+0.128 [0.101, 0.156]) |

*Notes.* Parentheses show paired differences from the human test (negative favors the pre-screen) with 95% bootstrap intervals. Each policy uses the traffic share for testing that minimizes its own loss, so all columns are mildly optimistic.

The result is sensitive to how the true click rates are defined. If true differences are half of those observed, as they would be after selecting winners on noisy data, pre-screening also wins at 20,000 impressions (ensemble −0.039, interval −0.060 to −0.016) but still not at 100,000 or more. Using the gap between the ensemble's top two variants as a confidence signal to defer uncertain tests to people does not detectably beat random deferral (differences −0.022 to −0.032 at 28 to 69 percent deferral).

### 4.5 Stability across templates and model versions

Prompt template matters little: classification of effects into validity levels agrees between templates for 86% of model–effect pairs (kappa 0.75). Errors, however, belong to model versions: 68% of the variance of standardized discrepancies is a model-by-effect interaction and 25% a model main effect. Across 26 configurations (13 models and two templates), direction was valid in at least three quarters of them for anchoring, framing, attraction, and fairness, but magnitude was valid in only 4% to 27%, and defaults were direction-valid in only 15%. Newer models were not uniformly better. GPT-6 luna did worse than its predecessor GPT-5.6 luna (held-out excess +0.082 against +0.118), whereas the newer DeepSeek and Qwen versions did better (Table 4 summarizes the validity map).

**Table 4.** Validity map: share of 26 configurations (13 models and two templates) with each validity level

| Effect | Direction valid | Magnitude valid | Reading |
|---|---|---|---|
| Anchoring (two items) | 100% | 12–15% | Direction only; size with a human pilot |
| Loss framing | 92% | 8% | Direction only; one model produced extreme effects |
| Attraction (decoy) | 85% | 12% | Model-specific validation needed |
| Fairness (targeted vs broad) | 77% | 27% | Model-dependent |
| Defaults (canonical and novel) | 15% | 4–15% | Not usable; sign depends on paradigm familiarity |
| Headline treatments (field) | +9 points above chance, no persona | slope 0.26 | Weak prior only |

## 5. Six Design Principles

The results suggest how an experimentation team should treat synthetic evidence. In the sense of Gregor and Hevner (2013), what follows is early design knowledge derived from evidence and not tested in a deployed pipeline.

*Principle 1: Benchmark every twin against a cheap alternative.* A platform with a history of its own tests should train a text model on it first and require the twin to beat it on held-out tests. A platform without such a history may have no alternative.

*Principle 2: Use validation to choose among configurations, not to certify one.* A validation sample ranked models well and picked the best one, but a "beats chance" gate admitted eleven of twelve.

*Principle 3: Treat persona conditioning as a hypothesis, not a default.* Demographic personas reduced accuracy in all eight models, so the no-persona configuration should be the default for text-based preference tasks without reader-level data.

*Principle 4: Order alternatives with twins, never size them, and narrow a candidate set only when human testing capacity binds.* Twin-predicted differences were compressed to about a quarter of the observed ones. Keep a generous share (the top three, not the top two), and do not decide without a human test.

*Principle 5: Classify the effect and the paradigm first.* Default effects reversed with paradigm familiarity and naming a canonical phenomenon inflated its effect, which points to recall. Twin output should not serve as evidence for cost-driven effects or paradigms that resemble well-known experiments, and for cue-based effects it supports direction only.

*Principle 6: Revalidate on every model change and document the configuration.* Report the model identifier and access date, persona architecture, prompt template, reasoning setting, validation result, baseline comparison, and share of unusable responses, so that synthetic evidence can be audited.

## 6. Discussion and Limitations

The boundary-condition account survived only in part. The textual-channel condition (V1) is necessary but not sufficient, because cue-based effects were direction-valid without systematically overshooting. Extended reasoning did not move twins toward human responding (V4), which implies that capability gains do not improve the usefulness of AI agents as models of users in any monotone way. The familiarity condition (V3) received the clearest support. The field results suggest a hypothesis, not a finding: twin predictions of headlines behave like those of a text model trained on past examples, so their value may come from text-level regularities in the training corpus and not from simulating a reader. For practice, twins are a screening instrument for the direction of cue-based changes, to be benchmarked against the platform's own history and kept away from default and friction design. For researchers who use synthetic participants, the results argue for pre-specifying validation, reporting configuration details, separating canonical from novel paradigms, and reporting comparisons with simple baselines. For governance, they caution against evaluating defaults and other choice architectures with twins, where the failures we document are largest and most consequential for users.

Several limitations apply. The laboratory-style benchmarks come from one US online panel and seven effects, and the field benchmark is one archive of headline tests from 2013 to 2015 that models may partly have memorized. Results describe model versions of October and December 2026 and will date. The stability and decision studies were not pre-registered, and our first analysis of Study D omitted the exclusion rules registered for C2, which we corrected and report. The decision analysis takes observed click rates as true, chooses each policy's testing share on the same tests, omits the fixed costs of testing, and covers few variants per test. Some stimulus strings carry HTML character references (for example &rsquo;) inherited from the mega-study text. [Authors to confirm that the twins received them as stored.] A post hoc check with single-item prompts found that decoding them changed the default effect of two of five models materially (Claude Haiku 5.5, organ donation, by 20.0 points; GPT-5.6 luna, green energy, by 36.0 points), so the model-specific default results should be read with this in mind. Further tests with independent human data are needed, in particular cost-based effects with canonical and novel versions.

Synthetic agents are neither valid nor invalid in general. In our data they carried information about the direction of cue-based effects, were unreliable about magnitudes and cost-based effects, and gave a weak, compressed field signal that we could not show to beat a bag-of-words baseline. Their errors belong to model versions. The practical answer to when a twin can be trusted is a documented, version-specific validation for the type of effect at hand, a comparison with a cheap baseline, and a human test wherever the decision matters.

## Data and Code Availability

Prompts, model outputs, analysis code, the two pre-registrations, and the commit history are in the project repository [link to be added for review]. Human benchmarks derive from the public Twin-2K-500 datasets and the Upworthy Research Archive.

## Disclosure of Generative AI Assistance

An AI model (Anthropic's Claude) assisted with the study design discussion, the simulation and analysis code, the analyses, and the drafting and revision of this manuscript. The authors reviewed and approved the design decisions, the interpretation of the results, and the final text. [Authors to confirm this statement.]

## References
