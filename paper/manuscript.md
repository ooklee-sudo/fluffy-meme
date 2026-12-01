---
title: "When Are LLM Digital Twins Worth Trusting? Incremental Validity and Decision Rules for Synthetic Evidence in Online Experimentation"
---

## Abstract

Digital platforms have begun to consider LLM-based synthetic agents, or digital twins, as a way to pre-screen experimental designs before spending human traffic. Whether such evidence deserves trust is usually settled with a single agreement statistic, which cannot tell a platform whether the twin adds anything that a cheaper instrument would not. We treat the twin as an evidence instrument and ask three questions: does it rank alternatives correctly, does it size effects correctly, and does it improve decisions over inexpensive alternatives once the cost of human testing is counted? We examine a boundary-condition account in three pre-registered studies and extend the analysis with a decision study of 1,000 held-out headline A/B tests and twelve model versions. Twins ranked cue-based effects better than chance but compressed their magnitudes, with a calibration slope of about 0.26. Default effects reversed with paradigm familiarity, naming a theory in the prompt inflated canonical effects, and additional reasoning lowered factual errors without lowering bias. In the field data, the better twins did no measurably better than a bag-of-words model trained on past tests, demographic personas pushed accuracy close to chance in all eight models we tested, and a twin-based pre-screen outperformed human testing alone only when traffic per test was scarce. A short validation set helped choose among model versions but could not certify any of them. We distill these findings into six design principles for the use of synthetic evidence in experimentation pipelines.

**Keywords:** synthetic agents; digital twins; large language models; online experimentation; incremental validity; design knowledge

## 1. Introduction

Digital platforms run experiments continuously. They test defaults in enrollment flows, the way prices are presented, the layout of recommendations, and the wording of headlines. Each test consumes traffic and time, and sometimes user goodwill, so most candidate designs are never tested at all (Kohavi et al. 2020). Large language models (LLMs) suggest an inviting shortcut. A "digital twin" conditions a model on a person's profile or past answers and asks how that person would respond (Argyle et al. 2023, Horton et al. 2023, Toubia et al. 2025). If twins behaved like users, a platform could screen thousands of designs before committing human traffic, and researchers could run pilot studies at close to zero marginal cost.

The early evidence is mixed in an instructive way. Language models reproduce the direction of many classic behavioral effects (Aher et al. 2023, Horton et al. 2023), and models fine-tuned on behavioral corpora predict human choices better than off-the-shelf ones (Binz et al. 2025). At the individual level, however, twins are weak predictors and tend to behave as hyper-rational agents (Peng et al. 2026), and behavioral fidelity on one measure does not by itself show that a twin can replace human measurement on another (Wang et al. 2026). Hullman et al. (2026) argue that simulations should be validated against held-out human data because memorization and bias threaten their validity, and independent reports on headline testing find that LLM click predictions are weak and that persona conditioning does not help (Persson et al. 2026, Maiorano 2026).

What this literature has not yet given a platform is an answer to the question it actually faces. A design team does not need to know whether twins "think like humans." It needs to know, for a particular kind of effect and a particular model configuration, whether the twin's output is informative about direction, informative about magnitude, or not informative at all, and whether it is informative enough to change a decision once the cost of testing with people is taken into account. Two features of current practice make that answer hard to read off the existing evidence. First, validation is typically reported as agreement with the human average, which says nothing about whether a much cheaper predictor would agree just as well. Second, agreement is measured on whichever effects happen to be available, so a result for a famous framing experiment is easily mistaken for a result about framing in general, or about the platform's own designs.

This paper treats the twin as a measurement instrument whose properties are to be established rather than assumed. We separate three questions that are often run together: whether the twin ranks alternatives in the right order (direction), whether it sizes effects correctly (calibration), and whether it improves decisions beyond what an inexpensive alternative achieves (incremental value). We then add the economics that a platform cannot ignore, namely that the benchmark for a twin is not a perfect human experiment but a human experiment that is noisy and consumes traffic.

We pursue these questions with a design that keeps exploration and confirmation apart. Exploratory simulations generated a set of conjectures about when twins should succeed, which we state as boundary conditions on the effect and the agent. Three studies, run under pre-registrations that fixed predictions and decision rules before the data were generated, then tested those conjectures with new simulated respondents, a reasoning-by-temperature grid, and a field test on public headline A/B tests. A further study examined how stable the findings are across prompt templates and model versions. Finally, after the confirmatory results were known, we ran a decision study on 1,000 held-out headline tests and twelve model versions that asks the question a platform would ask: compared with a bag-of-words model trained on past tests, and compared with testing with people, when does a twin add value? That final study was not pre-registered, and we label it accordingly.

The results support the boundary-condition account only in part, and we report where it fails. Default effects reverse with paradigm familiarity in every model family, which points to recall of canonical paradigms rather than generalization of mechanism. Naming the phenomenon in the prompt inflates canonical effects. More reasoning reduces factual errors but does not reduce bias. In the field, twins rank headline variants better than chance, but their predicted differences are compressed to roughly a quarter of the observed ones, personas make predictions worse, and none of the twins detectably outperforms a bag-of-words model trained on a couple of thousand earlier tests. Twin-based pre-screening beats human testing alone only when traffic per test is small. Validation on a short set of past tests helps pick a better model but does not certify one, and model errors change between generations.

We make three contributions. First, we offer a way of reading synthetic evidence that separates direction, calibration, and incremental value, and that places the twin within the economics of testing; the incremental-value criterion in particular is absent from most validation studies of synthetic agents. Second, we provide evidence on where the boundary conditions held and where they did not, across effect types, persona architectures, prompt templates, and twelve model versions, including results that contradict our own conjectures. Third, we translate the evidence into six design principles for experimentation pipelines and a documentation standard that lets synthetic evidence be audited. These contributions bear on the design of experimentation infrastructure, on the methodology of information systems research that uses synthetic participants, and on the governance of AI-mediated choice architectures.

Section 2 develops the conceptual framing and the conjectures. Section 3 describes the studies and their evidentiary status. Section 4 reports the results. Section 5 derives the design principles, and Section 6 discusses implications and limitations.

## 2. Conceptual Framing

### 2.1 Synthetic agents as evidence instruments

Platform experimentation is an evaluation infrastructure: a sociotechnical system that produces evidence about design alternatives (Hevner et al. 2004, Gregor 2006). Introducing synthetic agents adds a new instrument to that system, and the instrument's measurement properties are unknown. A good instrument has known validity conditions, known failure modes, and known stability over time. We therefore ask under which conditions a twin's readings can be trusted for the purpose a platform has in mind, rather than asking whether the twin resembles a person. The distinction matters because the first question can be answered with behavioral data, whereas the second cannot be settled by behavioral output alone.

The psychometric tradition offers a useful vocabulary. Validity is not a property of a test but of an interpretation of its scores for a purpose, and it accumulates through a network of evidence (Cronbach and Meehl 1955). The experimentation literature adds that what a test ultimately produces is a launch decision and not a score (Kohavi et al. 2020). A twin that agrees with human averages on a handful of famous effects has shown something, but not necessarily what a launch decision requires.

### 2.2 Direction, calibration, and incremental value

We distinguish three levels of evidence that a twin may or may not provide for a given class of effects.

*Direction.* A twin is direction-valid for an effect when the sign of its estimate matches the human sign with confidence that excludes zero. Direction validity is sufficient for ranking designs, which is the use most platforms have in mind for pre-screening.

*Calibration.* A twin is magnitude-valid when its estimate falls inside the sampling uncertainty of the human effect. For field outcomes we also evaluate calibration as a slope of predicted on observed differences, corrected for the sampling noise in the observed differences. A twin can rank well and still be badly calibrated, and a platform that sizes effects from a compressed signal will systematically misjudge the value of a change.

*Incremental value.* A twin has incremental value when it improves a decision beyond what a cheaper instrument achieves. The idea of incremental validity comes from psychometrics (Sechrest 1963): a predictor is worth its cost only if it adds information to predictors that are already available. For a platform, the relevant comparison is a statistical model trained on the platform's own history of tests, which costs almost nothing to run. Whether a twin adds anything to such a model is an empirical question that agreement statistics cannot answer.

The decision-theoretic counterpart is the value of information (Raiffa and Schlaifer 1961, Howard 1966). Evidence is valuable to the extent that it reduces expected decision loss, net of what it costs to acquire. Here the reference point is a human A/B test, and a human test is neither free nor exact. It consumes traffic that would otherwise go to the better design, and its outcome is a noisy estimate. A fair evaluation of a twin must therefore compare it with a realistic human test rather than with an oracle. The same logic underlies the use of surrogate outcomes in other fields (Prentice 1989), and Persson et al. (2026) apply a surrogacy framework to LLM-based A/B testing; we complement that work with an empirical evaluation of when twin predictions earn their place in a decision.

### 2.3 Why twin responses may or may not reproduce human effects

An LLM's answer to a decision scenario is generated from at least three sources: retrieved regularities about how people respond in text, normative reasoning, and conditioning on the supplied persona. Human biases arise from additional processes that a text-only agent does not bear. Defaults work in part because acting costs effort and attention (Jachimowicz et al. 2019, Lieder and Griffiths 2020). Framing and anchoring work through cues in the wording and numbers of the stimulus (Tversky and Kahneman 1974, Kahneman and Tversky 1979), the attraction effect through the structure of the option set (Huber et al. 1982), and fairness judgments through social preferences (Güth et al. 1982). Because training corpora contain many descriptions of the canonical experiments (Carlini et al. 2021, 2023), a model may reproduce a canonical effect by recall instead of by generalizing the mechanism. Reasoning budgets introduce a further regime: extended deliberation may push responses toward normative answers, or it may elaborate cues in the stimulus and amplify cue-driven effects.

From these considerations we derived four boundary conditions, which we treat as conjectures to be tested and not as established facts. A twin should be informative about a treatment effect when (V1) the treatment operates through information carried by the text of the stimulus, (V2) the effect is not mediated by effort or transaction costs that a text-only agent does not bear, (V3) the paradigm is not memorized, and (V4) the agent's reasoning regime matches the human decision regime. Seven propositions follow (Table 1). P1 to P3 and P6 concern effect types and prompt content (V1 to V3), P4 and P5 concern reasoning and its relation to errors (V4), and P7 concerns the field setting (V1). The propositions were formulated after exploratory simulations, so they are hypotheses tested on new data and not findings from the exploratory data.

**Table 1.** Propositions, registered predictions, and confirmatory verdicts

| | Registered prediction | Study and test | Verdict |
|---|---|---|---|
| P1 | Cue-based effects (framing, anchoring) overshoot human effects on canonical paradigms (V1) | C1, persona summary, ≥4 of 5 models | Not supported (framing 2/5; anchoring below human) |
| P2 | Defaults: twin overshoots the canonical paradigm (organ donation) and not the novel one (green energy) (V2, V3) | C1 | Supported (organ 4/5 models; green 5/5) |
| P3 | Twin discrepancy is larger on the canonical than on the novel default paradigm (V3) | C1 | Supported (5/5 models) |
| P4 | Higher reasoning effort reduces cue-based effects and factual error (V4) | H6c, 36 cells | Error: supported. Bias: not supported; bias rises with reasoning |
| P5 | Bias and factual error co-move positively within models (V4) | H6c | Not supported (within-model correlation −0.19) |
| P6 | Naming the phenomenon raises canonical effects (V3) | C1, theory-explicit vs demographics-only | Supported (5/5 models) |
| P7 | Field: twin winner agreement exceeds chance, is higher for cue-contrast tests (a), overstates effects (b), no-persona is no worse than persona (c), and no-persona is above chance (d) (V1) | C2, 999 tests | (a) not supported; (b) not supported, twins compress; (c) and (d) supported |

*Notes.* Verdicts are reported in Section 4.


## 3. Research Design

### 3.1 Studies and evidentiary status

Table 2 lists the studies. Studies E1 and E2 are exploratory: they were run and examined before the propositions were stated. Studies C1, H6c, and C2 are confirmatory and were run under two AsPredicted pre-registrations (#320110 and #320124) whose decision rules were coded and committed before the confirmatory output was analyzed. Study S, on stability across prompt templates and model generations, was prompted by the confirmatory results and is exploratory. Study D, the decision study, was designed after the confirmatory results were known. It re-evaluates the field setting with a larger set of models, adds baselines and a cost model, and replicates the persona comparison. Study D is not pre-registered. The registered text, the analysis code, and a log of deviations are in the project repository, and Online Appendix A lists the deviations.

**Table 2.** Studies, units, and registration status

| Study | Purpose and status | Units | Configuration |
|---|---|---|---|
| E1 | Exploratory twin simulations (not registered) | 772 mega-study respondents; defaults, attraction, fairness | 5 models × 3 persona architectures, template A; about 36,000 calls |
| E2 | Exploratory reasoning-by-temperature pilot (not registered) | 100 respondents per task | 4 models × 9 cells; 14,400 calls |
| C1 | Confirmatory twin study (#320110) | 600 new respondents; 9 items | 5 models × 3 architectures, template B; 9,000 calls |
| H6c | Confirmatory reasoning grid (#320110) | 100 new respondents; booklet and two factual batteries | 4 models × 3 effort levels × 3 temperatures; 10,800 calls |
| C2 | Confirmatory field test (#320124) | 999 Upworthy headline tests | 5 models × persona/no persona × 5 draws; 50,000 calls |
| S | Stability across templates and generations (exploratory) | 200 new respondents | 13 model versions × 2 templates, persona summary; 5,200 calls |
| D | Decision study (exploratory, not registered) | 1,000 held-out Upworthy tests; 250 validation tests | 12 model versions, no persona, 3 draws; 8 models with persona, 3 draws; about 69,000 calls (including validation) |

### 3.2 Human benchmarks

No new human data were collected. Human benchmarks come from three public sources. Twin-2K-500 comprises 2,058 US panelists who completed four survey waves, including classic heuristics-and-biases items and a repeat wave (Toubia et al. 2025). Its accompanying mega-study ran 19 new pre-registered human studies after the twins were built (Peng et al. 2026). The Upworthy Research Archive records randomized headline tests run by a media site (Matias et al. 2021). We computed the human effects in Table 3 from the public responses, coding conditions from the displayed survey text. The raw condition tag in the targeting-fairness file is inverted relative to the text shown to participants, and we note this here for the data providers. Simulated respondents in the laboratory-style studies are Twin-2K-500 participants. The exploratory studies used the 772 participants who appear in the three mega-study files, and the confirmatory studies used respondents who appear in none of those files or in earlier confirmatory samples.

**Table 3.** Public human benchmarks used in the laboratory-style studies

| Effect | Human estimate | 95% interval | Source |
|---|---|---|---|
| Organ-donation default (canonical) | +4.4 percentage points | −3.5 to 12.3 | Mega-study, n = 600 |
| Green-energy default (novel) | +24.7 percentage points | 16.9 to 32.4 | Mega-study, n = 600 |
| Attraction effect (three choice sets) | log odds ratio 0.37 | 0.11 to 0.62 | Mega-study, about 165 per cell |
| Targeting fairness (targeted vs broad) | d = −0.54 | −0.75 to −0.33 (approximate) | Mega-study, n = 357 |
| Loss framing (loss vs gain) | d = 0.76 | 0.67 to 0.85 | Twin-2K-500, wave 4 |
| Anchoring, African UN members | d(log) = 0.78 | 0.69 to 0.87 | Twin-2K-500, wave 4 |
| Anchoring, redwood height | d(log) = 1.69 | 1.59 to 1.79 | Twin-2K-500, wave 4 |

### 3.3 Twin construction, models, and prompts

Three persona architectures were used in the laboratory-style studies. The demographics-only twin receives 14 demographic attributes. The persona-summary twin receives the Twin-2K-500 text summary of the participant's answers to the earlier waves. The theory-explicit twin receives the demographic profile plus a research note naming the phenomena in the survey, which serves as a leakage check. The pre-registered studies used five model families from five developers: Claude Haiku 5.5, GPT-5.6 luna, Gemini 3.7 Flash, Grok 4.3, and Llama 4 Maverick. Study S adds earlier and later versions within families, for 13 model versions in total. All models were called through one API aggregator at temperature 0.7 and low reasoning effort unless a study varied those settings. Template A reproduces the survey-text format of the mega-study, and Template B, used in the confirmatory studies, rewrites the instructions and the answer format.

Study D used twelve model versions from eight developers: Claude Haiku 5.5, GPT-5.6 luna and GPT-6 luna, DeepSeek V4 Flash (July 2026) and V4.1 Flash, Qwen 3.7 Flash and 3.8 Flash, Gemini 3.5 Flash Lite, Gemma 4 31B, Grok 4.3, GLM 5.3 Flash, and MiniMax M3.1 Flash. Models were called at temperature 0.7 with low reasoning effort and an output limit of 4,000 tokens, which was necessary because several models spend their reasoning tokens before producing an answer. Each prompt was sent three times. A response that could not be parsed was asked for again up to three times; only 5 of 36,000 held-out calls in the no-persona runs and 2 of 24,000 in the persona runs remained unusable. The no-persona prompt asked the model to act as a typical adult in the United States who uses social media. The persona prompt told the model to role-play a real person and supplied 14 demographic attributes (region, sex assigned at birth, age group, education, race or origin, citizenship, marital status, religion, religious-service attendance, party identification, family income, political views, household size, employment status) drawn at random from the 2,058 Twin-2K-500 panelists for each call. Because Upworthy does not record reader demographics, the persona is a plausible reader and not the actual reader of any particular test.

### 3.4 Measures and analysis rules for the laboratory-style studies

Effects are expressed in the units of Table 3. For each model and persona architecture, effects are estimated on respondent-level bootstrap samples. A proposition is supported if its sign holds in at least four of five models and the pooled bootstrap interval, averaged over models, excludes the null. It is partly supported if the sign holds in at least four models but the interval includes the null, and otherwise it is not supported. Benjamini–Hochberg adjustment (Benjamini and Hochberg 1995) is applied across the registered tests in each study. For the validity map we classify each effect and configuration as magnitude-valid when the twin estimate lies inside the 95% interval of the human effect, direction-valid when the sign matches and the twin interval excludes zero, and invalid otherwise.

The reasoning grid (H6c) varies reasoning effort (three levels) and temperature (0, 0.7, 1.2) for four models. Bias is the average ratio of twin to human effects for framing, attraction, and anchoring. Factual error is the share of 16 answerable general-knowledge items answered wrongly, with an explicit "not sure" option. Fabrication is the share of invented-entity items answered with a non-abstain option, measured with and without an abstention prompt.

### 3.5 Measures and analysis rules for the field studies

In the field studies each test is one randomized headline experiment from the Upworthy archive, and the twin is asked to estimate the probability that it would click on each variant. The observed click-through rate (CTR) of each variant is the human benchmark.

For the pre-registered field test (C2) we evaluate winner agreement among tests whose arms differ at p < .05, expressed as excess over the chance rate of the test, the rank correlation across arms, and a calibration slope of predicted on observed log-odds differences that is corrected for the sampling noise of the observed differences.

For Study D we built the test set as follows. We kept tests with at least two variants, at least 1,000 impressions per variant, and distinct headlines across variants, since otherwise the text cannot identify the winner. A test is *decisive* when its best and second-best variants differ at p < .05 in a two-proportion test. The archive's exploratory packages yielded 2,218 eligible tests (333 decisive) and its confirmatory packages 10,855 (1,575 decisive); the two sets share no tests. We drew 250 decisive tests from the first set as a validation sample, and 1,000 decisive tests from the second as the held-out evaluation sample. Eligible tests have 4.56 variants on average. The twin's choice for a test is the variant with the highest mean predicted click probability across draws.

We report two outcomes. *Excess agreement* is the probability that the chosen variant is the observed best minus the chance rate of 1/k for a test with k variants. *Normalized regret* for a test is the difference between the best variant's CTR and the chosen variant's CTR, divided by the difference between the best variant's CTR and the mean CTR across variants; a random choice has an expected value of 1 and a perfect choice a value of 0. Uncertainty is quantified with bootstrap resampling over tests, and policy comparisons use paired differences on the same tests.

The reference predictors are a twelve-model ensemble (the average of within-test standardized predictions), a bag-of-words model, and a shortest-headline rule. The bag-of-words model is a ridge regression on unigram and bigram TF-IDF features of headline and excerpt text, trained on all 2,218 tests from the first set with each variant's CTR relative to its test mean as the target. It uses no external language model and is trained and applied in seconds.

For the decision analysis with noisy human testing, a platform has N impressions to allocate to a test. It may screen variants with a predictor, run a human A/B test on a set of variants using a share ρ of the traffic split equally across them, and then commit the remaining traffic to the observed winner. Observed winners are drawn from binomial clicks, so the human test is noisy, and the traffic spent on inferior variants during the test counts as lost clicks. Loss is normalized as above, so that a random promotion to all N impressions equals 1. We compare no testing (promote the predictor's top variant), testing all variants, and testing only the top two or three variants according to a predictor. N ranges from 5,000 to 500,000 impressions, ρ over a grid from 0 to 0.4, and each cell uses 300 simulation draws. Because the "true" CTR in this simulation is the observed CTR, which carries its own sampling noise, we repeat the analysis with each variant's deviation from the test mean shrunk by half, and for the 138 tests with at least six variants.

## 4. Results

### 4.1 Laboratory-style paradigms (Study 1)

Table 1 summarizes the registered predictions and their verdicts. The default dissociation is confirmed. Twins overstate the canonical organ-donation default relative to the human effect of 4.4 percentage points in four of five models (pooled difference +8.7 points, interval 6.1 to 11.2), and they understate the novel green-energy default in all five models, in which humans show a 24.7-point effect (pooled difference −26.3 points, interval −29.8 to −22.8). The contrast between the two paradigms is negative in all five models (pooled −35.0 points). Naming the phenomenon in the prompt raises canonical effects in all five models (pooled +0.71 standardized units), which supports a leakage reading.

The prediction that cue-based effects overshoot in canonical paradigms is not supported. Framing exceeded the human effect in only two of five models (and was extreme in one, whose framing effect reached a standardized difference of about six), and anchoring was on average below the human effect. A robustness check with demographics-only twins shows that the organ-donation overshoot depends on persona architecture: with demographics only it holds in three of five models and the pooled difference is negative (−4.0 points, interval −6.0 to −2.1). The attraction effect that was inflated in the exploratory simulations is near zero or negative for three of five models in C1 (persona summary: −0.19, −0.36, and −0.29 log odds against a human effect of 0.37), whereas two models overshoot (0.90 and 1.91). Effects in the fairness study differ in sign across models.

Two conclusions follow. The strong dissociation between a canonical and a novel default is consistent with recall of canonical paradigms and not with generalized mechanism, and the leakage result points the same way. But because our only cost-based effect is also the one that differs in familiarity, we cannot separate V2 from V3 for defaults, and a cleaner test would need cost-based effects with both canonical and novel versions.

### 4.2 Reasoning and bias (H6c)

Higher reasoning effort reduces factual error: the coefficient on reasoning level is −0.025 (interval −0.039 to −0.011), and error falls from about 7% without reasoning, for the three models that allow it, to under 1% at high effort. The registered prediction that reasoning reduces bias is rejected. The coefficient on the bias index is positive (+0.27, interval 0.08 to 0.46), and the framing effect rises with reasoning (+0.34, interval 0.03 to 0.65), with the predicted sign in only one of four models. The attraction effect shows no reliable relation to reasoning. The prediction that bias and factual error move together is also not supported: within models the two are negatively correlated (−0.19), and only one of four models shows the registered positive sign. Fabrication on invented entities was essentially zero in all cells, with and without the abstention prompt, so the hallucination component of the resource-rational account could not be tested with this instrument. Temperature had no reliable effect. Reasoning, in short, made the twins more accurate about facts and not more like people.

### 4.3 Field headline tests: direction, calibration, and personas

*Pre-registered test (C2).* Without a persona, twin predictions identify the winning headline more often than chance. Excess agreement over the test-specific chance rate is +9.3 percentage points (interval 6.6 to 12.1), and the sign holds in all five models. With demographic personas excess agreement is about zero, so the no-persona arm outperforms the persona arm by 8.9 points (interval 6.5 to 11.6). The theory-derived moderator is not supported: the advantage of cue-contrast tests over non-cue tests is −1.6 points (interval −10.0 to 6.5). Nor do twins overstate effects. The disattenuated calibration slope in cue-contrast tests is 0.26 (interval 0.20 to 0.31), so twin-predicted differences are roughly a quarter of the observed ones. Twin predictions behave as a weak ranking signal with compressed magnitudes.

*Decision study (D).* Study D repeats the direction test with twelve model versions on 1,000 held-out decisive tests. All twelve models rank headline variants better than chance (Table 4). Excess agreement ranges from +0.080 to +0.207, with every interval above zero, and normalized regret from 0.707 to 0.879. Put differently, the best twins close about 29 percent of the gap between a random choice and a perfect one, and the typical twin closes about 22 percent. The twelve-model ensemble does no better than the best single models (excess +0.177, regret 0.754).

**Table 4.** Held-out headline tests (Study D): twin performance without a persona (1,000 decisive tests; validation on 250 decisive tests)

| Model | Validation excess | Held-out excess [95% CI] | Held-out regret |
|---|---|---|---|
| Gemma 4 31B | +0.170 | +0.205 [0.174, 0.237] | 0.707 |
| DeepSeek V4.1 Flash | +0.178 | +0.207 [0.177, 0.238] | 0.713 |
| Qwen 3.8 Flash | +0.202 | +0.203 [0.173, 0.233] | 0.718 |
| DeepSeek V4 Flash (Jul.) | +0.142 | +0.180 [0.149, 0.209] | 0.740 |
| MiniMax M3.1 Flash | +0.146 | +0.159 [0.130, 0.190] | 0.771 |
| Grok 4.3 | +0.110 | +0.150 [0.120, 0.181] | 0.778 |
| Qwen 3.7 Flash | +0.146 | +0.148 [0.115, 0.178] | 0.780 |
| GLM 5.3 Flash | +0.134 | +0.144 [0.114, 0.174] | 0.794 |
| Gemini 3.5 Flash Lite | +0.094 | +0.128 [0.099, 0.157] | 0.820 |
| GPT-5.6 luna | +0.130 | +0.113 [0.083, 0.143] | 0.823 |
| Claude Haiku 5.5 | +0.178 | +0.124 [0.095, 0.154] | 0.825 |
| GPT-6 luna | +0.062 | +0.080 [0.053, 0.109] | 0.879 |
| Twelve-model ensemble | | +0.177 [0.145, 0.208] | 0.754 |
| Bag-of-words (trained on 2,218 tests) | | +0.189 [0.159, 0.219] | 0.717 |
| Shortest-headline rule | | −0.038 | 1.069 |

*Notes.* Excess is agreement with the observed best variant minus the chance rate of 1/k. Regret is normalized so that a random choice equals 1 and a perfect choice equals 0.

The persona comparison replicates the pre-registered finding and strengthens it. Using the same tests, the same eight models, and the same number of draws, persona conditioning lowers performance in every model. Pooled over models, excess agreement falls from +0.152 without a persona to +0.037 with one (difference −0.115, interval −0.134 to −0.096), and normalized regret rises by 0.167 (interval 0.142 to 0.192). The per-model increases in regret range from 0.103 to 0.256, and no interval includes zero. With personas, three of the eight models have a regret of 0.99 to 1.00, which is the level of a random choice. The ensemble also suffers: regret rises from 0.751 to 0.946 (difference +0.196, interval 0.151 to 0.239). We cannot say whether personas harm because they supply misleading information about readers or simply because a randomly assigned persona adds noise to each of only three draws. We did not match personas to actual readers, and a test of that kind would require reader-level data.

### 4.4 Incremental value: twins against a bag-of-words model

The bag-of-words model trained on earlier tests achieves excess agreement of +0.189 and normalized regret of 0.717 on the same held-out tests (Table 4). Using paired differences in regret, it is better than the average twin (−0.062, interval −0.109 to −0.014) and statistically indistinguishable from the model chosen on the validation sample (−0.001, interval −0.059 to 0.056) and from the twelve-model ensemble (−0.037, interval −0.093 to 0.017). A simple rule that picks the shortest headline does worse than chance (excess −0.038), which shows that agreement above chance is not a given for any cheap rule.

A fair reading of this comparison has two parts. The bag-of-words model requires a labeled history, here about 2,200 tests from the same archive, while the twin works without any history, so the twin remains attractive for a platform that has none. But a platform that runs experiments continuously will usually have such a history, and for that platform the question of whether a twin adds anything has a clear answer in these data: not detectably. We did not test whether combining the two improves on either alone.

### 4.5 Validation sets: choosing a model versus certifying it

Validation on a short sample of past tests carries information about held-out performance. Across the twelve models the rank correlation between validation and held-out excess agreement is 0.67 (p = .017). The model chosen on the validation sample (Qwen 3.8 Flash) had lower held-out regret than the average model (difference −0.061, interval −0.090 to −0.030) and was statistically indistinguishable from the best model in hindsight (+0.011, interval −0.033 to 0.054).

Used as a gate, however, the same validation set is uninformative. A rule that trusts a model when the lower bound of its validation interval exceeds zero admits all twelve models. With 250 validation tests there is enough power to show that nearly any model beats chance, so passing says little about whether a model is any good. In these data, validation is useful for selecting among models and not for certifying any of them.

### 4.6 Decision value with noisy human tests

Table 5 reports the normalized loss of promoting a twin's top variant without a human test, of testing all variants with people, and of using a predictor to restrict the human test to the top three variants. Promoting a twin's top variant without any human test is dominated at every traffic level (loss 0.754 for the ensemble). The comparison between full human testing and twin-based pre-screening depends on traffic.

**Table 5.** Normalized decision loss by traffic per test (1,000 held-out decisive tests; random promotion = 1, oracle = 0)

| Traffic per test (impressions) | Human test, all variants | Ensemble pre-screen, top 3 | Bag-of-words pre-screen, top 3 |
|---|---|---|---|
| 5,000 | 0.544 | 0.511 (−0.033 [−0.051, −0.016]) | 0.499 (−0.045 [−0.061, −0.028]) |
| 20,000 | 0.316 | 0.359 (+0.044 [0.025, 0.063]) | 0.346 (+0.030 [0.012, 0.049]) |
| 100,000 | 0.133 | 0.237 (+0.104 [0.082, 0.128]) | 0.222 (+0.089 [0.069, 0.111]) |
| 500,000 | 0.054 | 0.183 (+0.129 [0.107, 0.154]) | 0.168 (+0.114 [0.092, 0.136]) |

*Notes.* Values in parentheses are paired differences from the human test on all variants, with 95% bootstrap intervals; negative values favor the pre-screen. Each policy uses the traffic share for testing that minimizes its own loss, so all columns are mildly optimistic. Promoting the ensemble's top variant without human testing has a loss of 0.754 at every traffic level.

When traffic per test is small, a pre-screen that sends the top three variants to a human test beats testing all variants (ensemble −0.033, bag-of-words −0.045 at 5,000 impressions). Once traffic is larger, the human test becomes precise enough to dispense with the pre-screen, and testing all variants wins. A pre-screen that keeps only the top two variants never improves on full human testing, because it discards the best variant too often. In every condition the bag-of-words pre-screen has the lower loss, although we did not test that difference directly.

These conclusions are sensitive to how the "true" CTRs are defined, and the direction of the sensitivity is informative. If observed differences overstate true differences, as they do when winners are selected on noisy data, human tests are noisier than the simulation assumes. Shrinking each variant's deviation from its test mean by half moves the break-even point in the twin's favor: pre-screening beats full human testing at 5,000 impressions (ensemble −0.062 [−0.076, −0.048], bag-of-words −0.073 [−0.086, −0.058]) and at 20,000 (ensemble −0.034 [−0.052, −0.016], bag-of-words −0.046 [−0.062, −0.029]), though not at 100,000 or more. In the 138 tests with at least six variants, where screening should matter most, a bag-of-words pre-screen beats full human testing at 5,000 impressions (−0.119 [−0.168, −0.066]) and ties it at 20,000, whereas the twin ensemble's advantage at 5,000 is not distinguishable from zero (−0.051 [−0.108, +0.008]) and disappears at 20,000 (+0.080 [0.013, 0.148]).

A second way to use a twin's output is to defer the cases in which it is least certain to a human test. Using the gap between the ensemble's top two variants as a confidence signal, with the threshold set on the validation sample, deferral beats random deferral at the same rate only when most tests are deferred: the advantage is −0.044 (interval −0.071 to −0.019) at 73 percent deferral, and not distinguishable from zero at 31 percent (−0.024, interval −0.055 to 0.007) or 53 percent (−0.029, interval −0.061 to 0.004). The twin's confidence carries some information, but not enough to support light-touch deferral.

### 4.7 Stability across templates and model versions

Study S asks how long a validity finding survives changes in prompt wording and model version. Prompt template matters little: classification of effects into validity levels agrees between templates for 86% of model–effect pairs (kappa 0.75), the correlation of standardized discrepancies is 0.87, and the template explains no variance in a balanced decomposition. The pattern of errors, however, belongs to models. About 68% of the variance of standardized discrepancies is a model-by-effect interaction and 25% is a model main effect, of which 78% separates families and 22% separates generations within a family. The agreement of validity levels between consecutive versions of a family ranges from 43% to 100%, and the correlation of standardized discrepancies from −0.73 to 0.84.

Table 6 summarizes the validity map from the 26 configurations of Study S (13 models × 2 templates, persona summary). Direction was valid in at least three quarters of configurations for anchoring, framing, attraction, and fairness, but magnitude was valid in only 4% to 27% of them. Defaults were direction-valid in only 15% of configurations. One model in one template produced unusable output in half of its responses and was flagged.

**Table 6.** Validity map: share of 26 configurations with each validity level

| Effect | Direction valid | Magnitude valid | Reading |
|---|---|---|---|
| Anchoring (two items) | 100% | 12–15% | Direction only; size with a human pilot |
| Loss framing | 92% | 8% | Direction only; one model produced extreme effects |
| Attraction (decoy) | 85% | 12% | Model-specific validation needed |
| Fairness (targeted vs broad) | 77% | 27% | Model-dependent |
| Defaults (canonical and novel) | 15% | 4–15% | Not usable; sign depends on paradigm familiarity |
| Textual field treatments (headlines) | +9 points above chance, no persona | slope 0.26 | Weak prior only |

Study D adds three model-generation pairs that were evaluated on both samples. GPT-6 luna performs worse than its predecessor GPT-5.6 luna (validation +0.062 against +0.130, held-out +0.080 against +0.113), whereas the newer DeepSeek and Qwen versions perform better (held-out +0.207 against +0.180 and +0.203 against +0.148). A newer model was not a better instrument in one of the three pairs, and the validation sample ranked the old and new versions in the same order as the held-out sample did in all three.

## 5. Design Knowledge: Six Principles for Synthetic Evidence

The results suggest how an experimentation team should treat synthetic evidence. In the sense of Gregor and Hevner (2013), what follows is design knowledge of an early kind: principles derived from evidence about when an artifact class behaves well, not a tested solution. We have not evaluated these principles in a deployed pipeline, and we state each with the evidence that motivates it and the condition under which it would change.

*Principle 1: Benchmark every twin against a cheap alternative before using it.* A twin earns a place in a pipeline only if it improves decisions beyond what an inexpensive predictor does. In our field data a bag-of-words model trained on past tests did as well as the twin chosen on validation and as the twelve-model ensemble (Section 4.4). A platform with a history of its own tests should train such a baseline first and require the twin to beat it on held-out tests. The principle changes for a platform without history, for whom the twin may be the only option.

*Principle 2: Use validation to choose among configurations, not to certify one.* A validation sample ranked models in roughly the right order (rank correlation 0.67) and identified a better-than-average model, but a "beats chance" gate admitted all twelve models (Section 4.5). The validation protocol should therefore compare candidate configurations against each other and against the baseline from Principle 1, and should not treat passing a significance threshold as evidence of adequacy.

*Principle 3: Treat persona conditioning as a hypothesis to be tested, not as a default.* Demographic personas reduced accuracy in all eight models, and in three of them to the level of random choice (Section 4.3). For text-based preference tasks without reader-level data, the no-persona configuration should be the default, and any persona architecture should be validated against it.

*Principle 4: Use twins to order alternatives, never to size them, and use them to narrow a candidate set only when human testing capacity binds.* Twin-predicted differences were compressed to about a quarter of observed ones (Section 4.3), so magnitudes should come from human pilots. Pre-screening helped when traffic per test was small or the candidate set was large, and even then only if the screen kept a generous share of candidates; keeping just two of four or more variants never beat testing them all (Section 4.6). Twin-only decisions, without a human test, were dominated at every traffic level.

*Principle 5: Classify the effect and the paradigm before consulting a twin.* Default effects reversed with paradigm familiarity, and naming a canonical phenomenon in the prompt inflated its effect (Section 4.1), which points to recall of canonical paradigms and not to generalization. For effects driven by effort or transaction costs, or for paradigms that resemble well-known experiments, twin output should not be used as evidence. For cue-based effects, direction was valid in most configurations but size was not (Table 6).

*Principle 6: Revalidate on every model change and document the configuration.* Errors belonged to model versions and changed between generations, and one newer model was worse than its predecessor (Section 4.7). Synthetic evidence should be reported with the model identifier and access date, the persona architecture, the prompt template, the reasoning setting, the validation result, the baseline comparison, and the share of unusable responses. Without these, a synthetic result cannot be audited or reproduced, which matters for platform governance and for information systems research that uses synthetic participants.

## 6. Discussion and Limitations

### 6.1 Implications for theory

The boundary-condition account we started from survived only in part, and the parts that failed are as informative as those that held. The textual-channel condition (V1) turned out to be necessary but not sufficient. Cue-based effects were direction-valid but did not systematically overshoot, and the lexical moderator did not predict field accuracy. It therefore appears that the relevant property is how each model processes cues and not the type of cue. For the reasoning-regime condition (V4), extended deliberation did not move twins toward human responding: it reduced factual errors while elaborating cues and raising bias. For information systems theory, this implies that capability gains in AI agents do not improve their usefulness as models of users in any monotone way, so validity has to be established for each use. The familiarity condition (V3) received the clearest support, and it fits a simple reading in which much of what looks like behavioral fidelity is recall of described experiments.

The field results suggest a further interpretation, which we offer as a hypothesis and not as a finding. A twin's headline predictions behave much like those of a statistical text model trained on past examples: modestly informative about ranking, poorly calibrated about size, and no better than a model that costs almost nothing to build. If so, the value of a synthetic agent in this setting comes from the text-level regularities that its training corpus encodes, and not from simulating a reader. The incremental-validity criterion we advocate follows from that reading, because it asks whether the regularities add anything to those the platform can already extract from its own data.

### 6.2 Implications for practice and research methods

For platform teams, the practical message is conservative. Synthetic agents are a screening instrument for the direction of cue-based changes, they should be avoided for default and friction design, and they should be benchmarked against a baseline trained on the platform's history. When testing capacity is scarce, a twin or a text model can narrow a generous candidate set before a human test, but decisions should not rest on twin output alone. For researchers who use synthetic participants, the results argue for pre-specifying validation, reporting configuration details, distinguishing canonical from novel paradigms, and reporting comparisons with simple baselines. For governance, they caution against evaluating defaults and other choice architectures with twins, where the failures we document are largest and most consequential for users.

### 6.3 Limitations

Several limitations apply. First, the human benchmarks in the laboratory-style studies come from one US online panel and cover seven effects, so the validity map describes those effects and not behavior in general. The field benchmark comes from one archive of headline tests from 2013 to 2015, and because the archive is public, some memorization by the models cannot be excluded. Contamination would favor the twins, so it works against our pessimistic reading, but it also limits what the field results say about new content.

Second, the confirmatory laboratory-style studies used one draw per respondent and one temperature, reasoning-effort settings are provider-specific, and one model could not disable reasoning. Results describe specific model versions in October and December 2026 and will date, which is why the principles emphasize revalidation and not conclusions about models. The hallucination measure produced almost no variation, so the associated predictions remain untested.

Third, the stability study and the decision study were not pre-registered, and the decision study was designed after the confirmatory results were known. We therefore regard its findings as exploratory, and we report every comparison we ran. During analysis we found and corrected an indexing error in our multiplicity correction, which changed no verdict; the correction is recorded in the repository.

Fourth, the decision analysis rests on simplifications. The true CTR of a variant is taken to be its observed CTR, which is noisy, and our sensitivity analysis with shrunken differences only partly addresses that. Each policy's traffic share for testing was chosen on the same tests, so all policies are somewhat optimistic. The cost model counts lost clicks but not the fixed costs of running a test, such as engineering effort and waiting time, which would favor twin-based screening. And headline tests have few variants, so the use of a twin to screen a very large pool of candidates is beyond what these data can show. The persona arm used randomly drawn panelists and not the actual readers of each test, so it speaks to demographic conditioning in general and not to conditioning on real reader data.

Finally, the account was built from exploratory data and only partly survived confirmation. Further tests with independent human data and additional effect types are needed, in particular cost-based effects with both canonical and novel versions, which would allow the effort and familiarity conditions to be separated.

### 6.4 Conclusion

Synthetic agents are neither valid nor invalid in general. In our data they carried information about the direction of cue-based effects, were unreliable about magnitudes and about cost-based effects such as defaults, and gave a weak, compressed signal in a field setting where a bag-of-words model trained on past tests did as well. Their errors belong to model versions and change as models change. For platforms and information systems researchers, the practical answer to the question of when a synthetic agent can be trusted is a documented, version-specific validation against human benchmarks for the type of effect at hand, a comparison with a cheap baseline, and a human test wherever the decision matters.

## Data and Code Availability

Prompts, model outputs, benchmark scripts, analysis code, the two pre-registrations (AsPredicted #320110 and #320124), and the commit history documenting the order of code and analysis are in the project repository [link to be added for review]. Human benchmarks derive from the Twin-2K-500 datasets (CC BY 4.0; Apache-2.0 for the mega-study) and the Upworthy Research Archive (OSF).

## References

Aher GV, Arriaga RI, Kalai AT (2023) Using large language models to simulate multiple humans and replicate human subject studies. *Proc. 40th Internat. Conf. Machine Learn. (PMLR)*, 337–371.

Argyle LP, Busby EC, Fulda N, Gubler JR, Rytting C, Wingate D (2023) Out of one, many: Using language models to simulate human samples. *Political Analysis* 31(3):337–351.

Benjamini Y, Hochberg Y (1995) Controlling the false discovery rate: A practical and powerful approach to multiple testing. *J. Royal Statist. Soc. Ser. B* 57(1):289–300.

Binz M, Akata E, Bethge M, et al. (2025) A foundation model to predict and capture human cognition. *Nature* 644:1002–1009.

Carlini N, Tramèr F, Wallace E, et al. (2021) Extracting training data from large language models. *30th USENIX Security Sympos.* (USENIX Association, Berkeley, CA), 2633–2650.

Carlini N, Ippolito D, Jagielski M, et al. (2023) Quantifying memorization across neural language models. *Internat. Conf. Learn. Representations*.

Cronbach LJ, Meehl PE (1955) Construct validity in psychological tests. *Psych. Bull.* 52(4):281–302.

Gregor S (2006) The nature of theory in information systems. *MIS Quart.* 30(3):611–642.

Gregor S, Hevner AR (2013) Positioning and presenting design science research for maximum impact. *MIS Quart.* 37(2):337–355.

Güth W, Schmittberger R, Schwarze B (1982) An experimental analysis of ultimatum bargaining. *J. Econom. Behav. Organ.* 3(4):367–388.

Hevner AR, March ST, Park J, Ram S (2004) Design science in information systems research. *MIS Quart.* 28(1):75–105.

Horton JJ, Filippas A, Manning BS (2023) Large language models as simulated economic agents: What can we learn from homo silicus? NBER Working Paper 31122, National Bureau of Economic Research, Cambridge, MA.

Howard RA (1966) Information value theory. *IEEE Trans. Systems Sci. Cybernetics* 2(1):22–26.

Huber J, Payne JW, Puto C (1982) Adding asymmetrically dominated alternatives: Violations of regularity and the similarity hypothesis. *J. Consumer Res.* 9(1):90–98.

Hullman J, Broska D, Sun H, Shaw A (2026) This human study did not involve human subjects: Validating LLM simulations as behavioral evidence. Preprint, arXiv:2602.15785.

Jachimowicz JM, Duncan S, Weber EU, Johnson EJ (2019) When and why defaults influence decisions: A meta-analysis of default effects. *Behavioural Public Policy* 3(2):159–186.

Kahneman D, Tversky A (1979) Prospect theory: An analysis of decision under risk. *Econometrica* 47(2):263–291.

Kohavi R, Tang D, Xu Y (2020) *Trustworthy Online Controlled Experiments: A Practical Guide to A/B Testing* (Cambridge University Press, Cambridge, UK).

Lieder F, Griffiths TL (2020) Resource-rational analysis: Understanding human cognition as the optimal use of limited computational resources. *Behav. Brain Sci.* 43:e1.

Maiorano AC (2026) Do synthetic personas predict real audience response? A sim-to-real study where a no-persona baseline beats persona-based copy simulation. Preprint, arXiv:2609.25010.

Matias JN, Munger K, Aubin Le Quere M, Ebersole C (2021) The Upworthy Research Archive, a time series of 32,487 experiments in U.S. media. *Scientific Data* 8:195.

Peng T, Gui G, Brucks M, et al. (2026) Digital twins are funhouse mirrors: Five systematic distortions. Preprint, arXiv:2509.19088.

Persson J, Schultzberg M, Ankargren S (2026) Statistical foundations of LLM-based A/B testing: A surrogacy framework for human causal inference. Preprint, arXiv:2606.17165.

Prentice RL (1989) Surrogate endpoints in clinical trials: Definition and operational criteria. *Statist. Medicine* 8(4):431–440.

Raiffa H, Schlaifer R (1961) *Applied Statistical Decision Theory* (Division of Research, Graduate School of Business Administration, Harvard University, Boston).

Sechrest L (1963) Incremental validity: A recommendation. *Ed. Psych. Measurement* 23(1):153–158.

Toubia O, Gui GZ, Peng T, Merlau DJ, Li A, Chen H (2025) Twin-2K-500: A data set for building digital twins of over 2,000 people based on their answers to over 500 questions. *Marketing Sci.*

Tversky A, Kahneman D (1974) Judgment under uncertainty: Heuristics and biases. *Science* 185(4157):1124–1131.

Wang S, Hunt K, Tang S, Joseph K (2026) When can LLM digital twins reduce human measurement? From behavioral fidelity to statistical substitutability. Preprint, arXiv:2609.07987.
