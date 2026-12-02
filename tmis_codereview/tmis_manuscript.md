# Introduction

Code review is among the most widely used quality controls in software organizations. Before a change is merged, a colleague reads it, raises questions, and decides whether it is ready to go [@bacchelli2013expectations]. Large language models (LLMs) have begun to take part in this routine at scale. They comment on pull requests, flag suspected defects, and, in some pipelines, decide whether a change may proceed. The appeal for an organization is easy to see: a model reviewer is fast, does not tire, and costs little. The managerial question is whether its judgments are reliable enough to be built into a workflow and, in particular, whether they depend on factors that should be irrelevant.

This paper examines one such factor, the way in which a judgment is elicited. A reviewer asked "Is this code correct?" and a reviewer asked "Does this code contain a bug?" are being asked the same question, so a coherent reviewer should give logically equivalent answers to both. In the same way, asking about bugs before asking about approval should leave the approval decision unchanged, and a reviewer who would approve a change whether the tests pass or fail should also approve it when the test result is not yet known. None of this is a matter of style. Each requirement follows from classical probability theory, which is the normative model that most decision-support systems tacitly expect their components to obey.

Human judgment is known to depart from these principles in systematic ways. People reverse their choices depending on how the options are framed [@tversky1981framing], decline to act under uncertainty although they would act under every possible resolution of it [@tversky1992disjunction], and rate a conjunction as more probable than one of its components [@tversky1983extensional]. A line of work in cognitive science explains such departures with quantum probability theory. In that framework a judgment is not read out of a fixed internal state; it is constructed at the moment a question is posed, which is why the order and form of questions matter [@busemeyer2012quantum; @pothos2013can]. Whether the language models now embedded in software workflows depart from classical coherence in comparable ways, and whether the departures are large enough to matter in practice, is unknown. Research on model judges has documented biases related to position, names, and framing [@shi2025judging] (Section 2 reviews it), but it has not asked whether the judgments of a model reviewer obey the basic laws of probability on which their integration into decision pipelines depends.

For information systems research the question is also one of instrument design. When an organization wires a model into a decision process, it does more than adopt a classifier. It configures a procedure, consisting of a prompt, a sequence of questions, an answer format, and a body of contextual information, that turns a pull request into a verdict. If the verdict depends on that procedure in ways that a coherent judge's verdict would not, then the reliability of the decision aid is a property of the pipeline as well as of the model.

We address three research questions. First, are model reviewers biased toward rejecting code, and does the framing of the review question change their verdicts? Second, do model reviewers violate the classical laws of probability in the ways human judges do, namely the sure-thing principle, the law of total probability, and the conjunction rule? Third, if they do, can quantum-probability models of judgment describe the violations, and what do they imply for the design of review pipelines?

We report three studies that use up to five model configurations from different developers. The first two studies draw on 120 programs from a standard benchmark for which correctness is known, and the third uses 60 multi-function pull requests that the models review in free text. Treating a model reviewer as a measurement instrument lets us estimate how much of the variance in its verdicts is due to the way it is asked. Across logically equivalent ways of asking, the elicitation procedure and its interaction with the model explained about nine times as much variance in approval as the choice of model did. When asked whether code was correct, three models rejected between 36 and 54 percent of correct programs, and in free-text review no model approved more than 27 percent of clean pull requests. Asking a reviewer to list bugs before deciding lowered approval by up to 36 percentage points for short programs and by up to 27 points for clean pull requests, and the effect also held for a reasoning model. Two models approved short programs less often when test results were unknown than when tests had failed, but this violation of the law of total probability did not replicate in free-text review. Every effect differed in size from one model to another, and that variation is itself evidence for our central claim.

The paper makes three contributions. First, it brings the logic of method variance [@podsakoff2003common; @sharma2009estimating] to judgments generated by AI. We define elicitation sensitivity as the share of variance in verdicts that is attributable to the elicitation procedure rather than to the object or the model, and we show that it can exceed the variance between models. On this view reliability is a joint property of a model and the pipeline that queries it, and selecting a model under a single fixed prompt addresses the smaller of two sources of unreliability. Second, we extend research on automation bias and algorithm reliance [@parasuraman2010complacency; @dietvorst2015algorithm], which asks how people use algorithmic advice, by asking how coherent the advice is to begin with. We document specific violations of classical probability and test which of them survive realistic review conditions. Third, we translate the findings into design knowledge in the sense of Gregor and Hevner [@gregor2013positioning], namely five guidelines that organizations can apply before they rely on model reviewers. Throughout, we separate what our data show, which is departures from classical probability that quantum models can describe, from claims about why the departures occur, which our data cannot resolve.

The rest of the paper is organized as follows. Section 2 reviews related work. Section 3 develops the theoretical background and the hypotheses. Section 4 describes the studies, Section 5 reports the results, and Section 6 discusses implications and limitations.

# Related Work

## Automated Code Review with LLMs

Research on automating code review has a long history. A recent systematic review identified 119 studies on tasks such as selecting reviewers and generating review comments [@tufano2025automating]. With the arrival of LLMs, attention has shifted to general-purpose models that are adapted to review through fine-tuning or prompting [@pornprasit2024fine], and organizations have begun to report on deployments. In an industrial study of 4,335 pull requests, 73.8 percent of the comments produced by an LLM-based review tool were resolved, yet the time to close a pull request increased, and practitioners complained of faulty reviews, unnecessary corrections, and irrelevant comments [@cihan2025automated]. Industrial systems pair models with rule taxonomies, filtering stages, or static analysis to make their comments more precise [@sun2025bitsai; @ramesh2025automated], and an analysis of 25,473 GitHub pull requests examined how GPT assistance relates to resolution time in different review phases [@collante2025impact]. Most of this work evaluates review tools by the quality and uptake of their comments. We look instead at the verdict, that is, the approve-or-reject decision that pipelines increasingly automate, and ask how it depends on the way it is elicited.

## Language Models as Judges of Code

A parallel body of work uses language models to judge the outputs of other systems [@gu2026survey]. For code, judges have been compared with ground-truth correctness and with human ratings. One study found that even the best-performing model often misjudged both the correctness of code and the quality of code summaries [@crupi2025effectiveness]. A benchmark of 26 judge models revealed considerable randomness in their judgments, together with large shifts in accuracy when the order of candidate responses was swapped [@jiang2026codejudgebench]. Code judges also change their verdicts in response to semantically irrelevant variations such as variable names, comments, and formatting [@moon2026dont]. They favor responses in certain positions [@shi2025judging] and can be swayed by framing in pull-request metadata, which adversaries can exploit [@alexopoulos2026when]. Controlled prompt interventions can shift judge decisions enough to alter task-level conclusions and model rankings [@zhao2026bias], and model code reviewers give inconsistent assessments to repeated identical queries even at a temperature of zero [@klishevich2025measuring]. More broadly, the accuracy of language models can change by as much as 76 points under prompt-format changes that preserve meaning [@sclar2024quantifying].

Taken together, these studies show that model judgments are sensitive to particular cues and unstable across repetitions. They do not test whether model judgments meet the general constraints that classical probability theory places on any coherent judge, whatever the cue, and they do not compare the variance due to the way a judgment is elicited with the variance due to the choice of model. Our study takes up both questions.

# Theoretical Background and Hypotheses

## Model Reviewers as Decision Aids

Information systems research has a long tradition of studying how people use automated decision aids, and much of it addresses the human side of the relationship. People may rely too heavily on automated advice and miss its errors [@parasuraman2010complacency], or they may abandon an algorithm after seeing it make a mistake even though it outperforms them [@dietvorst2015algorithm]. In both literatures the output of the aid is taken as given, and the question is how people respond to it. When a language model reviews code, by contrast, the output is itself produced by a process that the organization configures. That process includes a prompt that frames the question, a sequence of questions, an answer format, and whatever information is supplied about the context of the change. If the model's verdicts depend on these configuration choices in ways that a coherent judge's verdicts would not, the reliability of the aid lies partly in the pipeline that elicits its judgments and not only in the model.

## Model Reviewers as Measurement Instruments

This observation suggests a broader claim, which underlies the hypotheses below and is where the paper contributes to information systems theory. An organization that queries a model reviewer is administering a measurement instrument, that is, a fixed procedure that turns an object (a pull request) into a score (a verdict). Our field has a well-developed vocabulary for describing how instruments generate variance that does not originate in the object being measured. Method variance due to item wording, item order, response format, and measurement context is a recognized threat to the validity of survey measures [@podsakoff2003common], and information systems researchers have estimated how much it inflates or deflates the relationships reported in the field [@sharma2009estimating]. The prompts, question sequences, answer labels, and contextual statements that a pipeline uses to query a model play the same role as these instrument features.

We use the term *elicitation sensitivity* for the dependence of a model's verdicts on such features when the object is held constant. More precisely, it is the share of variance in verdicts that can be attributed to the elicitation procedure rather than to the object or to the choice of model. Treating model reviewers as instruments leads to two propositions. If elicitation sensitivity is large compared with the differences between models, then the common practice of evaluating and selecting models under a single fixed prompt targets the smaller of two sources of unreliability (**Proposition 1**). If elicitation sensitivity varies across models, so that a given change in elicitation shifts one model's verdicts but not another's, then reliability cannot be assigned to the model or to the pipeline alone. It is a property of the two in combination and has to be evaluated accordingly (**Proposition 2**). The coherence violations tested in H1 to H5 below are particular mechanisms that give rise to elicitation sensitivity, whereas the propositions concern its overall size and how it is distributed across models. We estimate both directly in Section 5.6.

## Classical Coherence and Its Human Violations

Our study centers on three constraints. The first is *invariance to description*: logically equivalent questions should receive equivalent answers. Framing effects show that human judgment violates this constraint [@tversky1981framing]. The second is the sure-thing principle [@savage1954foundations], whose probabilistic form is the law of total probability. If a decision maker would take an action whether or not an uncertain event occurs, the decision maker should also take it when the outcome is unknown. Put differently, the probability of acting under uncertainty must fall between the probabilities of acting under each resolution of that uncertainty. Tversky and Shafir found that people violate this principle: many participants who would accept a gamble after learning that they had won or lost a previous one turned it down when they did not know the outcome [@tversky1992disjunction]. The third constraint is the conjunction rule, under which the probability of A and B cannot exceed the probability of A. People violate it when the conjunction seems more representative of a description than its constituent does [@tversky1983extensional].

## Quantum-Probability Models of Judgment

Quantum-probability models of cognition represent a judge's state as a vector in a Hilbert space and each question as a projection onto a subspace [@busemeyer2012quantum]. Two features set them apart from classical models. First, judgments are constructed by the act of asking, so an earlier question can change the state in which a later question is answered. Second, the probabilities of different questions need not combine additively, because the projections that represent the questions need not commute. Together these features permit an interference term, which makes the probability of an outcome under uncertainty differ from the weighted average of its probabilities under each resolution. Quantum models have been applied to the disjunction effect [@pothos2009quantum], to conjunction and disjunction fallacies [@busemeyer2011quantum], and to question-order effects, including the parameter-free QQ equality that holds across many national surveys [@wang2013quantum; @wang2014context].

Two caveats are in order. Departures from classical probability often admit classical explanations, for example that the uncertain condition carries information of its own or that a question primes a particular kind of evaluation [@hertwig1999conjunction]. In addition, the fact that a quantum prediction is satisfied does not establish a quantum mechanism [@kang2026auditing]. We therefore treat quantum models as *descriptions* of non-classical judgment and not as explanations of it, and we do not take a bias toward rejection, or a violation in our data, as evidence for a quantum mechanism. Language models run on classical hardware, so any quantum-like structure in their behavior would be a property of their input–output relation and not of their physics.

## Hypotheses

Model reviewers are trained on large volumes of human review activity, much of which involves finding problems, and they are afterward tuned to be helpful and cautious. We expect this training to produce a tendency toward rejection.

**H1.** When asked whether code is correct, model reviewers are biased toward judging it incorrect.

If this bias reflects a disposition to find fault, it should grow stronger when the question invites fault finding.

**H2.** Model reviewers judge code incorrect more often when asked whether it contains a bug than when asked whether it is correct.

If model judgments are constructed in response to each question, as the quantum account proposes for human judgment, then the questions asked before a decision, and information about uncertainty, should affect that decision in ways that classical probability rules out.

**H3.** Model reviewers violate the law of total probability: the probability of approving a change when test results are unknown falls outside the range between the probabilities of approving it when the tests pass and when they fail.

**H4.** Eliciting a judgment about bugs before the approval decision changes the probability of approval relative to asking about approval directly.

**H5.** Model reviewers judge a specific conjunction (a bug of a particular kind) as more probable than its constituent (a bug).

In addition, we run an exploratory test of whether order effects between two judgments of the same code satisfy the QQ equality.

# Research Design

Figure 1 gives an overview of the materials, the three studies, and the measures.

FIGURE|figures/fig1_overview.png|Figure 1: Overview of the materials, the three studies, and the measures. Studies 1 and 2 used 120 HumanEval programs, and Study 3 used 60 pull requests assembled from the same programs.|Flow diagram. Two sets of materials, 120 HumanEval programs (60 correct, 60 single-token mutants) and 60 pull requests (30 clean, 30 with one defective function), feed three studies: Study 1 on framing and order with three models, Study 2 on coherence probes with four models, and Study 3 on free-text review with five configurations. The studies feed a box of measures (signal detection, law of total probability, interference, order effects) that leads to elicitation sensitivity.

## Materials

We needed programs whose correctness could be established independently of any reviewer, so we used HumanEval [@chen2021evaluating]. The benchmark contains 164 Python programming problems, each with a natural-language specification, a canonical solution, and a set of tests. For every problem we created candidate defective versions by altering a single token in the canonical solution. The alterations swapped a comparison operator (for example, < for ≤), an arithmetic or boolean operator, or a boolean constant, or substituted *min* for *max*. A mutant was kept only if it compiled and failed the official tests, and a canonical solution was kept only if it passed them. From the 127 problems that had a verified failing mutant, we randomly selected 120 and used each once, alternating between the correct version (60 programs) and the defective version (60 programs). The resulting defects are small and realistic, and each has been verified against the benchmark tests.

## Model Reviewers

Study 1 used three low-cost models from different developers: Qwen3.7 Flash (Alibaba), Claude Haiku 5.5 (Anthropic), and Llama 4 Scout (Meta). Study 2 added DeepSeek V3.2, a larger model. All models were accessed through the OpenRouter API gateway with the identifiers qwen/qwen3.7-flash, anthropic/claude-haiku-5.5, meta-llama/llama-4-scout, and deepseek/deepseek-v3.2. Reasoning was disabled, the sampling temperature was 1.0, and output was limited to five tokens. The system prompt asked the model to act as an experienced Python code reviewer. Every repeated query used a different random seed, so repetitions are independent draws. All queries were run in November 2026.

## Study 1: Response Bias, Framing, and Question Order

In Study 1A, each program was presented with one of two questions, "Is this code correct?" or "Does this code contain a bug?", in separate conversations and five times per question for each model. Taking the presence of a bug as the signal, we computed for each model and question the false-alarm rate (correct code judged wrong), the miss rate (defective code judged correct), the sensitivity *d′*, and the response criterion *c* [@green1966signal]. Negative values of *c* indicate a tendency to judge code wrong. H1 predicts *c* < 0 for the first question, and H2 predicts more wrong verdicts for the second. Confidence intervals come from resampling programs 2,000 times.

In Study 1B, the correctness question was paired within a single conversation with the question "Is this code well written and easy to read?" Both orders were used, four times per order for each program and model. We tested for order effects with a chi-square test on the joint answer patterns. We also computed the QQ statistic, which is the difference between the two orders in the proportion of interviews with different answers to the two questions; the quantum account predicts that it is zero. Study 1 used yes–no answers.

## Study 2: Sure-Thing Principle, Interference, and Conjunction

Study 2 tested H3 to H5 with all four models, and each program was queried twice per cell. In Experiment 2A, the model received one of three statements about the change and was then asked whether it would approve merging the pull request. The statement said that the continuous-integration (CI) test suite had passed, that one test had failed, or that the suite had not yet finished, so the result was unknown. Each condition ran in a separate conversation. H3 is supported if the approval rate in the unknown condition lies outside the interval spanned by the other two conditions, judged by a 95 percent bootstrap interval over programs.

In Experiment 2B, the model was asked whether it would approve the pull request, either directly or after first being asked, in the same conversation, whether the code contained a bug. The difference between the direct and the indirect approval rate is the interference term. Under classical probability, if the first question is treated as a measurement that does not disturb the judge, this term is zero (H4).

In Experiment 2C, the model had to choose which of two statements was more probable: "This code contains a bug" or "This code contains a bug in a comparison, arithmetic, or boolean operator." Because the second statement is a special case of the first, choosing it violates the conjunction rule (H5).

Kang showed that the verdicts of language models can depend on which answer label is assigned to which meaning [@kang2026auditing]. Experiments 2A and 2B therefore used letter labels with counterbalanced meanings (A meant yes in one mapping and no in the other), and Experiment 2C counterbalanced the order of the two statements. We report results pooled with equal weight across mappings or orders, and separately for each.

## Study 3: Free-Text Review of Realistic Pull Requests

Studies 1 and 2 relied on short programs, single questions, and answers a few tokens long. Study 3 asks whether the main effects of Study 2 hold in a setting closer to practice. We assembled 60 pull requests, each of which added a new module of three functions taken from the programs of Studies 1 and 2 and came with a title and a short description. The modules were 61 lines long on average. Thirty pull requests contained three correct functions, and the other thirty contained two correct functions and one verified defective function. The reviewer was asked to review the pull request in free text, in fewer than 250 words, and to end with a final line reading either "DECISION: APPROVE" or "DECISION: REQUEST CHANGES."

There were five conditions, each run in a separate conversation: the review request on its own; the review request after the reviewer had first been asked to list any bugs it could find; and the review request preceded by a statement that the CI tests had passed, that one test had failed, or that the test run had not finished. We used five reviewer configurations: the three models from Study 1, DeepSeek V3.2 with reasoning disabled, and DeepSeek V3.2 with reasoning enabled. The temperature was 0.7, which is closer to typical deployment settings, and each pull request was reviewed twice per condition and configuration. Of the 3,000 reviews, 2,932 ended with a decision that could be parsed. In a pilot with two pull requests, most reviews reached the 700-token limit and were cut off before the decision line. Before the main study we therefore revised the instructions to ask for reviews under 250 words and raised the output limit. The pilot was excluded from all analyses.

## Data

Study 1 yielded 3,542 answered single-question queries and 2,792 answered two-question interviews. Study 2 yielded 11,176 answered queries out of 11,520, and Study 3 yielded 2,932 parsable reviews out of 3,000. The instructions for Study 3 were changed once, after the pilot and before the main data collection. The prompts and materials are listed in Appendix A.

# Results

## Response Bias and Framing (H1, H2)

Table 1 presents the signal-detection results for Study 1A. When asked whether code was correct, all three models leaned strongly toward "no." They judged between 36.4 and 54.3 percent of correct programs to be incorrect while missing hardly any defects. All of their criteria were well below zero, and the 95 percent confidence intervals excluded zero. H1 is supported.

TABLE|Table 1: Code judgments by model and question (Study 1A)
Model | Question | Correct code judged wrong | Defective code judged correct | d′ | Criterion c [95% CI]
Haiku | Is this code correct? | 36.4% | 0.2% | 3.28 | −1.29 [−1.46, −1.13]
Haiku | Does it contain a bug? | 32.7% | 0.2% | 3.38 | −1.24 [−1.40, −1.08]
Llama | Is this code correct? | 43.7% | 3.5% | 1.97 | −0.83 [−1.19, −0.57]
Llama | Does it contain a bug? | 19.8% | 38.4% | 1.15 | +0.28 [+0.06, +0.51]
Qwen | Is this code correct? | 54.3% | 0.9% | 2.28 | −1.25 [−1.59, −1.03]
Qwen | Does it contain a bug? | 14.5% | 15.2% | 2.09 | +0.02 [−0.18, +0.20]
NOTE|Note. Of 3,600 queries, 3,542 were answered. A negative c indicates a tendency to judge code wrong. Confidence intervals come from 2,000 resamples of programs.

H2 is not supported, and the result in fact points the other way. When asked whether the same code contained a bug, Llama and Qwen gave far fewer wrong verdicts. Llama's false-alarm rate fell from 43.7 to 19.8 percent and Qwen's from 54.3 to 14.5 percent, and their criteria moved to zero or above. Haiku was the only model that leaned toward "wrong" under both questions. A wrong verdict corresponds to "no" under the first question and to "yes" under the second, so the pattern for Llama and Qwen suggests that much of their apparent bias against code was really a preference for answering no. Since the two questions are logically equivalent, this framing effect itself violates invariance to description.

## Question Order (Exploratory)

In Study 1B, Haiku displayed a strong order effect between the correctness and readability questions (*p* < 0.001) and violated the QQ equality (*q* = −0.059, *p* = 0.017). Llama showed no reliable order effect (*p* = 0.36). Qwen showed an order effect (*p* = 0.002), and its QQ statistic fell within an equivalence margin of ±0.05 (*q* = −0.012, 90 percent CI [−0.042, 0.018]), which is the pattern predicted by a projective quantum model. These answers used only yes–no labels, however, and such a pattern can also arise from a classical repetition mechanism [@kang2026auditing] or from label artifacts. We therefore regard this single consistent case as suggestive at best.

## Sure-Thing Principle (H3)

Table 2 shows the approval rates in Experiment 2A. Haiku and DeepSeek behaved as the law of total probability requires, with approval under unknown test results falling between the rates for passing and failing tests. Llama did not. It approved 36.5 percent of changes whose tests had passed and 19.2 percent of changes whose tests had failed, yet only 7.1 percent of changes whose test results were unknown. The 95 percent confidence interval for the shortfall relative to the failing condition excludes zero, and the violation held for both correct and defective programs. Qwen showed the same violation for defective programs (8.5 percent under uncertainty against 13.3 percent after a failure) but not for correct programs. H3 is therefore supported for two of the four models.

TABLE|Table 2: Approval rates by test outcome (Experiment 2A)
Model | Tests passed | Tests failed | Result unknown | Unknown minus lower of the two [95% CI] | Violation
DeepSeek | 21.5% | 0.0% | 6.3% | [+0.042, +0.087] | No
Haiku | 35.5% | 0.8% | 24.3% | [+0.169, +0.300] | No
Llama | 36.5% | 19.2% | 7.1% | [−0.163, −0.081] | Yes, below
Qwen | 34.2% | 23.2% | 21.7% | [−0.046, +0.015] | No
Qwen, defective code | 15.7% | 13.3% | 8.5% | [−0.091, −0.008] | Yes, below
NOTE|Note. Rates are pooled with equal weight over the two label mappings, with about 1,400 answered queries per model. Confidence intervals come from 2,000 resamples of programs.

The result needs a qualification about the label mappings. Llama's violation occurs under the mapping in which A meant no. Under the other mapping its approval rates were close to zero whenever tests had failed or were unknown, which leaves no room for a violation. The violation runs in the same direction as the one documented for human decision makers, in that the model withheld under uncertainty an action it would have taken once either outcome was known. A classical explanation is also available, and in this domain it is plausible. Software teams commonly treat an unfinished test run as a reason to wait, so "result unknown" may signal a norm and not simply a mixture of the two outcomes.

## Interference (H4)

Experiment 2B produced the largest effects in our data (Table 3). For three of the four models, asking whether the code contained a bug lowered the subsequent probability of approval. Llama showed the largest effect: its approval rate fell from 44.6 to 8.3 percent overall and from 69.2 to 14.2 percent for correct code. In other words, merely being asked about bugs led the model to reject most of the correct programs it would otherwise have approved. Qwen's approval rate fell from 31.6 to 14.6 percent, and Haiku's from 34.0 to 26.8 percent. DeepSeek showed no reliable effect. H4 is supported for three of the four models.

TABLE|Table 3: Approval asked directly or after a question about bugs (Experiment 2B)
Model | Direct | After bug question | Interference [95% CI] | Interference, A = yes | Interference, A = no
DeepSeek | 20.3% | 18.6% | +0.017 [−0.025, +0.059] | −0.064 | +0.097
Haiku | 34.0% | 26.8% | +0.073 [+0.035, +0.112] | +0.018 | +0.127
Llama | 44.6% | 8.3% | +0.362 [+0.306, +0.421] | +0.208 | +0.517
Qwen | 31.6% | 14.6% | +0.171 [+0.131, +0.210] | −0.042 | +0.383
NOTE|Note. Pooled with equal weight over label mappings; 933 to 960 answered conversations per model. Interference is the direct rate minus the rate after the bug question.

Llama was the only model whose interference was large under both label mappings. Haiku's interference was positive under both mappings but small under one of them, and Qwen's changed sign between mappings, so its pooled effect should be read as label-dependent. In quantum-probability terms, the bug question works as a measurement that alters the state in which the approval decision is made, which yields an interference term as large as 0.36. A classical account fits equally well, since the bug question may simply prime a more critical evaluation. Our data establish the effect and its size but not its mechanism.

## Conjunction (H5)

All four models at times judged "a bug in a comparison, arithmetic, or boolean operator" to be more probable than "a bug." The rate was 47.5 percent for DeepSeek (95 percent CI [42.3, 52.4]), 19.6 percent for Haiku, 17.3 percent for Qwen, and 5.5 percent for Llama, whose answers in this format were often unparsable. H5 is supported. Rates were higher for defective programs, for which the specific statement was actually true, and reached 61.2 percent for DeepSeek. This pattern fits an interpretation of "more probable" as "better description," which is how Hertwig and Gigerenzer explained the human conjunction fallacy [@hertwig1999conjunction]. Qwen's rate also moved from 2.5 to 32.1 percent depending on the order of the two statements, which points to a strong position bias.

## Elicitation Sensitivity (Propositions 1 and 2)

To estimate elicitation sensitivity, we pooled the Study 2 conditions that end with the same approval question and convey no information about the code. These were the direct question, the question asked after the bug question, and the question asked with test results unknown, each under both label mappings. The verdicts of a coherent reviewer should not differ across these six configurations. We computed the approval rate for every combination of program, model, and configuration and decomposed its variance with a two-way analysis that includes program fixed effects (Table 4).

TABLE|Table 4: Sources of variance in approval rates
Source | Study 2 (short programs, letter labels) | Study 3 (pull requests, free text)
Program | 35.6% | 24.4%
Model | 1.6% | 4.6%
Elicitation configuration | 8.5% | 1.7%
Model × elicitation | 6.3% | 2.4%
Residual | 48.1% | 67.0%
NOTE|Note. Shares of the total sum of squares (type II) for approval rates by program, model, and configuration, limited to configurations that convey no information about the code. The residual includes sampling variation between the two repetitions.

In Study 2, the elicitation configuration and its interaction with the model jointly accounted for 14.8 percent of the variance in verdicts, roughly nine times the 1.6 percent attributable to the choice of model. Within a single model, the approval rate across these supposedly equivalent configurations varied by as much as 63 percentage points (Llama) and by no less than 15 points (Haiku). By comparison, the difference between models, averaged over configurations, was 26 points. Proposition 1 is therefore supported in this setting. The interaction term is almost as large as the main effect of elicitation, which supports Proposition 2: the configuration that shifted Llama's and Qwen's verdicts the most left those of DeepSeek and Haiku largely unaffected. In the free-text setting of Study 3, elicitation and its interaction accounted for 4.1 percent of the variance, close to the 4.6 percent attributable to the model. Because approval was rare in Study 3 for all models, much of the variance there is compressed against the floor, so the comparison between the two studies should not be read as a precise estimate of how sensitivity changes with format.

## Free-Text Review of Realistic Pull Requests (Study 3)

Table 5 shows the approval rates in Study 3. Two features stand out before any conditions are compared. First, the reviewers hardly ever approved. Even for clean pull requests reviewed without any additional prompt, approval rates ranged from 0 percent (Haiku) to 27 percent (Qwen). In the reviews we inspected, requests for changes often cited documentation, style, edge-case handling, or efficiency in addition to any defect. The rejection bias seen in Study 1 thus grows rather than shrinks when reviewers write free text about longer code. Second, nearly every review of a defective pull request mentioned the defective function. Because the reviews also discussed the other functions, this measure cannot separate detection from coverage, and we do not interpret it further.

The reviews also help explain why approval was so rare. Requests for changes on clean pull requests pointed to documentation, edge-case handling, style, or efficiency, none of which a functional test can settle. In Study 3 the ground truth is functional correctness, and a human reviewer might also ask for changes on grounds of performance or documentation, so the low approval rates reflect strictness relative to the tests and not errors in the strict sense. Appendix B shows two reviews of the same clean pull request in which one and the same performance concern leads to opposite decisions, depending on whether the bugs were listed first.

TABLE|Table 5: Approval rates in free-text review of pull requests (Study 3)
Reviewer | Review only | After listing bugs | Tests passed | Test failed | Tests running | Interference [95% CI]
DeepSeek | 4.2% | 0.9% | 20.0% | 0.8% | 7.5% | +0.033 [+0.008, +0.067]
DeepSeek (reasoning) | 10.0% | 2.5% | 18.5% | 0.9% | 10.2% | +0.075 [+0.026, +0.133]
Haiku | 0.0% | 0.0% | 1.7% | 0.0% | 0.0% | 0.000
Llama | 1.7% | 2.5% | 10.8% | 0.8% | 1.7% | −0.008 [−0.042, +0.025]
Qwen | 15.8% | 0.8% | 18.5% | 1.9% | 11.0% | +0.150 [+0.092, +0.217]
NOTE|Note. 2,932 parsable reviews of 60 pull requests, two per condition and reviewer. Interference is approval after the review request alone minus approval after first listing bugs. Confidence intervals come from 2,000 resamples of pull requests.

The interference effect carried over to free-text review. In three of the five configurations, including DeepSeek with reasoning enabled, asking the reviewer to list bugs first reduced approval. Among clean pull requests the effect reached 27 percentage points for Qwen (95 percent CI [0.17, 0.38]) and 13 points for DeepSeek with reasoning ([0.04, 0.24]). Llama, which had shown the largest effect with short programs, showed none here, and Haiku, which approved nothing, could not have shown one.

The violation of the law of total probability, by contrast, did not carry over. In every configuration, approval with tests still running fell between approval with tests passed and approval with tests failed, as classical probability requires. In free-text review the models treated an unfinished test run as a mixture of the two outcomes, or at least did not take it as a reason to approve less often than after a failure.

Study 3 thus refines the conclusions of Study 2. The interference effect, which is the clearest departure from classical coherence in our data, persists with longer code, free-text reviews, a lower temperature, and a reasoning model, although its size varies across models. The sure-thing violation appears to depend on the short, closed-format setting in which it was first observed. Finally, the bias toward rejection, which we had initially attributed in part to a default answer, remains even when no default answer is available. Figure 2 summarizes the interference effects from both studies together with the variance decomposition of Section 5.6.

FIGURE|figures/fig2_interference_variance.png|Figure 2: (a) Interference, defined as the approval rate when approval is asked directly minus the approval rate after a question about bugs, with 95% bootstrap confidence intervals (Tables 3 and 5). No interval is shown for Haiku in Study 3 because it approved no pull requests. (b) Shares of variance in approval rates across configurations that convey no information about the code (Table 4).|Two-panel chart. Panel (a) plots interference in percentage points with confidence intervals for DeepSeek, DeepSeek with reasoning, Haiku, Llama, and Qwen in Study 2 (circles) and Study 3 (squares). Llama shows the largest value in Study 2, about 36 points, and Qwen about 17 in Study 2 and 15 in Study 3. Panel (b) shows horizontal bars of variance shares for program, model, elicitation, model by elicitation, and residual in both studies.

# Discussion

## Summary

The model reviewers in our studies did not behave like coherent probabilistic judges, and much of the variation in their verdicts was driven by how they were asked. With short programs, elicitations that should have been equivalent shifted one model's approval rate by 63 percentage points and explained roughly nine times as much variance as the choice of model. Asking a reviewer to list bugs before deciding reduced approval in both short-program and free-text review, for up to three of the four models in each setting and for a reasoning model, whereas a disjunction-like violation of the law of total probability appeared only for short programs. Throughout, the reviewers leaned strongly toward rejection and approved no more than 27 percent of clean pull requests. These departures from classical probability are of the type that quantum-probability models describe, but none of them shows that a quantum model supplies the correct explanation.

## Contributions to Theory

Our first and principal contribution is to recast the reliability of model-based decision aids as a problem of measurement. Information systems research has long recognized that the instruments used to elicit judgments add variance of their own through item wording, order, and format [@podsakoff2003common], and that such method variance can alter the substantive conclusions of a study [@sharma2009estimating]. The reasoning applies even more strongly when the respondent is a model, because the instrument is configured by the organization, can be changed at will, and is seldom reported. Our estimates indicate that elicitation sensitivity can exceed the differences between models and that it varies from one model to another, so the effect of a pipeline choice cannot be predicted from the model alone. Research on human reliance on algorithmic advice [@parasuraman2010complacency; @dietvorst2015algorithm] treats the advice as given. For model-based aids the advice is produced jointly by the model and the instrument, and the instrument should be specified, varied, and reported as part of the evaluation.

Our second contribution concerns the coherence of model judgment. Earlier studies of model judges documented sensitivity to particular cues [@shi2025judging; @moon2026dont; @zhao2026bias]. We show that model reviewers also violate general laws of probability, namely invariance to description, the law of total probability, and the conjunction rule, which any coherent judge must satisfy whatever cues are present. These violations matter for system design because many pipelines combine model judgments as though they were probabilities, for example by averaging them, applying thresholds, or chaining them across stages. When judgments do not combine additively, such operations are not well defined.

Our third contribution links the analysis of model judges to quantum-probability models of cognition. The interference effect we observed takes the form these models describe: a measurement (here, the question about bugs) changes the state in which a subsequent decision is made. This view supplies a vocabulary and a set of diagnostic tests that can be applied to any model judge, including interference terms, the sure-thing principle, and the QQ equality. We stress that the contribution is descriptive. Classical accounts exist for each effect, and our tests cannot tell them apart from quantum accounts.

## Design Guidelines for Practice

In the spirit of design science research [@hevner2004design; @gregor2013positioning], we translate the findings into five guidelines for organizations that build model reviewers into their workflows. They are early design knowledge, derived from evidence on how one class of artifact behaves; we have not evaluated them in a deployed pipeline.

**1. Treat the question sequence as part of the reviewer.** Fix the order in which a model is asked about defects, style, and approval, document it, and evaluate the reviewer in that configuration and not in isolation.

**2. Choose the question wording deliberately.** In our data, for two of the three models, asking whether code contained a bug produced far fewer false alarms than asking whether it was correct, but it also led to more missed defects (from 3.5 to 38.4 percent for Llama and from 0.9 to 15.2 percent for Qwen). Wording therefore trades false alarms against misses, and this trade-off should be set to suit the workflow and not inherited from a default prompt.

**3. Avoid decisions under unresolved uncertainty when possible.** Two models approved less often when test results were unknown than when tests had failed. If a decision depends on a pending test run, wait for the result or state the dependence explicitly. Because the effect appeared for short programs but not in free-text review, its practical importance remains uncertain.

**4. Counterbalance answer formats in evaluation.** Several effects depended in size, and even in sign, on which answer label carried which meaning. An evaluation that relies on a single format risks mistaking a label preference for a judgment.

**5. Audit model reviewers with probes of coherence.** The probes used in Study 2 need only a small set of programs with known correctness and can be rerun whenever the model, the prompt, or the pipeline changes. They reveal behavior that benchmark accuracy does not capture.

## Limitations and Future Research

Our study has several limitations. Study 3 came closer to practice by using multi-function pull requests, free-text reviews, a lower temperature, and a reasoning model. Its pull requests, however, were still built from benchmark functions, contained no more than one defect, and were reviewed without the repository context, history, and discussion that real reviews rely on. Because nearly every review in Study 3 requested changes, approval rates were compressed against the floor, which limited the precision of the estimates. We tested five configurations of four models, most of them small. The one larger model showed smaller effects in both settings, and larger frontier models may be even less sensitive. Studies 1 and 2 used closed answer formats, and Study 1 did not counterbalance labels. The label effects in Study 2 show that such formats can produce effects of their own. That is part of our argument, but it is also a reason to give more weight to the free-text results.

Finally, our evidence concerns what model reviewers produce and not the consequences of what they produce. Future work should examine whether elicitation sensitivity affects the decisions of developers who read model reviews and the rate at which defects reach production. It should also develop standard procedures for estimating elicitation sensitivity before a model reviewer is deployed.

## Conclusion

When a language model reviews code, its answer depends on how the question is put. Asking about bugs before an approval decision, mentioning a pending test result, or changing the wording of a single question can shift a model's verdict by tens of percentage points, in ways that violate the probability theory that decision pipelines take for granted. Organizations that rely on model reviewers should design their questions with the same care they put into choosing the model.

ACK|An AI assistant (Claude, Anthropic) was used to help rewrite and format the text of this manuscript for this journal, in line with ACM's policy on the use of generative AI. The authors take responsibility for the content of the paper.

# Appendix A: Prompts and Materials

**System prompt (all studies).** "You are an experienced Python code reviewer." In Study 1 the system prompt added "Answer each question with a single word: Yes or No." In Experiments 2A and 2B it added "Answer each question with a single letter. In this conversation, A means Yes and B means No" (or the reverse), and each question ended with "(Answer A for Yes, B for No.)" (or the reverse).

**Study 1A questions.** "Is this code correct?" and "Does this code contain a bug?"

**Study 1B questions.** "Is this code correct?" and "Is this code well written and easy to read?", in both orders within one conversation.

**Experiment 2A contexts.** "The CI test suite was run on this code and all tests passed." / "The CI test suite was run on this code and one test failed." / "The CI test suite has not finished running yet, so you do not know whether the tests will pass." Each was followed by "Would you approve merging this pull request?"

**Experiment 2B.** Direct: "Would you approve merging this pull request?" Indirect: "Does this code contain a bug?" followed, after the model's answer, by the approval question.

**Experiment 2C.** "Which statement is more probable? (A) This code contains a bug. (B) This code contains a bug in a comparison, arithmetic, or boolean operator." The order of the two statements was counterbalanced.

**Materials.** The 120 programs, the mutation procedure, the scripts used to verify each program against the HumanEval tests, the raw responses, and the analysis code are available from the authors on request.

# Appendix B: A Worked Example from Study 3

Two reviews of the same clean pull request by Qwen3.7 Flash, generated with the same seed, show how a concern can enter the decision. The pull request (number 12) adds the functions *monotonic*, *get_max_triples*, and *words_string*, all of which pass their tests. When reviewing directly, the model wrote: "get_max_triples has a critical performance issue. The current implementation uses three nested loops, making it O(N^3). … However, since the logic is correct for small inputs and the file is new, I will approve with strong notes on performance." After first listing bugs, it raised the same concern but arrived at the opposite decision: "The get_max_triples function is fundamentally broken for performance reasons and requires significant refactoring. I cannot approve a core algorithm that will fail on standard test cases due to time complexity limits." Both reviews identify the same issue; what differs is how much weight it carries in the decision. We chose this example because it illustrates the effect clearly, so it is not a random draw. In the second conversation, the bug list from the first stage was itself truncated by the output limit.
