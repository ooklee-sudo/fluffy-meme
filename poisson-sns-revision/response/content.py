# Response-to-reviewers content. [[...]] marks text the author must still fill in or confirm (shown in yellow).

INTRO_EXTRA = [
    "Summary of major changes. The reviews led us to rebuild the evidence base rather than patch it. "
    "All four studies now run from a single codebase, which grew out of the Study 4 archive submitted with the first version and still reproduces that archive exactly. Every table and figure was regenerated from it, and the full code is included in the supplementary material. "
    "Study 2 is repeated under all three schedulers, with and without rate matching, so that the effect of the timing assumption on the seeding decision is now tested rather than asserted. "
    "The revised manuscript also reports how seed accounts are counted, matches seeding conditions on unique audience as well as on follower links, uses 40 paired replications in every sensitivity configuration, and places all studies on the same network. "
    "New analyses cover the stimulus cap and criticality, the repeatability of the LLM oracle across runs and models, persistent emotional states, and a two-time-scale stimulus. "
    "Finally, the surrogate oracle is written out in full, the clock conventions of Study 4 are stated explicitly, and the claims about the LLM component have been scaled back to match what the experiments show. "
    "Because several results were regenerated, some numbers differ from the first version; where a change matters for the conclusions, we say so in the response below. One new result qualifies the main finding: on a random network without hubs, cascades barely start and the advantage of concentration disappears. We report this as a boundary condition of the result rather than as a footnote.",
]

R = []  # (reviewer, n, concern, response, action)

R.append((1, 1,
 "Improve the reliability evaluation of the LLM oracle in Study 3. Since each of the 1,600 states was rated only once, please evaluate a subset using multiple LLM instances or repeated runs to measure consistency and variation.",
 "This was a real gap. In the first version every state received a single rating, from one of ten rater instances working on separate batches, so there was no way to tell a rater effect from a state effect.",
 "We rated the complete set of 1,600 states five more times with the same model (Claude Sonnet), each time shuffling the states into new batches of 160 so that item order and batch composition changed between runs, and once each with two models from other providers (Gemini Flash and GPT). "
 "Repeatability within the model is high: ICC(2,1) = 0.93 and ICC(2,k) = 0.99, pairwise Spearman correlations between runs are at least 0.92, and the average within-state standard deviation (0.24) is small next to the spread between states (0.96). "
 "Batch context is not negligible, however. Batch membership accounts for about 20% of the within-state variation (permutation p < .002), which suggests that raters anchor on the other items they see. "
 "Across models the ordering of states is similar (Spearman 0.88 to 0.89), but the level is not: mean ratings were 2.66, 2.94 and 3.55, giving ICC(2,1) = 0.74. "
 "To see whether this variation matters for the decision, we reran the seeding comparison with each of the seven rating tables. Across the five Sonnet tables the adopter difference ranged from 141.6 to 183.7 and the t50 difference from 0.83 to 1.05 h; the Gemini and GPT tables gave +164.2 adopters and +1.14 h, and +175.7 adopters and +0.85 h. Under every table concentration produced more adopters, distribution was faster, and all intervals excluded zero. Repeating the rating with the same model thus moved the estimates as much as switching models, and neither changed the decision. "
 "These analyses are reported in Section IV-D, with the oracle comparison in Table VIII and the ratings by state variable in the new Table VII."))

R.append((1, 2,
 "Explain the limitations of using a static lookup table instead of allowing LLM agents to evaluate dynamic and full context information during simulation.",
 "The choice of a lookup table was driven by cost and reproducibility, and the first version did not say what it gives up. "
 "A single 48-hour seeding run requires on the order of 10^4 to 10^5 oracle evaluations, and the revised study uses several thousand runs, so querying a model live would have multiplied the cost by several orders of magnitude. A fixed table also makes runs exactly repeatable, which is what allows replications to be paired across strategies and schedulers. "
 "The price is that the oracle never sees the situation in full. It does not read the text of the content an agent was shown, it has no memory of the agent's past interactions or relationships, and it sees the agent's state only through 1,600 simplified states. In particular, it cannot respond to how a campaign message is worded, which is a question many campaign planners would want a simulator to answer.",
 "We added a paragraph to Section III-D explaining why the table was used, and we list these omissions explicitly in the limitations (Section V-C). "
 "The persistent-emotion experiment described under Reviewer 2, Concern 6 addresses one of them directly. A live oracle that reads message text and agent history is listed as the main direction for future work."))

R.append((1, 3,
 "Clearly document the surrogate oracle's functional form, including the logistic model, parameter definitions, and calculations. Ensure consistency between the main paper, Appendix A, and supplementary code.",
 "The reviewer is right that the surrogate was described only in words, and that its intercept appeared nowhere except in the code.",
 "Section III-D now gives the surrogate as Eq. (3), "
 "I = 5·σ(b0 + bL·L(t) + bV·min(n, 3)/3 + bR·ρ + bN·N + bE·s(e)), "
 "where σ is the logistic function, L(t) a leisure-time weight, n the number of relevant items that reached the agent's feed in the past hour, ρ the relevance of the item that triggered the evaluation, N an indicator for a notification, and s(e) a score for the current emotion. "
 "A new table (Table II) lists every term and its value: b0 = −2.87; bL = 1.6, with L(t) = 0.2, 0.5, 0.6 and 1.0 for night, morning, afternoon and evening; bV = 0.9; bR = 1.4; bN = 1.1; bE = 0.8, with s(e) = 0.9, 0.6, 0.8 and 0 for excited, angry, happy and indifferent. "
 "The table also notes that relevance enters twice, once through the rating and once as the factor r in Eq. (2), and explains how b0 was calibrated (a 24-hour, 800-agent run producing about 14,830 events, likes included). The simplified version used in Study 3 is defined in the same place. "
 "All studies now use these values, the code reads them from a single module cited in Appendix A, and we checked that the paper, the appendix and the code agree."))

R.append((1, 4,
 "Clarify the results in Table V. Some 95% confidence intervals include zero. Please distinguish between directional trends and statistically supported differences when discussing these results.",
 "We take the point. In the first version three configurations had intervals that included zero, and the text did not separate them clearly from the others.",
 "The sensitivity analysis was rerun with 40 paired replications per configuration instead of 15, using the same seeds as the base case, so the base-case row of the sensitivity table (formerly Table V, now Table IX) is now identical to the main seeding result (now Table IV). "
 "Because nine configurations are compared, p-values are Holm-adjusted and the intervals are simultaneous 95% intervals. Each configuration is labeled either 'supported', when the interval excludes zero, or 'directional', when the estimate has the same sign but the interval includes zero. Median paired differences are reported next to the means because the outcome has a long right tail. "
 "With the larger sample, eight of the nine alternative configurations are supported for both the adopter and the t50 difference, with concentration gaining between 101 and 193 adopters and distribution faster by 0.80 to 1.54 h. The exception is the random network, in which cascades barely start (about 12 adopters, branching ratio about 0.82) and neither difference is distinguishable from zero (adopters −2.6, simultaneous 95% CI [−10.2, 4.2]). We report this openly: the advantage of concentration depends on a heavy-tailed follower distribution. Section IV-E discusses the groups separately, and the abstract, the decision guide (now Table XIII) and the conclusion state this condition."))

R.append((1, 5,
 "Explain the sensitivity of the model to the artificial maximum intensity parameter Smax. Since the system operates close to criticality, discuss how small parameter changes may affect event volume and seeding outcomes.",
 "This question goes to the core of how the results should be read. For a branching process with mean offspring η, the expected number of events descending from one initial event is 1/(1 − η), and the variance of cascade size grows roughly as η/(1 − η)^3. "
 "The fitted branching ratios in the base case are 0.98 for concentrated and 0.96 for distributed seeding. In this range, a change of 0.03 in η, from 0.95 to 0.98, raises the expected cascade size from 20 to 50 events and its variance by a factor of about 16. "
 "S_max, κ and p_view affect outcomes mainly through η, which is why the magnitudes in the sensitivity analysis move a good deal while the signs are stable.",
 "We added this argument to Section III-E and a joint sensitivity analysis to Section IV-E (new Fig. 4). The analysis covers a grid of S_max ∈ {1.5, 2, 2.5, 3, 4, 5} and κ ∈ {0.10, 0.12, 0.16, 0.20, 0.25}, with ten paired replications per cell. "
 "For each cell we report event volume, the number of runs that exceeded the event limit, and the concentrated-minus-distributed difference in adopters and in t50. With the cap in place the process remained finite in all 30 cells: event volume rose from about 58,000 to about 125,000 events per run, and no run approached the event limit. In every cell concentration produced more adopters on average (by 89 to 236; positive in at least nine of ten pairs) and distribution reached t50 sooner (by 0.74 to 1.34 h). The size of the adopter difference followed no simple pattern; it tended to grow with κ and was largest at intermediate caps. "
 "The discussion now states plainly that effect sizes depend on how close the simulated system is to criticality and should not be read as estimates for a real platform."))

R.append((1, 6,
 "Improve the validation of time related behavior in Studies 1 and 4. Clearly explain the differences between the simulation's single local clock, Bluesky data in UTC, and Stack Exchange data converted to US Eastern time. Avoid making broad claims about diurnal patterns without sufficient validation.",
 "The three sources do run on different clocks, and this limits what Study 4 can show. All simulated agents share one local clock. The Bluesky records are in UTC, but the users are spread over many time zones, so the observed profile is both flattened and shifted. "
 "The Stack Exchange records were converted to US Eastern time on the assumption that most users of these sites are in North America, which is only roughly true. "
 "As a result, the data can test whether a 24-hour modulation exists and how strong it is, but not its phase or shape.",
 "We added a paragraph to the Study 4 section (now Section IV-G) and state in the public-data table (now Table XI) the clock of each source and what it can be used to test. The conclusions of Study 4 are now limited to phase-free measures. "
 "We removed or qualified every sentence that implied the evening peak or the shape of the simulated profile had been validated, including in the abstract, Sections IV-B, IV-G and V-A, and the conclusion. The phase-free comparison shows that the simulated daily modulation has about the right strength (amplitude 0.63 against 0.31 to 0.58) but is too deep (busiest-to-quietest ratio 6.1 against 2.7 to 3.8), and the aligned correlations with the question-and-answer sites are weak or negative, so the evening phase we assumed is not supported; Section IV-G says so."
 ""))

R.append((1, 7,
 "Explain why the model produces slower reply delays than Bluesky data. Discuss whether multiple time scales or state dependent decay mechanisms could better represent rapid replies and longer response patterns.",
 "In the model, a reply can only occur at an agent's next event. After an exposure, the waiting time to that event depends on the agent's baseline rate (between about 0.1 and 0.7 events per hour) plus a stimulus capped at S_max, so it is typically on the order of an hour. "
 "On Bluesky many replies come within minutes from users who are already active in a session, and the model has no notion of being online. "
 "The rate-matched baselines (Reviewer 2, Concern 2) confirm that the delay scale comes from the intensity rather than from the scheduler: under rate matching the median delay was 1.91 h for HPP and 1.84 h for polling, against 1.59 h for IPP, so equalizing volume does not bring the baselines anywhere near the Bluesky scale either.",
 "Section IV-G now includes this explanation. We also tested a two-time-scale stimulus in which half of each stimulus decays with a time constant of five minutes and the rest with the original one hour, with a separate cap on the fast component. "
 "With this kernel (Section IV-F) the median reply delay fell from 1.59 h to 0.96 h and the share of replies within five minutes rose from 3.7% to 7.2%, compared with 0.22 h and 37.1% on Bluesky; the KS distance to the Bluesky delays fell from 0.41 to 0.34. "
 "In the seeding comparison both signs were preserved, but the adopter difference shrank to +91.4 (95% CI [71.7, 119.6]) and the t50 difference to +0.24 h ([0.11, 0.37]). The speed advantage of distribution thus depends on the delay scale, which the revised discussion and decision guide now state. We present this extension as a direction for calibration rather than as a fitted model."))

R.append((1, 8,
 "Review Tables II, IV, V, and VII, along with all figures and mathematical expressions. Correct alignment, notation, labels, and formatting issues to improve readability and ensure consistency throughout the paper.",
 "Thank you; we went through every table, figure and equation.",
 "The former Tables II, IV, V and VII (now Tables III, VIII, IX and XIII) were rebuilt with shorter headers and wider columns so that no number or sign breaks across a line (for example −0.25 in the former Table II and '+157 (<.001)' in the former Table IV), and a proper minus sign is used throughout. "
 "We deleted two stray equation fragments in the Study 4 section, set Eq. (2) on a single line, and applied IEEE conventions: single-letter variables in italics, multi-letter subscripts such as S_max and p_view upright, and a space between numbers and units. "
 "The text in Fig. 1 was enlarged, axis labels and legends were made consistent across the figures, and a mislabeled table description (Table VII had been described as 'Scheduler comparison') was corrected. All figures were regenerated from the consolidated code."))

R.append((2, 1,
 "Section II-A states that the study examines 'whether the timing assumption changes the decision it recommends,' yet Study 2 evaluates seeding exclusively under the IPP scheduler. Without running the seeding comparison under HPP and fixed-period polling, the central claim that endogenous timing alters managerial decisions remains untested.",
 "The reviewer is correct. The first version showed that the IPP scheduler reproduces temporal regularities better and what it recommends, but never ran the seeding comparison under the alternative schedulers, so the claim in Section II-A was not supported.",
 "We added this comparison as part of Study 2 (Section IV-C and Table IV). The concentrated, distributed and random-three conditions were run under HPP and polling, each at the persona base rates and rate-matched to IPP (see Concern 2), on the same 40 networks and seeds as the IPP runs. "
 "Concentration produced more adopters under every scheduler, so the ranking on scale does not depend on the timing assumption. The size of the trade-off does. Under IPP the concentrated condition gained 155.8 adopters (95% CI [126.7, 209.1]) and reached half of its eventual adopters 1.00 h later ([0.78, 1.28]). "
 "Under HPP and polling at base rates the predicted gain was more than twice as large (+360.2 and +376.8 adopters) and the predicted delay about four times as long (+3.96 and +3.93 h). With rate matching the gaps narrowed (HPP: +125.2 adopters and +1.18 h; polling: +195.1 adopters and +2.13 h), but they did not converge on the IPP values. "
 "A decision maker who cares about speed would therefore receive a materially different estimate of what concentration costs, depending on how timing is modeled. "
 "We rewrote the claim in Section II-A and the contributions to say exactly this: in our setting the timing assumption does not reverse the scale ranking, but it changes the estimated speed penalty several-fold."))

R.append((2, 2,
 "Table VI shows IPP generates ~34,000 posting events per 72-hour run against only ~15,000 for HPP and polling, because the baselines fire solely at λ_i^0 without additive stimuli. A 2.27× higher mean firing rate mechanically shortens waiting times; baselines must be rate-matched to IPP's realized event volume to isolate the effect of endogenous reactivity on reply delays.",
 "We agree, and the code confirms the reviewer's reading: in the first version HPP and polling never received stimuli and fired at the persona base rates, producing about 15,000 posting events per run against about 34,000 for IPP. Without matching, the shorter delays under IPP cannot be attributed to reactivity.",
 "Studies 1, 2 and 4 now include rate-matched baselines. In rate-matched HPP, each agent fires at a constant rate equal to its own realized IPP rate in a run with the same seed (in Study 2, the run without a campaign). Rate-matched polling uses the corresponding period with a random phase. "
 "We also added two ablations of the IPP: one with the circadian baseline and no stimuli, and one with stimuli and a flat baseline. Together these separate the effects of volume, of the daily cycle and of reactivity. "
 "On the main network, rate matching raised the baselines to about 60,000 posting events per run, the same as the IPP. Their median reply delay fell from 3.47 to 1.91 h (HPP) and from 3.24 to 1.84 h (polling), against 1.59 h for IPP, and the KS distance to the reference delay distribution was 0.37 and 0.36 against 0.32 for IPP. Measured on the median, about 80% of the original delay advantage of the IPP therefore reflects volume, and only the remainder reactivity. The daily cycle is a different matter: rate-matched baselines still have no daily structure (correlation with the reference 0.21 and 0.00, against 0.94), and the ablations show that the cycle comes from the circadian baseline, while the stimuli shorten delays (median 3.14 h without them). "
 "Section IV-B (Table III) now credits the scheduler only with the part of the difference that survives rate matching."))

R.append((2, 3,
 "Distributed seeding initializes ~479 ordinary accounts (~24% of the N=2,000 network) versus 3 accounts in concentrated seeding. Clarify whether seed accounts are excluded from adoption counts ... or permitted to cross-adopt ... and account for audience overlap when equating follower-link sums.",
 "The first version did not state the accounting rule. In the revised code it is explicit: a seed's own campaign post is never counted as an adoption, seed accounts are excluded from the adopter count, and when a seed later reshares campaign content this is recorded separately. "
 "As the reviewer notes, this shrinks the pool of possible adopters by roughly 30% in the distributed condition (about 615 seeds in the regenerated runs, drawn from accounts outside the top 1% by follower count) and by three accounts in the concentrated condition. "
 "Summing follower links also ignores overlap between the seeds' audiences.",
 "Section IV-C now states the rule, and a new table reports the number of seeds, their follower links, their unique audience (the number of distinct followers), non-seed adopters, the adoption rate among non-seeds, and the number of seeds that reshared. "
 "Adjusting for the smaller pool does not explain the gap: the adoption rate among non-seeds was 12.9% under concentration and 7.4% under distribution. "
 "Overlap turned out to matter little. The three influencers reached 919 distinct followers through 1,082 links and the distributed seeds 896 through 1,086. "
 "We added a second matching rule under which distributed seeds are added until their unique audience equals that of the influencers (641 seeds on average). Under this rule the concentrated condition still gained 152.7 adopters (95% CI [123.4, 204.7]) and was 0.99 h slower to t50, essentially the same as under link matching."))

R.append((2, 4,
 "Truncating the base case from 40 replications (Table III) to 15 replications (Table V) drops the mean adopter advantage from +156.6 to +85 due to heavy right-tail variance (SD = 193), showing that 15 replications per configuration is underpowered. Moreover, validating the scheduler on N=800, m=5 while testing seeding on N=2,000, m=3 breaks topological parity in a system operating near criticality (η̂ ≈ 0.95–0.98).",
 "We accept both points. The two base-case intervals did overlap ([101.5, 221.1] and [29, 137]), so the drop is consistent with sampling variation in a heavy-tailed outcome, but that is precisely why 15 replications were too few. "
 "On parity, a system near criticality is sensitive to topology, so validating on one network and testing on another cannot be defended.",
 "Every sensitivity configuration now uses 40 paired replications, and the base case uses the same seeds as the main seeding analysis (now Table IV). With the observed standard deviation of paired differences (126 adopters), 40 pairs detect a mean difference of about 56 adopters with 80% power, compared with about 91 for 15 pairs; Section IV-E reports this. "
 "Median differences and BCa bootstrap intervals are given alongside the means. "
 "All studies now use the same network, N = 2,000 with m = 3. Studies 1 and 4 were rerun on it, the original N = 800, m = 5 network is kept as a robustness check in both the timing and the seeding analyses, and the estimated branching ratio is reported for every configuration. On the main network, Study 1 gives a profile correlation of 0.94 with the reference (total variation 0.13) and a delay KS distance of 0.32 for the IPP; the 800-agent network gives 0.93, 0.15 and 0.28. Both are in Table III and the robustness results in the supplementary RESULTS file."))

R.append((2, 5,
 "Re-implementing Study 1 for Study 4 with a calibrated intercept (b0 = −2.87) yields an IPP hourly variance-to-mean ratio of 350.5 (study1_real_validation.json) versus 79.8 reported in Table II — a >4× discrepancy in burstiness. In addition ... the submitted archive covers only Study 4 and omits Studies 2–3 code, Hawkes MLE fitting scripts and the 1,600-state LLM rating table.",
 "We are grateful to the reviewer for examining the archive this closely, and we accept both points. "
 "Table II came from the original implementation, while the archived Study 4 code was written separately from the specification. The scripts behind Tables II to V were not kept in a form that could be released, and the archive did not contain what our availability statement promised. "
 "In tracing the discrepancy we also found a problem with the measure itself. We reran the archive and obtained 350.5 exactly, but this value is computed after folding each 72-hour run into 24 hour-of-day bins, so that every bin sums three days. "
 "On the same runs the ratio is 124.9 when computed over the 72 consecutive hourly counts, and 8.1 once each run's mean daily profile is removed (0.7 for HPP and 0.4 for polling). Most of what we had described as clustering was therefore the daily cycle itself, on which the schedulers differ by construction. "
 "Given this, and the fact that the numbers came from two implementations, the original figure cannot be interpreted.",
 "We consolidated all studies into one codebase. It started from the archived Study 4 code, which it still reproduces bit for bit, and every table and figure was regenerated from it with fixed seeds. The wording about an implementation 'from the specification' has been removed (Sections IV-A and IV-G of the revision). "
 "Section IV-B now defines burstiness as the variance-to-mean ratio of consecutive hourly counts after the run's mean daily profile is removed, reports the raw hourly ratio beside it, and computes both with the same code for Studies 1 and 4 (now Tables III and XI). On the main network the detrended ratio is 5.6 for IPP against 0.6 and 0.3 for HPP and polling. The paper no longer describes the IPP output as strongly clustered. "
 "Because the LLM rating table was not kept either, it was regenerated as described under Reviewer 1, Concern 1. "
 "The supplementary archive now contains the code for all four studies and the new analyses, the Hawkes fitting routine, all seven rating tables together with the raw model responses and batch assignments, the configuration, and a single script (make_all.sh) that reproduces every table and figure. The Data and Code Availability statement lists these contents."))

R.append((2, 6,
 "Only Study 3 involves an LLM and solely as an offline, single-pass static lookup table (ρ = 0.89 with the rule-based surrogate, no inter-rater reliability check and no behavioral gain). Additionally, sampling agent emotions i.i.d. at every oracle call (Table IX) eliminates temporal state persistence; either moderate the 'LLM-agent' framing or demonstrate a scenario where situated LLM reasoning and persistent state materially alter dynamics.",
 "We agree that the first version claimed more for the LLM than the experiments supported. What the paper contributes is the separation of motivation, judged by an oracle, from timing, generated by a point process. In the reported experiments the LLM only filled a fixed rating table, and it did not improve the behavioral fit over the surrogate. "
 "The regenerated tables also change one number the reviewer cites: their rank correlation with the surrogate is between 0.51 and 0.62 rather than 0.89, mainly because the LLM separates personas sharply (mean rating 1.40 for lurkers and 3.43 for news junkies) while the surrogate ignores persona.",
 "We revised the framing, beginning with the title, which now reads “Event-Driven Agent Simulation with an LLM Intensity Oracle for Pre-Testing Social Media Seeding Strategies”. The abstract, introduction and contributions describe the LLM as an intensity oracle that can be plugged into the simulator, not as a situated agent. "
 "Section IV-D now states that the LLM tables did not change the decision and did not improve fit, and presents this as a robustness check rather than an improvement. The reliability analysis is described under Reviewer 1, Concern 1. "
 "To address persistence, we replaced the i.i.d. emotions with a Markov process in which an agent keeps its current emotion with probability 0.8 or 0.95 per hour. The results are in Section IV-F and Table X. Persistence did not change the decision: with persistence 0.8 the gain from concentration rose to +201.2 adopters and the delay to +1.31 h, and with persistence 0.95 they were +142.6 adopters and +0.73 h, close to the base case. In Study 1, persistent emotions left the daily profile and reply delays practically unchanged. In this design, then, persistent state does not materially alter the dynamics, and we say so rather than claim otherwise; a live oracle with memory and message content remains future work."))

R.append((2, 7,
 "Correct the Fig. 2 caption mismatch ('three 72-hour runs' vs. five replications in Section IV-A/Table II).",
 "Thank you for spotting this.",
 "Fig. 2 was regenerated from all five replications of the consolidated Study 1, and the caption now reads 'mean of five 72-h runs', consistent with Section IV-A and Table III."))

R.append((2, 8,
 "(Additional question 4) The cited 2023–2024 arXiv preprints ([7]–[9]) should be updated to their peer-reviewed publication details where applicable.",
 "We checked each preprint for a peer-reviewed version.",
 "We searched arXiv, Crossref, DBLP and the ACM Digital Library for a peer-reviewed version of each. As of resubmission (December 2026), none has appeared. [7] (Gao et al.) was revised on arXiv in June 2025 and is listed on SSRN as under review; we now cite the latest arXiv version (arXiv:2307.14984v3, 2025). [8] (Törnberg et al.) is still the October 2023 preprint and is cited as such. [9] (Zhang et al.) is formatted for WWW 2025, but we could not find it in the conference proceedings or in Crossref, so we cite the arXiv version rather than a venue we cannot confirm. A related paper by the same group, on the SAGraph dataset, appeared at SIGIR 2025, but it reports a dataset rather than the simulation method we cite, so we did not substitute it. We also checked all references for IEEE style and citation order."))

R.append((3, 1,
 "What is the full form of SNS?",
 "SNS stands for social networking service.",
 "The abbreviation is now defined at its first use in the abstract ('Poisson-SNS, a social networking service (SNS) simulator') and again at its first use in Section I."))

R.append((3, 2,
 "Tables IV and V are not referred to in the main body of the text. There may be other tables also without direct reference.",
 "Thank you. Tables III, IV and V were indeed not cited in the text.",
 "They (now Tables IV, VIII and IX) are cited in Sections IV-C, IV-D and IV-E, before each table appears. We checked that every table and figure is cited in numerical order."))

R.append((3, 3,
 "On page 8, column 2, the authors discuss numerical results without tabulating them for context.",
 "That paragraph listed the mean LLM ratings by persona, feed volume, relevance, notification, time of day and emotion as a string of numbers, which is hard to follow.",
 "These figures now appear in a new table (Table VII) that gives, for each level of each state variable, the number of states, the mean and standard deviation of the LLM rating, and the mean surrogate rating for comparison. The paragraph has been shortened to summarize the main patterns and refer to the table."))

R.append((3, 4,
 "On page 9, column 2, 'Their timestamps were converted to US Eastern time, which is an assumption about where most of their users are.κS max p view', incomplete statement.",
 "The trailing symbols were a leftover equation object from editing, and the sentence itself was unclear. A similar fragment appeared before the r* values later in the same section.",
 "Both fragments have been deleted, and the sentence now reads: 'We converted the Stack Exchange timestamps to US Eastern time, assuming that most users of these sites are in North America, which is only roughly true.' The new paragraph on clock conventions (Reviewer 1, Concern 6) explains what this assumption implies."))

R.append((3, 5,
 "Tabulate the statistics for Figure 3 in a tabular form.",
 "We agree that the distributions in Fig. 3 should be available as numbers too.",
 "A new table (Table VI) reports the mean, standard deviation, median, interquartile range, minimum and maximum of adopters within 48 hours, t10 and t50 for each seeding condition. "
 "Under concentration, adopters ranged from 141 to 810 (median 207.5), and under distribution from 68 to 146 (median 101.5). None of the concentrated replications fell below the distributed mean."))

R.append((3, 6,
 "Why are different numbers of agents used for the studies? For study 1, 800 agents are deployed; for studies 2 and 3, 2000 agents are deployed.",
 "Reviewer 2 raised the same point (Concern 4). Study 1 was designed first, as a test of the scheduler over 72 hours, and used a smaller network. The larger network was introduced for the seeding studies so that the distributed condition could draw several hundred ordinary seeds. "
 "We agree that the difference made the studies harder to compare, especially for a system close to criticality.",
 "All studies now use the same network (N = 2,000, m = 3), and the original Study 1 network (N = 800, m = 5) is kept as a robustness check, with the estimated branching ratio reported for each. Section IV-A explains the choice of network size."))
