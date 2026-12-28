# Can an AI Agent Vouch for Its Own Work? Verification Logs and Second-Order Delegation in Research

**Abstract.** Researchers increasingly hand tasks to artificial intelligence (AI) agents, and the same kind of agent can also be asked to check the result. The check comes back as a tidy log in which every item has been examined and marked. We ask what such a log is worth. Drawing on delegation theory, we describe this arrangement as second-order delegation: the work is delegated, and so is its verification. We then report three studies. In the first, four AI models checked 120 research files containing 2,400 errors that we had planted. Every log was complete. The models missed only 5.4% of the errors on average, but 84% of the misses came from seven of the 40 combinations of model and error type, and nothing in the logs pointed to them. In the second study, results from planted errors carried over to real discrepancies in journal references, except where our instructions left open what counted as an error. The third study tested the main findings as predictions, on two new tasks and under a plan fixed in advance. Uneven detection reappeared. Checks that had reached 90% detection in a test half went on to miss 1.9% of later errors, whereas checks that had fallen short missed 24.4%. Spelling out the rule helped less than we had predicted, partly because simply telling the agent where to look already helped. In a coding task that calls for interpretation, planted errors gave too favorable a picture. We conclude that the reliability of a check belongs to a pair of agent and error type and that it cannot be read from the agent's report. We develop propositions on second-order delegation and offer a procedure, Accountable Delegation, that tells researchers which checks they can delegate and what they should disclose.

**Keywords:** AI agents, delegation, verification, generative AI, research methods, auditability

# Introduction

Suppose a doctoral student asks an AI agent to code 500 customer reviews. The agent finishes in minutes. The student, sensibly cautious, asks a second agent to check every code against the codebook and to keep a record. Soon a table arrives with 500 rows. Each row quotes the review, names the rule that was applied, and ends with "correct" or "not correct." Can the student now rely on the coding?

The question is becoming an ordinary one. AI agents search literature, run analyses, code text, and draft sections, and systems that chain these steps with little supervision already exist (Lu et al. 2024). An editorial in this journal observed that "the era of human-AI collaboration in research has already begun" (Gopal et al. 2025). Journals have responded with rules about whether AI may be used and how its use should be disclosed. These rules differ a great deal, but those that address authorship agree that people, not machines, answer for the work. Someone therefore has to check what the agent has done. Because checking is slow and agents are cheap, it is tempting to delegate the checking as well.

The table with 500 rows looks like an audit trail. Whether it works like one is less clear. An audit trail earns trust because it is hard to produce without having done the work. An agent, by contrast, can write "checked and correct" whether or not it was able to recognize an error in that row. If complete logs reliably came from effective checks, verification could be delegated along with the work. If they do not, a detailed log may do harm, because it gives authors, reviewers, and readers a reason to stop looking.

Information systems (IS) research is well placed to study this problem. Baird and Maruping (2021) describe how people and agentic artifacts delegate tasks to one another, and later work has examined why such delegation succeeds or fails (Fügener et al. 2022, Fechner et al. 2025). This literature has mostly dealt with the first handover, in which a task passes from one party to another. We look at what happens when the *verification* of that task is handed over too. We call this arrangement second-order delegation and ask two questions:

*RQ1. Does a complete verification log written by an AI agent indicate that the agent's check was effective?*

*RQ2. If not, how can a researcher find out which checks can be delegated to an agent?*

We answer them with three studies in which AI agents checked research material whose errors we knew. In Study 1, four models checked 120 files with 2,400 planted errors. We had expected complete logs to hide many errors. On average, they did not: the models missed 5.4%. What caught our attention was the distribution. One model missed nothing, while another missed 40% of unmarked duplicates, and seven of the 40 combinations of model and error type accounted for 84% of all misses. The logs of strong and weak checks looked alike. Study 2 turned to real discrepancies in the reference lists of published papers and showed when results from planted errors carry over to natural ones. Study 3 took the patterns we had found in the data, stated them as hypotheses, and tested them on two new tasks, qualitative coding and the reproduction of regression results. The central pattern held. One of our expectations, that explicit rules would repair weak checks by a wide margin, did not.

The paper makes three contributions. First, it extends delegation theory to second-order delegation. We show that an agent's report on its own checking cannot settle whether the check was any good, and that the reliability of a check belongs to a pair of agent and error type and not to the agent as such. Appraising "the agent," as both researchers and policies tend to do, is therefore the wrong unit of analysis. Second, the paper separates reasons why delegated verification fails. Some errors lie beyond the agent's ability. Others are overlooked because the instructions never said that they were errors, or because nothing directed the agent's attention to them. These failures look identical in a log but call for different remedies. Third, the paper turns these insights into a procedure, Accountable Delegation. Researchers plant known errors before a check, estimate detection for each type of error, decide type by type what to delegate, and report the result in a short record.

We study agents, not people. We do not claim that readers trust such logs too much, nor that our procedure changes how researchers behave. Our claim is narrower: a complete log is not evidence of an effective check, and better evidence is within easy reach.

# Theoretical Background

## Delegation and Its Second Order

Baird and Maruping (2021) argue that agentic IS artifacts can no longer be treated as passive tools. Such artifacts accept tasks, make choices, and act on behalf of others. In their framework, the relationship between a human and an agentic artifact is one of delegation, and it works through three mechanisms: appraising the other party, distributing the task, and coordinating the work. Subsequent studies have shown how difficult these mechanisms are in practice. People delegate poorly to AI because they misjudge what they themselves know (Fügener et al. 2022), and an agentic system that stands between two people changes the relationship between them (Fechner et al. 2025).

What this work has left largely open is who checks the delegated task, and what follows if that role is delegated too. Consider our student again. The first delegation produces 500 codes. The second produces a *statement about* those codes. The two outputs differ in kind. The codes can be compared with the reviews. The statement can be compared only with something the student does not have, namely a list of the errors that were there to be found. We use the term *second-order delegation* for arrangements in which an agent is asked to verify work that was itself delegated.

Agency theory helps to explain why this second step is awkward. It starts from the observation that a principal often finds it hard or costly to know what an agent has actually done (Eisenhardt 1989). Reporting is one answer to this problem. In second-order delegation, however, the report comes from an agent as well, so the uncertainty is passed on and not removed. Tomašev et al. (2026) notice the same recursion in chains of AI agents and propose that agents pass signed attestations of their checks along the chain. An attestation can establish that a check was reported, and by whom. It cannot establish that the check was able to find an error.

Research on control in IS projects points to a way out. It distinguishes the control of behavior from the control of outcomes and links the latter to whether outcomes can be measured (Kirsch 1996). A verification log is a record of behavior: it says which units were examined and how. The outcome of verification is something else, the share of existing errors that the check finds. Normally nobody knows this share, because nobody knows how many errors there were. The only information in the principal's hands is behavioral, and in the case of an AI agent it is also very cheap to produce.

## Why a Verifier Fails

A log that marks a faulty unit as correct can come about in different ways. Agency theory would look first to diverging interests, but AI agents can fail their principals without any. Ante (2026) argues that the binding constraint is often the instruction itself: a principal cannot fully specify what the agent should do, and the resulting loss arises even if the agent has no goals of its own. He calls this specification cost.

Building on this idea, we distinguish two sources of failure in verification. In a *capability gap*, the agent does not recognize the error. It reads two reviews that say the same thing in slightly different words and does not notice. In a *specification gap*, the agent could see the difference, but the rule does not say that it counts. It finds that a reference gives the page numbers of an advance online version, judges this to be harmless, and moves on. Both leave the same trace, a unit marked as correct. The remedies differ. A capability gap calls for another verifier, whereas a specification gap calls for a better rule.

There are reasons to expect capability gaps to be uneven. Large language models do well on some research tasks and poorly on others that seem just as easy. In a reanalysis of 169 published studies, models reached the original qualitative conclusion in 80% of cases but recovered the original effect size in only 24% (Holtdirk et al. 2026). Fabricated references remain a known weakness: Zhao et al. (2026) conservatively estimate about 147,000 of them in papers from 2025 alone. Models also struggle to correct their own reasoning without outside feedback (Huang et al. 2023), and the explanations they give do not reliably show how an output came about (Lotz and Wenzel 2026). If ability varies this much across tasks, it may vary just as much across the types of error that a single check is supposed to catch. An average detection rate would then say little about any particular check.

## Planted Errors as Private Information

The way out of the recursion is information that the verifier does not have. If the researcher adds errors to the material before the check and keeps the list, the outcome of verification becomes measurable: one simply counts how many of the added errors were flagged.

The idea has a long history. Software engineers have seeded faults into programs to evaluate tests, and they have used related techniques to estimate how many defects an inspection leaves behind (Briand et al. 2000). They have also learned that the technique has limits. Andrews et al. (2005) found that faults seeded by hand differed from real faults in how easily tests detected them. More recently, researchers have planted errors to benchmark language models. Xi et al. (2025) inserted errors into scientific papers, and the best of five models identified 39.1% of them. Song (2026) planted 150 errors in code and texts to learn when a second model improves a review.

Our use is different. These studies plant errors to compare models or review setups in general. We treat planted errors as private information that a particular researcher holds about a particular check, and as a condition that the check must meet before anyone relies on its log. This raises two questions that benchmarks leave open. Does a test on one part of the material predict how the same check performs on the rest? And do planted errors behave like the errors that occur naturally?

IS scholars have begun to set out principles for responsible use of generative AI in research (Susarla et al. 2023, Gopal et al. 2025, Hanneke et al. 2026), have identified the epistemic shifts that agentic systems bring to behavioral research (Grover and Tarafdar 2026), and have tested AI within single methods such as grounded theory (Zhou et al. 2024). These contributions ask whether the output of AI can be trusted. We ask whether an agent's account of its own checking can be. The answer matters for all of them, since most safeguards end with a recommendation to verify.

# Overview of the Studies

The three studies build on one another. Study 1 is an experiment with constructed research files, in which we knew every error. Study 2 applies the same idea to published reference lists, which contain discrepancies that nobody planted. Study 3 returns to controlled material but uses real comments and real data, and it was designed to test what the first two studies had suggested.

We want to be open about the order of discovery, because it affects how the results should be read. We began with a different question, namely whether checking by agents reduces errors. A pilot in two rounds showed no advantage over ordinary review rounds, but it revealed complete logs that had missed errors (Online Appendix A to C). We then designed Study 1 around the logs. Its main result, the uneven distribution of misses, was not among its hypotheses. Study 3 exists for this reason. It turns the exploratory results into predictions, with thresholds and analysis code fixed before any model saw the material.

All studies used the same four models from different developers: Claude Haiku 5.5, GPT-6 Luna, Mistral 5 Flash, and Qwen4 35B. They are small, inexpensive models of the kind that researchers can afford to run over large amounts of material. Each prompt asked for a check of every unit and for logged evidence. We scored a unit as flagged if the log marked it as not correct, whatever reason was given, which favors the verifier. For each study we committed a plan to a version-controlled repository before the main run. Confidence intervals come from resampling packets of material, and in Study 3 also data sets, because errors within a packet are not independent.

# Study 1: What Complete Logs Hide

## Design

We built 30 packets that resemble the working files of a small research project. Each contained 62 source records, 49 literature entries, 150 customer reviews with topic and sentiment codes, and a regression output with a specification. We wrote the reviews ourselves. Every packet carried 20 planted errors of ten types, among them unmarked duplicate reviews, wrong sentiment or topic codes, wrong references, missing entries, altered numbers, and wrong totals. All four models checked all packets, which gives 120 runs and 2,400 chances to catch an error. The prompts asked explicitly for duplicates, missing papers, and totals, and the packets contained everything needed to find each error.

We planned four hypotheses. The first was that complete logs would miss clearly more than 5% of the errors. The others concerned errors that span several units, the stability of detection across two random halves of the errors, and the bias of a test that contains only simple errors.

## Results

Every log met our definition of a complete check. Taken together, the models missed 130 of the 2,400 errors, or 5.4% (95% confidence interval, or CI, of 4.6 to 6.3). Our first hypothesis was therefore not supported, because the interval does not lie above 5%. Errors that span several units were not missed more often than errors within one unit (5.1% against 5.8%), and tests with simple errors only did not overstate detection. The hypothesis on stability was supported, but it is a weak test, since the two halves differed only by chance.

Had we stopped here, the message would have been reassuring. Figure 1a shows why it should not be. The models differed widely, from no missed error (Mistral) to 13.8% (GPT-6 Luna). So did the error types. All models caught every altered finding and every altered number. Unmarked duplicates were a different matter: Mistral found all of them, and GPT-6 Luna missed 40%. Of the 40 combinations of model and error type, which we call *pairs*, 25 had no miss at all. Seven had miss rates above 10%. These seven held 19% of the errors and 84% of the misses (CI 79 to 89). Chance does not produce such a pattern. If every pair had the same miss rate of 5.4%, about two pairs would show no miss, and the highest rate would lie near 13%.

![Share of Planted Errors Missed, by Error Type and Model](figure1.png)

*Note.* Cells show the percentage of planted errors that the check did not flag. (a) Study 1, 30 to 90 errors per cell. (b) Study 3 under the base rule, 60 errors per cell. An asterisk marks the three types whose status the base rule leaves open.

The logs gave no hint of this. In 59 of the 120 runs, a complete log hid at least one error. By our measure of completeness, the model that missed nothing and the model that missed most were indistinguishable.

We then asked, again after seeing the data, what a researcher would have gained from testing the checkers first. We split the packets at random into two halves, treated one as a test and the other as later work, and repeated this 2,000 times. Accepting every complete log lets 5.4% of the errors pass. Accepting a model only if it flagged at least 90% of all test errors lowers this share to 2.6%, but also means giving up a quarter of the agents' work. Accepting a model *separately for each error type*, by the same 90% criterion, does better on both counts. It keeps 82% of the work with the agents and lets 1.5% of the errors in that part pass. In the part that this rule rejects, the checkers missed 23.4%.

Study 1 thus suggests an answer to our first question. A complete log says nothing about the quality of the check. It also hints at an answer to the second: a test with known errors can sort good checks from bad ones, provided that it is done error type by error type. Because both observations came from the data, we treat them as hypotheses for Study 3.

# Study 2: From Planted to Natural Errors

A test with planted errors is useful only if a checker treats real errors in much the same way. Study 2 examines this for the checking of references, a task in which each case can be compared with a public record.

## A Published Coding Table

We first used a table that accompanies a forthcoming IS paper on digital nudges (Bartosiak 2026). It assigns 213 papers to categories and lists their references. Before any model saw the table, a program compared it with public records and found 19 irregularities. Twelve were simple, such as empty cells or citations that did not match the reference list. In the other seven, the volume or page details differed from the public record, mostly because they described an advance online version. We do not regard these as errors by the author. For our purpose, what matters is that they are differences that nobody planted.

We planted 15 errors in each of ten copies of the table and accepted a model for a type of check if it flagged at least 28 of 30. For simple irregularities, the test gave a fair picture: the models went on to flag 141 of 144 natural cases across repeated runs. For reference details it did not. All four models passed the test, with 97% of planted errors flagged overall, yet they flagged only 37 of 84 natural cases (44%). The planted errors had been small changes to volumes and page numbers. Most natural cases had another form, such as "1–23" in place of an article that starts on page 799.

## References in Four Journals

Seven references are a thin basis, so we looked for more. Four IS journals deposit their reference lists in a public registry. We compared 12,049 references from 475 papers with the records of the cited works and found that 255 (2.1%) differed in volume, first page, year, or first author, or pointed to another work. The cause may lie with the authors, the publisher's deposit, or the record itself, so we speak of discrepancies and name no paper. One half of the papers showed us which forms of discrepancy occur and how often. The other half supplied 92 natural cases for the test. The four models checked lists that contained errors we had simply imagined, errors sampled from the observed forms, or the natural discrepancies.

This time the results carried over. The models flagged 99.7% of the imagined errors, 99.9% of the sampled ones, and 99.0% of the natural ones. We had also predicted that sampled errors would come closer to the natural rate than imagined ones. With detection near its ceiling in every condition, there was no difference to be found.

## What the Rule Had Left Unsaid

Why, then, had the published table gone wrong? The logs offered a clue. In 17 of the 47 cases that had passed, the agent named the difference and accepted the reference anyway. Our rule asked for the same volume and first page, but it did not say whether an advance online version was a problem. The models appear to have decided that it was not, as many human readers might.

We added one sentence that settled the matter and ran the check on the published table again, with new runs under both rules. Under the original rule, the models flagged 128 of 252 natural cases (51%). With the added sentence, they flagged all 252. The failure had not been one of ability. In the terms introduced above, it was a specification gap.

Two cautions apply. We wrote the sentence after seeing which cases had passed, and it did two things at once: it stated a rule, and it told the agent where to look. Study 3 separates the two.

# Study 3: Testing the Findings as Predictions

## Hypotheses

Studies 1 and 2 left us with several expectations, which we now state formally. If the reliability of a check belongs to a pair of agent and error type, misses should again be concentrated, and the pairs that look weak in a test should be weak in later work.

*Hypothesis 1. Misses vary across error types beyond chance, and the quarter of pairs with the highest miss rates in a test half accounts for more than half of the misses in later work.*

If this is so, a fixed threshold should be able to sort the checks.

*Hypothesis 2. Pairs that detect less than 90% of errors in the test half miss at least 10 percentage points more errors in later work than pairs that reach 90%.*

These differences should not show in the completeness of the logs.

*Hypothesis 3. At least 95% of the logs of every model are complete.*

If some failures are specification gaps, stating the rule should close them, and it should do more than merely point to the right place.

*Hypothesis 4. For errors whose status the instructions leave open, an explicit rule raises detection by more than 10 percentage points over an instruction that only directs attention to them.*

Finally, tests should predict natural errors if, and only if, the planted errors are drawn from forms that occur.

*Hypothesis 5. (a) Planted errors sampled from observed confusions are flagged at a rate within 10 percentage points of natural deviations. (b) Imagined errors overstate that rate by more than 10 percentage points.*

We fixed in advance that our overall account would count as confirmed only if Hypotheses 1, 2, and 4 all held.

## Tasks and Design

We chose two tasks that differ from the earlier ones and from each other. The first, *qualitative coding*, requires interpretation. The material consists of real online comments from GoEmotions, a public data set in which several raters assigned emotions to each comment (Demszky et al. 2020). We used comments that at least three raters had coded and on which all of them agreed. Each of 30 packets held 50 comments with a code, a supporting quote, a mark for duplicates, and a table of counts. The second task, *statistical reproduction*, has definite answers. We ran regressions on 15 public data sets on topics such as wages, house prices, and schools. A program then wrote 40 statements about the output for each of 60 packets, much like the sentences of a results section.

We planted 840 errors of 14 types. In the coding task they included a code from the opposite end of the emotional range, a code that raters often confuse with the right one, a quote with one altered word, an unmarked duplicate, and a wrong count. In the statistical task they included altered numbers, wrong statements about significance or direction, a wrong sample, percentages in place of units, numbers cut off instead of rounded, and causal wording for a mere association. Online Appendix F lists all types.

Every packet was checked under three versions of the instructions. The *base rule* did not say whether altered quotes, causal wording, and truncated numbers count as errors. The *attention rule* added a sentence asking the agent to look closely at wording and final decimals, again without saying what counts. The *explicit rule* stated that these cases are errors. Comparing the last two isolates the effect of a clear rule from that of a hint. We assigned packets to a test half and a "later work" half in advance. A further set of 80 comments, on which exactly one rater had departed from all others, supplied natural deviations. With four models, the design comprises 1,112 runs, all of which returned a readable log.

## Results

Table 1 summarizes the tests.

Table: Hypotheses and Results of Study 3

| Hypothesis | Result (95% CI) | Outcome |
|:-------------------------------------|:------------------------------------------|:-------------|
| 1. Concentrated misses | Permutation *p* = 0.001; weakest quarter of pairs holds 83.2% of later misses (77.6 to 89.4) and 25% of errors | Supported |
| 2. 90% threshold | Later misses of 24.4% below and 1.9% above the threshold; difference 22.6 points (17.5 to 27.6) | Supported |
| 3. Complete logs | 99% to 100% complete for every model | Supported |
| 4. Explicit rule against attention rule | Detection of 97.9% against 92.2%; difference 5.7 points (3.9 to 7.2) | Not supported |
| 5a. Sampled errors match natural deviations | 66.2% against 55.6% flagged; difference 10.6 points (−2.8 to 23.4) | Not supported |
| 5b. Imagined errors overstate | 93.8% against 55.6% flagged; difference 38.1 points (28.2 to 48.1) | Supported |

### Uneven Detection and the Threshold.

The pattern of Study 1 returned on new material. Under the base rule, the models missed 233 of 3,360 errors, or 6.9%, and again this average describes almost no one (Figure 1b). Thirty-one of the 56 pairs had no miss. At the other extreme, one model missed 70% of altered quotes. The 14 pairs that looked weakest in the test half contained a quarter of the errors in later work and 83% of the misses, in line with Hypothesis 1.

The threshold did its job as well. It accepted 44 pairs, which together covered 79% of the errors. In later work these pairs missed 1.9% (CI 1.1 to 2.7), compared with 24.4% for the 12 rejected pairs. Accepting whole models by the same criterion would have let 4.8% pass. Meanwhile, almost every log was complete, and in 136 of 360 runs a complete log hid at least one error.

Because four models and two tasks are few, we checked whether any one of them drives the result. This check was not planned. Leaving out one model at a time, the weakest quarter of pairs still held between 72% and 84% of later misses. It held 62% in the coding task alone and 90% in the statistical task alone.

The location of the weak spots is informative. In seven of the nine statistical error types, no model missed a single error. Misses clustered where the agent had to judge meaning. The models let 34% of the easily confused codes pass, and 15% of causal statements. Detection in the coding task also came at a price: the models flagged 12.2% of the codes on which all human raters had agreed. Some of these objections seemed reasonable to us, but a researcher would have to work through all of them. In the statistical task, false alarms were rare (at most 0.3%).

### Explicit Rules.

Hypothesis 4 was not supported. For the three open error types, detection rose from 84.6% under the base rule to 92.2% under the attention rule and 97.9% under the explicit rule. Stating the rule thus added 5.7 points to the effect of pointing to the right place. The gain is reliably above zero but falls short of the 10 points we had set. With hindsight, the threshold was out of reach, since the attention rule left only 7.8 points to gain. We had not foreseen how much the hint alone would do, and we let the verdict stand.

The gain was confined to the types that the rule addressed, and false alarms did not increase. It was also concentrated. The model that had struggled with altered quotes flagged 30% of them under the base rule, 27% under the attention rule, and 88% under the explicit rule. For this pair the hint was useless and the rule decisive. For causal wording it was the other way around: the hint raised detection from 85% to 99% and left the rule little to add. We noticed this contrast after the run and return to it in the discussion.

### Natural Deviations.

When one rater had departed from all the others, the models questioned that rater's code in 55.6% of cases. Planted errors sampled from observed confusions were flagged more often, in 66.2% of cases, and the interval is too wide to call the two rates similar. Hypothesis 5a is therefore not supported. Imagined errors were far off the mark. Codes from the opposite end of the emotional range were flagged in 93.8% of cases, which overstates the natural rate by 38 points, as Hypothesis 5b predicts. Sampling errors from real ones helped, but it did not remove the optimism of the test. A natural deviation is, to be sure, a disagreement and not a proven mistake, and comments on which raters disagree are harder to code. That is exactly the difficulty that a planted error does not reproduce.

## Summary of Study 3

By the standard we had set, our account is confirmed in part. The claim that detection depends on the pair of agent and error type now rests on a prediction that held, and so does the claim that a simple threshold sorts later checks. The claim about explicit rules has to be narrowed. They help, but the dramatic effect of Study 2 belongs to one task, and a good part of it may have come from directing attention.

# Accountable Delegation: A Procedure for Second-Order Delegation

The studies show that a researcher can learn which checks to delegate, but only by bringing information that the agent does not have. We now turn this insight into a procedure that follows the three mechanisms of Baird and Maruping (2021) and adds a fourth step for the reader.

## Appraise the Check, Not the Agent

The first question is whether an independent standard exists. A reference exists or it does not, and a regression can be run again. For tasks of this kind, errors can be planted and detection can be measured. Choosing a research question or interpreting an anomaly has no such standard. An agent may offer options here, but its output remains an opinion, and the decision belongs to a person.

Where a standard exists, the researcher draws a sample of the material, finds its irregularities by some means other than the agent, and sorts them by form. "Page number off by one" and "pages of the advance version" are two forms, and a checker may handle one and not the other. About 30 errors per type are then planted, in proportion to how often the forms occur. If a checker flags all of 30, its detection rate for that type is at least 0.90 with 95% confidence. We call the list of detection rates by error type the *detection profile* of a checker. False alarms belong in it too, because every one of them costs the researcher time.

## Distribute by Error Type

The detection rate has a direct bearing on what an audit shows. Suppose an audit of *n* randomly chosen units finds no error. If the check never misses anything, the upper 95% confidence bound on the error rate *e* is 1 − 0.05^1/*n*^, or roughly 3/*n*. If the check finds an existing error only with probability *d*, the bound becomes

$$e \le \frac{1-0.05^{1/n}}{d}.$$

A clean audit of 299 units suggests an error rate of at most 1%. With a checker that finds 60% of the errors of a certain type, the same clean audit is compatible with a rate of about 1.7%. A log that does not report *d* therefore overstates what has been shown.

Natural errors can also take forms that were never planted. If a sample contains *m* irregularities and *s* of them have a form that occurs only once, about *u* = *s*/*m* of all irregularities have a form that has not yet been seen (Good 1953). Assuming the worst, that the checker misses all of these, a cautious planning value for detection is

$$d_{\text{real}} \ge (1-u)\,d.$$

This value worked reasonably well for references: three of the four models met it, and the fourth fell short by less than one point. In the coding task it would have been too optimistic, because natural deviations were harder to detect than planted errors of the same form. For interpretive tasks, we recommend treating it as an upper estimate.

Whether checking is worthwhile at all depends on costs. Let *v* be the cost of checking a unit, *h* the cost for a person to redo it, and *L* the loss when an error is published. Checking pays when the error rate exceeds

$$e^{*} = \frac{v}{d\,(L-h)}.$$

Two practical points follow. Small sets should be checked completely, since a paper with 80 references can never support a clean audit at the 1% level. And checks that fail the test should go elsewhere: to a program where the check can be computed, to another model that passes, or to a person. In both studies, accepting checks type by type let fewer errors pass than accepting or rejecting whole models.

## Coordinate Through the Errors That Pass

Planted errors that slip through are the most useful part of the test, because the researcher knows that they are errors and can read what the agent wrote about them. Table 2 links what the log shows to what to do next.

Table: Reading the Result of a Planted-Error Test

| Result for an error type | Likely meaning | Next step |
|:-------------------------------|:----------------------------------|:--------------------------------------|
| High detection; forms well covered | The check finds the errors that occur | Delegate, and report the detection rate and false alarms |
| High detection; many unseen forms | The check works for the forms that were planted | Sample more material and plant again |
| Low detection; log describes the difference | The rule is unclear | State the rule and test again |
| Low detection; log is silent | The agent overlooked the difference or cannot recognize it | Point to the place and test again; if this fails, change the verifier |
| No independent standard | Detection cannot be measured | Treat the output as an opinion |

A few safeguards complete the step. Checks that concern the whole set, such as duplicates and totals, are best left to a program where possible. Any revised file should be compared mechanically with the previous one, because in our pilot one revision silently deleted correct work. And every planted error must be removed before the work continues.

## Disclose What Could Have Failed

Readers need to see the result. We propose a record with one row for each delegated task and six fields: the task and the degree of autonomy; the model, version, and dates; the sources and tools available to the agent; the check, including who checked what share and the detection rate for each error type; the errors found and what was changed; and the person who accepted the result. The fourth field is what distinguishes the record from an ordinary AI statement. "All codes were verified by a second model" can be written about any check. "The second model flagged 28 of 30 planted duplicates and 19 of 30 miscoded ironic comments" could have turned out otherwise, and for that reason it tells the reader something.

# Discussion

## Implications for Delegation Theory

Delegation theory asks how tasks, rights, and responsibilities pass between people and agentic artifacts (Baird and Maruping 2021). In research, work moves easily and responsibility does not, and verification is supposed to bridge the gap. Our studies show what happens when verification moves as well. The gap does not close. It reappears one level up, because someone must now establish that the check could have found the errors. A third agent that checks the second would only repeat the problem, and so would a signed attestation, since virtually every log in our experiments already attested a complete check. The regress ends where information enters that the agents did not supply: an error planted by the researcher, a program, or a source that a person has opened.

*Proposition 1. In second-order delegation, the completeness of a verifier's report does not indicate its effectiveness unless the principal holds information that the verifier lacks.*

This proposition gives control theory a new boundary case. When outcomes are hard to measure, principals are usually advised to watch behavior instead (Eisenhardt 1989, Kirsch 1996). That advice presupposes that behavior is costly to display. A person who fills in 500 rows has at least looked at 500 reviews. For an AI agent, the display of diligence costs next to nothing, so behavioral evidence loses its value just when outcome evidence is missing. Planted errors restore some of the latter.

Our second result concerns the unit of appraisal. The delegation literature speaks of appraising the agent, and everyday practice does the same when it asks which model is best. In our data this question had no useful answer. The weakest model of Study 1 found every altered number. The model in Study 3 that missed 70% of altered quotes found every error in seven statistical types.

*Proposition 2. Effectiveness in verification belongs to the pair of agent and error type. Appraising the agent as a whole leads principals to accept weak checks from strong agents and to reject strong checks from weak ones.*

Third, our results refine the account of why verifiers fail. We started from two gaps, one of capability and one of specification. Study 3 suggests that a third belongs beside them. For causal wording, a hint about where to look was almost enough: the agents had the ability, and they needed no statement that such wording was wrong, but they did not apply what they knew until prompted. We call this an *attention gap*. For altered quotes, the hint did nothing for the weakest model and the rule did a great deal, which is the signature of a specification gap. Some easily confused codes passed under every rule, which points to a limit of capability, or to a standard that is itself uncertain.

*Proposition 3. Failures of delegated verification arise from gaps in capability, specification, or attention. A more capable agent, an explicit rule, and a directed instruction each reduce mainly the failures of their own kind.*

Our data support this proposition only in part. We varied rules and hints but did not test whether a more capable agent closes what remains, and the distinction between the last two gaps emerged after the fact. It does extend the idea of specification cost (Ante 2026) in one respect. Such a cost is normally invisible to the principal. A planted error that the agent describes and then accepts makes it visible, and shows which part of the instruction is missing. Nothing in our results required the assumption that agents pursue interests of their own, although settings that reward an agent for passing work may be different.

## Implications for IS Research Methods

The most direct implication is that verification by AI should be reported like any other measurement. IS researchers do not write that two coders "checked the codes carefully." They report agreement, often for each category, because an overall figure can conceal a category on which coders disagree. A detection profile applies the same reasoning to an AI verifier. It belongs in the methods section, next to the sample size and the codebook.

The results also caution against testing with convenient errors. The errors that come to mind first, such as a digit changed or a sentiment reversed, were the ones that agents caught almost without fail. A researcher who plants only these will certify nearly any checker. In the coding task, imagined errors suggested a detection rate of 94% where natural deviations were questioned only 56% of the time. Collecting real irregularities first takes more effort, but without it the test mostly measures the researcher's imagination.

Finally, our work speaks to the broader effort to make research designs explicit. Causal diagrams bring identifying assumptions into the open (Tafti and Shmueli 2025), and recent guidance on multimethod research asks authors to justify how methods are combined (Sarker et al. 2025). The division of labor between people and agents deserves the same treatment.

## Implications for Journals and Reviewers

We compared the AI policies that apply to authors at major IS journals (Online Appendix D). They range from welcoming AI agents (Elsevier 2026) to prohibiting generative AI in nearly all intellectual tasks (Davison et al. 2026). INFORMS (2025) permits AI assistance, requires that it be disclosed, and holds authors responsible for the content. The policies ask which tool was used and for what purpose, and one asks authors to document how they verified the output. None of those that we could read in full asks for evidence that the verification could have found an error.

A requirement to describe one's AI checks will produce descriptions, and agents will write them fluently. The requirement gains force only if the description contains something that could have failed. Journals could ask for the six-field record, and reviewers could use it to decide where to look. A large delegated task whose only check is a log written by an agent deserves a closer look, and so does a log that reports a complete check, no errors, and no detection rate.

The procedure has costs of its own. Planting errors takes time, and small teams may feel the burden most. There is also a cost for training. The ability to judge an agent's work comes from having done such work oneself, which suggests that doctoral students should complete each core task by hand before they delegate it.

## Limitations

Several limits should be kept in mind. First, most of our errors were planted, and much of the material was constructed or generated by program. Study 2 uses natural discrepancies, but for one kind of task, and the natural deviations in Study 3 are disagreements among raters. Second, we tested four small models at one point in time. Larger or newer models will probably miss fewer errors, and the weak pairs will be different ones. Our claim is not that particular models fail at particular tasks. It is that their logs did not reveal where they failed. Whether that remains true for more capable models is an empirical question, and the procedure offers a way to answer it. The models may also have met the public data of Study 3 in training, though not our errors.

Third, the central pattern was discovered in Study 1 and confirmed in Study 3 by the same team, with the same models. A replication by others would be a stronger test. Each packet in Study 3 was checked once per model and rule, so we cannot separate stable weaknesses from variation between runs within a packet. Fourth, no human participants took part. We do not know how researchers read such logs or whether they over-rely on them. That question is the natural next step, and our results show why it matters: a reader who trusts a complete log will usually be right and will have no way of telling when not. Finally, the audit bound assumes that units are sampled at random and that errors are independent. Agent errors tend to cluster, for example by language or document type, and separate audits are then needed for each group.

# Conclusion

Verification is often described as the safeguard that makes the use of AI in research acceptable. If the safeguard is itself delegated to AI, it needs a safeguard of its own. Across our experiments, agents reported complete checks almost without exception. They were right most of the time, and where they were wrong, their logs did not show it. What did show it was a small number of errors whose location only we knew. Researchers who want to rely on an agent's check can do the same. They should ask not whether the log is complete, but which errors the check would have caught.

# Use of Generative AI {.unnumbered}

Generative AI was used substantially in this research. Claude (Anthropic, [model version to be added]) was used in December 2026 to search and summarize literature, develop the procedure, design and run the studies, analyze the data, and draft the manuscript. The four models named in the overview of the studies were the objects of study. The GenAI Use Appendix (Online Appendix G) documents tools, stages, prompts, verification, and failures. [To be completed by the author: which outputs the author reviewed, what was changed, and a statement of full responsibility for the content.]

# Data and Code {.unnumbered}

Plans, prompts, code, and numerical results are available to reviewers at [anonymized link to be added].

# References {.unnumbered}

Andrews JH, Briand LC, Labiche Y (2005) Is mutation an appropriate tool for testing experiments? *Proc. 27th Internat. Conf. Software Engrg.* (ACM, New York), 402–411.

Ante L (2026) Specification cost: Relocating the binding constraint in delegation to AI agents with externally supplied objectives. *Tech. Soc.* 88:103503.

Baird A, Maruping LM (2021) The next generation of research on IS use: A theoretical framework of delegation to and from agentic IS artifacts. *MIS Quart.* 45(1):315–341.

Bartosiak M (2026) Types of nudges enabled by digital technology. Data set, Zenodo. https://doi.org/10.5281/zenodo.21535693.

Briand LC, El Emam K, Freimut BG, Laitenberger O (2000) A comprehensive evaluation of capture-recapture models for estimating software defect content. *IEEE Trans. Software Engrg.* 26(6):518–540.

Davison RM, Díaz Andrade A, Eckhardt A, van Offenbeek M, Techatassanasoontorn AA, Marabelli M, Nielsen P, Panteli N, Schwabe G, Hardin A, Cooper V (2026) Research integrity matters, but it is undermined by generative AI. *Inform. Systems J.* 36(6):817–822.

Demszky D, Movshovitz-Attias D, Ko J, Cowen A, Nemade G, Ravi S (2020) GoEmotions: A dataset of fine-grained emotions. *Proc. 58th Annual Meeting Assoc. Comput. Linguistics* (Association for Computational Linguistics), 4040–4054.

Eisenhardt KM (1989) Agency theory: An assessment and review. *Acad. Management Rev.* 14(1):57–74.

Elsevier (2026) Generative AI policies for journals. Accessed December 27, 2026, https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals.

Fechner P, Lämmermann L, Lockl J, Röglinger M, Urbach N (2025) Toward triadic delegation: How agentic IS artifacts affect the patient-doctor relationship in healthcare. *J. Assoc. Inform. Systems* 26(6):1703–1736.

Fügener A, Grahl J, Gupta A, Ketter W (2022) Cognitive challenges in human–artificial intelligence collaboration: Investigating the path toward productive delegation. *Inform. Systems Res.* 33(2):678–696.

Good IJ (1953) The population frequencies of species and the estimation of population parameters. *Biometrika* 40(3–4):237–264.

Gopal RD, Li J, Riemer K, Sarker S, Singh PV, Susarla A, Bichler M, Thatcher JB (2025) Inventing with machines: Generative AI and the evolving landscape of IS research. *Inform. Systems Res.* 36(4):1949–1967.

Grover V, Tarafdar M (2026) The changing landscape of behavioral IS research: Navigating agentic, epistemic, and cognitive shifts. *J. Assoc. Inform. Systems* 27(3):568–580.

Hanneke B, Hering F, Pfeiffer J, Reijers H, Hinz O (2026) Academic publishing in the age of generative AI. *Bus. Inform. Systems Engrg.* 68(4):729–737.

Holtdirk T, Marcolongo P, Steinberg Schulten A, Henninger F, Rose S, Ball S, Ma B, Kreuter F, Weinmann M, Feuerriegel S (2026) Automated reproducibility assessments in the social and behavioral sciences using large language models. Preprint, arXiv:2606.13670.

Huang J, Chen X, Mishra S, Zheng HS, Yu AW, Song X, Zhou D (2023) Large language models cannot self-correct reasoning yet. Preprint, arXiv:2310.01798.

INFORMS (2025) Strengthening ethical standards in scholarly publishing at INFORMS. *OR/MS Today* (April 23), https://doi.org/10.1287/orms.2025.04.23.

Kirsch LJ (1996) The management of complex tasks in organizations: Controlling the systems development process. *Organ. Sci.* 7(1):1–21.

Lotz J, Wenzel M (2026) Research with AI agents: How agentic systems are changing scientific work. Preprint, arXiv:2609.31219.

Lu C, Lu C, Lange RT, Foerster J, Clune J, Ha D (2024) The AI Scientist: Towards fully automated open-ended scientific discovery. Preprint, arXiv:2408.06292.

Sarker S, Bala H, Hong Y, Kankanhalli A, Rossi M, Gu B, Oestreicher-Singer G (2025) Advancing next-generation multimethod research in information systems: A framework and some recommendations for authors and evaluators. *Inform. Systems Res.* 36(2):647–668.

Song T-E (2026) When does a second model help? Cross-model review in LLM verification. Preprint, arXiv:2610.01471.

Susarla A, Gopal R, Thatcher JB, Sarker S (2023) The Janus effect of generative AI: Charting the path for responsible conduct of scholarly activities in information systems. *Inform. Systems Res.* 34(2):399–408.

Tafti A, Shmueli G (2025) Causal inference grounded in causal diagrams: Benefits, limitations, and opportunities for the information systems field. *MIS Quart.* 49(2):409–428.

Tomašev N, Franklin M, Osindero S (2026) Intelligent AI delegation. Preprint, arXiv:2602.11865.

Xi S, Rao V, Payan J, Shah NB (2025) FLAWS: A benchmark for error identification and localization in scientific papers. Preprint, arXiv:2511.21843.

Zhao Z, Wang Y, Stuart T, De Vaan M, Ginsparg P, Yin Y (2026) LLM hallucinations in the wild: Large-scale evidence from non-existent citations. Preprint, arXiv:2605.07723.

Zhou Y, Yuan Y, Huang K, Hu X (2024) Can ChatGPT perform a grounded theory approach to do risk analysis? An empirical study. *J. Management Inform. Systems* 41(4):982–1015.
