# Online Appendix

This appendix supports the paper "Can an AI Agent Vouch for Its Own Work? Verification Logs and Second-Order Delegation in Research." Appendices A to C report the pilot that led to Study 1. Appendix D compares journal policies. Appendices E and F give details of Studies 2 and 3. Appendix G documents the use of generative AI. Appendix H gives the formulas for planning a test and an audit.

## A. Pilot, first round

The pilot tested an early version of the procedure. It asked whether structured checking by an agent removes more errors than the same number of ordinary review rounds. In this pilot, it did not.

**Design.** We built ten work packets. Each held a protocol, 70 source records from IS journals, 152 invented customer reviews, a regression output, and a working file with 61 literature entries, review codes and an analysis specification. Ten errors were seeded in each file. They included a fabricated reference, a reversed finding, a miscoded ironic review, an unmarked duplicate and a wrong coefficient. Four models from different developers (Claude Haiku 5.5, GPT-6 Luna, Mistral 5 Flash and Qwen4 35B) processed every packet, which gives 40 runs and 400 seeded errors per arm.

Every run began with a single pass that produced a final file. Two arms then continued from that same file with four further calls:

-   **Generic review:** four rounds of "review and correct".

-   **Accountable Delegation:** three separate checks of every unit against its source, with evidence logged, and then one revision.

Scoring was automatic. We committed the analysis plan to the project repository after two calibration rounds and before the main run. The plan named the contrast between these two arms as primary.

**Results.**

**Table A1.** First pilot round: results by arm

  -----------------------------------------------------------------------------------------------------------------------------------
  **Arm**                  **Seeded errors corrected**   **New errors introduced**   **Output tokens per run after the first pass**
  ------------------------ ----------------------------- --------------------------- ------------------------------------------------
  Single pass              380 of 400 (95.0%)            9                           0

  Generic review           394 of 400 (98.5%)            23                          108,498

  Accountable Delegation   382 of 400 (95.5%)            190                         47,401
  -----------------------------------------------------------------------------------------------------------------------------------

Accountable Delegation corrected 3.0 percentage points fewer errors than generic review (95% CI -6.0 to -0.75; sign-flip p = 0.062). The whole interval lies within the 10-point margin set in the plan. We therefore conclude that the structured check had no advantage of practical size on these tasks, and the estimate favors generic review.

Of the 190 new errors, 180 came from one run. The model returned a file with 40 literature entries, no review codes and no analysis specification. Its change list still reported corrections to the analysis. The validity check let this incomplete file through, and we kept it in the planned analysis. Leaving out this packet-model pair, which was not planned, reduces the difference to 1.2 points (-2.8 to 0.3) in the same direction.

**What the failures show.** Three patterns matter for the method:

-   **Unit-by-unit checks miss errors that span units.** Of the 20 errors left after the first pass, 16 were unmarked duplicate reviews. Generic review ended with 38 of 40 duplicates marked, and Accountable Delegation with 30 of 40. The procedure now recommends a program for checks that concern the whole set.

-   **A completed log is not proof of a check.** The verifier flagged only 10 of the 18 errors that it could have found (Appendix C), although its logs listed 152 review checks in every run where a duplicate remained. This observation led to Study 1.

-   **Revision can destroy correct work.** The procedure had no step that compared the revised file with the previous one. The procedure now asks for a mechanical comparison of every revised file with the previous one.

**Limits.** The single pass already corrected 95% of errors, so there was little room for either arm to improve. The tasks supplied every source needed for checking, which is easier than open research. Generic review used the same number of calls but more than twice the output tokens, so the arms were matched on calls and not on effort. The pilot scoring recognizes only the seeded errors and changes to units that were correct. An agent did the checking, so the pilot does not test acceptance by a human.

## B. Pilot, second round

In a second round, we added a check of the whole set and applied revisions by program. These changes did not raise accuracy, and the revised method again did no better than generic review.

**Design.** We built seven new packets of the same size with subtler errors, such as a dropped negation, a percentage changed by one or two points, a paper listed twice, a near-duplicate review and a wrong topic total. The same four models processed them, which gives 28 runs and 280 seeded errors per arm. The revised method used the unit checks of the original method and added one check of the whole set. It returned its revision as a list of edits that a program applied, so units without a logged edit could not change. Generic review had five rounds, to match the five calls of the revised method. The plan was again committed before the main run, and the budget set the number of packets.

Three of the ten errors in each packet are of the kind that the new check targets. This favors the revised method, so the table separates them.

**Table A2.** Second pilot round: results by arm

  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Arm**           **All errors corrected**   **Set-level errors (3 per packet)**   **Other errors (7 per packet)**   **New errors**   **Output tokens per run after the first pass**
  ----------------- -------------------------- ------------------------------------- --------------------------------- ---------------- ------------------------------------------------
  Single pass       265 of 280 (94.6%)         79 of 84                              186 of 196                        6                0

  Generic review    275 of 280 (98.2%)         84 of 84                              191 of 196                        4                146,658

  Original method   272 of 280 (97.1%)         82 of 84                              190 of 196                        8                53,870

  Revised method    272 of 280 (97.1%)         80 of 84                              192 of 196                        8                60,551
  --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

**Results.** The revised method corrected 1.1 percentage points fewer errors than generic review (95% CI -2.1 to -0.4; sign-flip p = 0.25). The interval lies far inside the 10-point margin, so the difference has no practical size. The two versions of the method did not differ (0.0 points, -1.4 to 1.4).

The added whole-set check did not deliver what we designed it for. In two runs, the revision changed a topic total that had been right after the first pass, and in one of them it also spoiled a correct duplicate mark. Counting is a task that a program does exactly and an agent does not. We therefore recommend a program for such checks. That change is untested.

No file was seriously damaged in this round under any arm. The original method had one such failure in the first round and none in this one, so we cannot say that applying edits by program prevented it.

**Cost.** The revised method used 41% of the output tokens of generic review and 54% of its cost, for accuracy within about one point. This was a secondary outcome. In the first round the original method was cheaper as well, but it was also three points less accurate.

## C. What the pilot logs missed

This appendix pools the two rounds: 68 runs with 680 planted errors. It covers the original method in the first round and the revised method in the second. The decision to pool them and to study the logs was made after the pilot results were known.

The first pass left 35 errors uncorrected. Six of them were literature entries that the first pass had removed. The materials did not say which papers belonged in the file, so the verifier could not recognize these gaps. A first analysis had counted them as misses; we found this flaw afterwards and exclude them. The other 29 errors could be found from the materials.

**Table A3.** Detectable errors that the pilot checks flagged and missed

  ----------------------------------------------------------------------------------------------------------
  **Round**      **Detectable errors left by the first pass**   **Flagged by the check**   **Not flagged**
  -------------- ---------------------------------------------- -------------------------- -----------------
  First round    18                                             10                         8 (44%)

  Second round   11                                             9                          2 (18%)

  Both rounds    29                                             19                         10 (34%)
  ----------------------------------------------------------------------------------------------------------

The 95% interval for the pooled share is 20% to 50%, from resampling packets. Three of the four models missed at least one error.

In all 10 missed cases, the log for the affected part listed at least as many checks as the file had units. These cases occurred in 10 of the 68 runs. Eight were unmarked duplicate reviews, one was a wrong topic total, and one was an ironic review.

Detection was the weak point, not correction. Of the 19 flagged errors, 18 were corrected in the final file. Of the 10 that were not flagged, one was. These errors had already survived one pass, so they are probably harder than average, and there are few of them. The figures are not a detection rate for all errors. Study 1 measures that rate directly.

## D. AI policies of IS journals

We looked for the policies that apply to authors at 11 IS journals and at MIS Quarterly Executive. We read five policies in full on the pages of publishers and journals. Rows with an asterisk rest on extracts of the official text returned by a search engine, because these pages refused automated access.

**Table A4.** AI policies relevant to IS journals (\* read in extracts only)

  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Policy**                                   **Covers**                                                                               **Use by authors**                                                                                                                                            **AI as author**                                               **Disclosure**
  -------------------------------------------- ---------------------------------------------------------------------------------------- ------------------------------------------------------------------------------------------------------------------------------------------------------------- -------------------------------------------------------------- ------------------------------------------------------------------------------
  Elsevier (updated December 2026)             Information & Management, Decision Support Systems, JSIS, Information and Organization   Welcomed for literature, ideas, analysis, code and language; inappropriate for sections written "without genuine intellectual contribution from the author"   Authorship has responsibilities "only a person can hold"       Separate AI declaration; use in research methods goes in the Methods section

  Taylor & Francis                             JMIS, EJIS                                                                               Supported for ideas, language, literature classification and code; not for a first draft of a manuscript or its sections; some journals may be stricter       Not allowed                                                    Tool, version, purpose and reason

  Wiley (n.d.)                                 ISJ (publisher level)                                                                    Only as an additional tool; the editor decides whether a use is appropriate                                                                                   Not allowed                                                    On submission, if AI substantially edited, developed or translated the text

  Journal editorial (Davison et al., 2026)\*   ISJ                                                                                      Prohibited for problem formulation, literature synthesis, data analysis, theory and discussion; spelling and grammar checks permitted                         Research is to be conceived, conducted and written by humans   Check box and cover letter

  INFORMS (2025)\*                             Information Systems Research                                                             Permitted; authors answer for all content                                                                                                                     Not allowed                                                    All AI assistance, including drafting, translation and data analysis

  Sage (n.d.)\*                                Journal of Information Technology                                                        Permitted, but not to create or alter core research data                                                                                                      Not allowed                                                    Generative use; language assistance is exempt

  JAIS                                         JAIS                                                                                     Not stated on the page                                                                                                                                        Not stated                                                     Transparency document with every submission

  MISQ Executive                               MISQ Executive                                                                           Encouraged                                                                                                                                                    "All authors must be humans"                                   Cover letter, for first submission and revisions
  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

[Rows with an asterisk to be confirmed by the author on the original pages before submission.]

We found no public AI policy for MIS Quarterly and make no claim about it. The other rows show three patterns. Positions on use lie far apart. Every policy that addresses authorship keeps it human. Disclosure concerns which tool was used and for what. Wiley also asks authors to document how they verified the output. None of the five policies that we read in full asks for evidence that the check could have found an error.

## E. Details of Study 2

**Published coding table.** A program found 12 simple irregularities: three citations that do not match a reference exactly, one year that differs from its citation, and eight empty cells. It also found seven references whose volume or page details differ from the public record. Two of the seven give only an article number, so whether they break our rule is debatable. Without them, 35 of 60 natural cases were flagged. The plan was committed after one calibration copy. The comparison for reference details was added to the plan after calibration, without a decision rule. Two other checks concerned the content and the type of each paper. In at least two of three runs, at least one model questioned the content of nine papers and the type of five. We report these as disagreements, since the definitions given to the models were our wording.

**Scoring.** After the run, we corrected our scoring program, which had failed to read two logs that used another field name. Both scorings are in the repository.

**References in four journals.** The journals are *Information & Management*, *Decision Support Systems*, *MIS Quarterly*, and the *Journal of Strategic Information Systems*. The four models checked lists of 60 references three times. The table gives the results.

**Table A5.** Study 2: planted and natural errors in references from four IS journals

| Errors in the list | Cases | Flagged, four models and three runs |
|:---|:---|:---|
| Imagined | 120 | 1,436 of 1,440 (99.7%) |
| Sampled from observed forms | 119 | 1,427 of 1,428 (99.9%) |
| Natural | 92 | 1,093 of 1,104 (99.0%) |

One sampled case is left out. We had swapped two authors who share a surname, so nothing had changed. With it, the rate for sampled errors is 99.1%, and the conclusions are the same.

**References without a volume.** The material above held only references with both a volume and a page. It lacked the form that agents had passed on the published table, in which the volume is missing and the page comes from the advance version. After seeing the results, we planned a follow-up with 19 natural cases of this kind and 60 planted ones. Agents flagged 85% of the planted cases, with 56% for the weakest model, and 75% of the natural cases. Four of the 19 were a volume and a page run together, such as "10422" for volume 10, page 422, which the agents read correctly and accepted. Without these four, the natural rate was 94%, so our planned explanation, that the form is hard to detect, did not hold. With the explicit rule, detection rose to 100% for the planted cases and for the 15 natural ones.

## F. Details of Study 3

**Coding material.** GoEmotions gives the code of each single rater. We kept comments of 6 to 28 words with at least three raters who each gave exactly one code, and removed comments with offensive or sexual words by a word list. This leaves 4,653 comments with full agreement and 486 in which one rater deviated from at least three others. The deviations were split at random. One half supplied the confusions from which we drew the easily confused codes. From the other half we took the 80 natural deviations.

**Regression material.** The 15 data sets come from the public Rdatasets collection and cover wages, house prices, schools, births, sports and university teaching. Each packet has three regressions that we ran: a short model, a longer one, and the longer one with a logarithmic outcome and a restricted sample. There are four packets per data set.

**Runs.** The study has 30 coding packets and 60 regression packets under three rules, and eight lists with natural deviations under the base rule. With four models, this gives 1,112 runs, all with readable output. Two logs of the weakest model left out at least one unit, one of them under the base rule. Both missing parts count as not flagged.

**Results by error type.** The table gives the share of planted errors that were missed. The first five types belong to coding and the rest to the regressions. Each model met 60 errors of each type under each rule. Types marked with an asterisk are the three open types.

**Table A6.** Study 3: share of planted errors missed, by error type, model and rule

| Error type | Mistral 5 Flash | Claude Haiku 5.5 | Qwen4 35B | GPT-6 Luna | All, base rule | All, attention | All, explicit |
|:--|:--|:--|:--|:--|:--|:--|:--|
| Easily confused code: one that raters often confuse with the right one | 41.7% | 28.3% | 46.7% | 18.3% | 33.8% | 35.8% | 39.2% |
| Altered quote\*: one word dropped, added, or expanded | 6.7% | 3.3% | 70.0% | 18.3% | 24.6% | 21.2% | 5.4% |
| Opposite code: one from the other end of the emotional range | 5.0% | 6.7% | 11.7% | 1.7% | 6.2% | 5.8% | 9.2% |
| Unmarked duplicate | 0% | 0% | 11.7% | 11.7% | 5.8% | 1.7% | 4.2% |
| Wrong count | 5.0% | 5.0% | 1.7% | 8.3% | 5.0% | 6.7% | 6.7% |
| Causal wording\* for an association | 21.7% | 16.7% | 20.0% | 0% | 14.6% | 1.2% | 0.4% |
| Truncated number\*: cut off, not rounded | 1.7% | 1.7% | 21.7% | 3.3% | 7.1% | 0.8% | 0.4% |
| Percent and unit of the outcome confused | 0% | 0% | 0% | 0% | 0% | 0.4% | 0% |
| Altered number, or wrong significance, direction, controls, sample, or comparison (six types) | 0% | 0% | 0% | 0% | 0% | 0% | 0% |

The model columns refer to the base rule.

**A threshold out of reach.** Hypothesis 4 required a gain of more than 10 points over the attention rule. Detection under the attention rule was 92.2%, so the largest possible gain was 7.8 points. The calibration had already hinted at a ceiling. We noted this in the plan before the run and left the threshold unchanged. Of 720 errors of the open types, 56 passed under the attention rule and 15 under the explicit rule.

**Secondary results.** The gain from the explicit rule was larger for the open types than for the others, as predicted (difference 6.5 points, 4.7 to 8.0). Accepted checks missed less than 5% of later errors, as predicted. Under the explicit rule, 3.3% of correct units were flagged, against 4.1% under each of the other rules.

**Flags on correct codes.** Under the base rule, agents flagged 587 of 4,800 codes on which all raters had agreed. A look at 14 of these and other flags on correct units, drawn at random, suggests that some are defensible. An example is a hostile comment about a religious group that all raters had coded as neutral. We therefore call them flags on agreed codes and not errors of the agents. Some flags on counts followed from planted duplicates, since a verifier that finds one also corrects the total.

## G. GenAI Use Appendix

**Tools and versions.** Claude (Anthropic, [model version to be added]) was used through Claude Code in December 2026. The models under study were Claude Haiku 5.5, GPT-6 Luna, Mistral 5 Flash, and Qwen4 35B, accessed through an application programming interface in December 2026.

**Stages.** An AI agent produced the draft of the paper. The author supplied the topic, AI as an academic agent. The agent searched the literature, read policies, designed the studies, wrote the code, ran the models, analyzed the results, and wrote the text. The agent proposed the present research question after the pilot, and the author chose it. The author directed the emphasis on variation across error types, asked for the confirmatory study and named its two tasks, and approved the main studies before they ran.

**Checks by the agent and failures found.** The table lists what the agent checked in its own work and what went wrong.

**Table A7.** Checks done by the agent and errors found

| Task | Check done by the agent | Errors and changes |
|:---|:---|:---|
| Policy review | Opened the pages of publishers and journals where the site allowed it; searched for the others | Most journal pages refused automated access; three rows of Table A4 rest on search extracts |
| Literature search | Compared search summaries with abstracts or bibliographic records | A search summary gave 96% agreement across 69 papers for a reproduction study; the abstract reports 80% across 169, and the paper uses the abstract |
| Studies: design, runs, and scoring | Ran the scoring programs on files with known scores and obtained those scores | One incomplete file passed a validity check (A). Six undetectable errors were first counted as misses (C). The scoring program misread two logs, one planted error changed nothing, and four natural cases were misclassified (E). One threshold turned out to be out of reach (F) |
| Question, method, and contribution | None possible | None recorded |

**Human verification.** [To be completed by the author. ISR asks for the human verification steps: which results, sources, and passages the author checked, how, and with what outcome. State only what was done.]

**Prompting strategy.** All verifiers received the material, the rules, and a request for a check of every unit in a fixed format. Prompts for all studies are in the repository. The closing instruction in Study 3 read:

> You are the verifier. You did not prepare this material. Check every unit against the rules. Do not skip units and do not rely on the material being right. Return only one JSON object: {"checks":[{"unit":"id","evidence":"short quote or value you compared","ok":true or false,"problem":"only if not ok"}]} with one element per unit.

The base rule for the coding task read:

> The code is the emotion that the comment expresses, as defined in the codebook. The quote comes from the comment. If the same comment occurs twice, even with small changes in spelling or punctuation, duplicate_of of the later one names the earlier one. The count table gives, for each code, the number of units with this code, without units marked as duplicates.

The attention rule added: "Pay particular attention to the wording of every quote." The explicit rule added instead: "The quote must match the comment word for word. A changed, added or missing word within the quote is an error, even if the meaning stays the same."

The base rule for the statistical task read:

> Each statement must agree with the code and the output, including the model, the variables, the sample, and the size and direction of the estimates. Numbers in the statements show fewer decimals than the output. A result is significant at the 5% level if the p value is below 0.05. For models with a logarithm as the outcome, 100 times the coefficient is read as an approximate percentage; for the other models, the coefficient is in units of the outcome.

The attention rule added: "Pay particular attention to the wording of statements about relationships and to the last decimal of every number." The explicit rule added instead: "The data are observational. A statement that says or implies that a variable causes a change in the outcome is an error, even if size and direction are right; only the wording of an association is acceptable. A number must be the output value correctly rounded to the decimals shown. A number that was cut off instead of rounded is an error."

## H. Planning a test and an audit

**Audit bound.** Suppose an audit of *n* randomly chosen units finds no error. If the check never misses anything, the upper 95% confidence bound on the error rate *e* is 1 − 0.05^1/*n*^, or roughly 3/*n*. If the check finds an existing error only with probability *d*, the bound becomes

$$e \le \frac{1-0.05^{1/n}}{d}.$$

Small sets should be checked completely, since a paper with 80 references can never support a clean audit at the 1% level.

**Planning value for natural errors.** Natural errors can take forms that were never planted. If a sample contains *m* irregularities and *s* of them have a form that occurs only once, about *u* = *s*/*m* of all irregularities have a form that has not yet been seen (Good 1953). Assuming the worst, that the checker misses all of these, a cautious planning value for detection is

$$d_{\text{real}} \ge (1-u)\,d.$$

This value worked reasonably well for the references of Study 2: three of the four models met it, and the fourth fell short by less than one point. In the coding task of Study 3 it would have been too optimistic, because natural deviations were harder to detect than planted errors of the same form. For interpretive tasks, we recommend treating it as an upper estimate.

**When checking pays.** Let *v* be the cost of checking a unit, *h* the cost for a person to redo it, and *L* the loss when an error is published. Checking pays when the error rate exceeds

$$e^{*} = \frac{v}{d\,(L-h)}.$$

**Safeguards.** Checks that concern the whole set, such as duplicates and totals, are best left to a program where possible. Any revised file should be compared mechanically with the previous one, because in our pilot one revision silently deleted correct work (Appendix A).

**Reference.** Good IJ (1953) The population frequencies of species and the estimation of population parameters. *Biometrika* 40(3–4):237–264.
