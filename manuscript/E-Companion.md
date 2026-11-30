# E-Companion

*E-Companion to "When to Escalate? Reviewer Capacity and the Design of Human Oversight for AI Agents"*

## Appendix A. Proofs

**Notation.** A path is the sequence of errors by type and the completion indicators of the steps. Let $T$ be the first completing step, $S_t = \sum_j w_j N_{j,t}$ the weighted count of errors before step $t$, and $\pi(S) = 1 - e^{-S}$ the probability that the task is derailed at weighted count $S$. For a threshold $c$ on the weighted count, a step $t$ is taken under the firm's rule only if $S_t < c$, and we write $\tau_c = \inf\{t : S_t \ge c\}$. Let $\tau_h$ be the first step in which the agent transfers the task itself (infinite if never). A task is handed to a person by someone if $\min(\tau_c, \tau_h) \le T$ and is completed otherwise.

**Single-type threshold, Equation (A1).** With one error type and no self-transfer the rule of Proposition 1 reads: hand off at the first count $N$ with
$$(1-\theta_w)^N \le \left[1 - \frac{qH - k - c\mu}{qF}\right] e^{\mu\theta_w}. \tag{A1}$$

### Lemma A1 (monotonicity of the policy family)

For a threshold $c$ let $a_c$ be the expected cost of the steps taken (step and error costs), $z_c = E[\pi(S_{T+1})\,\mathbf 1\{T < \min(\tau_c, \tau_h)\}]$ the probability that the task is completed in a derailed state, and $P_c = P(\min(\tau_c, \tau_h) \le T)$ the probability that the task is handed to a person by either party. The expected cost of the policy is
$$a_c + F\,z_c + H\,P_c .$$
Then $a_c$ and $z_c$ are nondecreasing and $P_c$ is nonincreasing in $c$, with $a_0 = z_0 = 0$ and $P_0 = 1$.

*Proof.* On a given path $S_t$ is nondecreasing in $t$, so $\tau_c$ is nondecreasing in $c$ and so is $\min(\tau_c, \tau_h)$. The event $\{T < \min(\tau_c, \tau_h)\}$ therefore grows with $c$ and the payoff $\pi(S_{T+1}) \ge 0$ on it does not depend on $c$, so $z_c$ is nondecreasing. The complementary event shrinks, so $P_c$ is nonincreasing. More steps are taken as $c$ grows, so $a_c$ is nondecreasing. At $c = 0$ the firm hands off before the first step. $\square$

Without self-transfer, $z_{c'} - z_c = E[\pi(S_{T+1})\,\mathbf 1\{\tau_c \le T < \tau_{c'}\}]$ is strictly positive for consecutive integer counts in the single-type case, and likewise $P_c - P_{c'}$, because the event has positive probability when $q \in (0,1)$ and $\mu > 0$. Self-transfer is independent of the completion indicators and does not change these arguments; we checked the strict version without self-transfer numerically and use only the weak version with it.

### Proof of Proposition 1

Consider the state after some steps, with counts $N = (N_1, \dots, N_J)$ and no transfer so far. Stopping now costs $H$. Taking one more step and then stopping costs
$$k + c\sum_j\mu_j + E\Big[s\,H + (1-s)\big(qF\,\pi(N+e) + (1-q)H\big)\Big],$$
where $e = (e_1, \dots, e_J)$ are the errors in the step and $s = 1 - \prod_j (1-\theta_{hj})^{e_j}$ is the probability that the agent transfers the task. Independence of the Poisson counts gives $E[1-s] = \rho$ and
$$E\big[(1-s)\,(1 - \pi(N+e))\big] = \prod_j (1-\theta_{wj})^{N_j}\,\exp\Big(-\sum_j \mu_j\tilde\theta_j\Big),$$
so that $E[(1-s)\pi(N+e)] = \rho - \prod_j (1-\theta_{wj})^{N_j}\exp(-\sum_j\mu_j\tilde\theta_j)$. Substituting, one more step followed by a hand-off is at least as good as handing off now if and only if
$$k + c\sum_j\mu_j + qF\rho - qF\prod_j(1-\theta_{wj})^{N_j}e^{-\sum_j\mu_j\tilde\theta_j} \le qH\rho,$$
which rearranges to $\prod_j (1-\theta_{wj})^{N_j} \ge R$, or $\sum_j w_j N_j \le -\ln R$. The left-hand side of this inequality is nonincreasing as errors accumulate, and a self-transfer ends the task, so once handing off is at least as good as one more step it remains so at all later states. The problem is therefore monotone in the sense of Chow, Robbins, and Siegmund (1971, Theorem 3.5), and the one-step look-ahead rule is optimal. The boundary cases follow from the inequality. With $\theta_{hj} = 0$ and one type, the rule is Equation (A1). $\square$

We also verified the closed form against value iteration on the count vector: it agreed with the optimal stopping decision in 150 random single-type parameter sets and in all 3,025 states of 25 random two-type models.

### Proof of Proposition 2

Every policy $\pi$ has expected cost $A_\pi + H P_\pi$, where $A_\pi$ is the expected cost of the agent's steps and of wrong outputs and $P_\pi$ is the probability that a person takes over; neither depends on $H$. The optimal cost $G(H) = \inf_\pi (A_\pi + H P_\pi)$ is therefore concave and nondecreasing in $H$, with $G(0) = 0$. Let $\bar C$ be the cost of never handing off, so that the best static choice costs $\min\{H, \bar C\}$, and let $V(H) = \min\{H, \bar C\} - G(H)$. For $H \le \bar C$, $V(H) = H - G(H)$ is convex with $V(0) = 0$ and $V \ge 0$, and a convex function that is zero at the origin and nonnegative is nondecreasing. For $H \ge \bar C$, $V(H) = \bar C - G(H)$ is nonincreasing because $G$ is nondecreasing. $\square$

### Proof of Proposition 3

*(a), (b).* By Lemma A1 the cost of threshold $c$ at check quality $d$ and hand-off cost $H$ is $J(c, d, H) = a_c + F(d)\,z_c + H P_c + v(d)$ with $F(d) = F_u - d(F_u - F_d)$. For $d' > d$, $J(c, d', H) - J(c, d, H) = -(d'-d)(F_u - F_d) z_c + v(d') - v(d)$, which is nonincreasing in $c$ because $z_c$ is nondecreasing. For $H' > H$, $J(c, d, H') - J(c, d, H) = (H'-H) P_c$, which is nonincreasing in $c$ because $P_c$ is. Both differences are monotone in $c$ (decreasing differences), so by the monotone comparative statics theorem (Topkis 1978; Milgrom and Shannon 1994) the set of minimizing thresholds is nondecreasing in $d$ and in $H$ in the strong set order. The same argument with the roles reversed, using that $J(c', d, H) - J(c, d, H) = a_{c'} - a_c + F(d)(z_{c'} - z_c) + H(P_{c'} - P_c)$ is nonincreasing in $d$ for $c' > c$ because $F(d)$ falls with $d$, gives that the optimal check quality is nondecreasing in $c$.

*(c).* Let $G(H, F) = \min_c \{a_c + F z_c + H P_c\}$. It is concave and piecewise linear in $F$ with $\partial G/\partial F = z_{c^*(H,F)}$ almost everywhere (envelope theorem), so $V(H; d) = G(H, F_u) - G(H, F(d)) = \int_{F(d)}^{F_u} z_{c^*(H,f)}\,df$. By (b), $c^*(H, f)$ is nondecreasing in $H$ for every $f$ and $z_c$ is nondecreasing in $c$, so the integrand and hence $V$ are nondecreasing in $H$. For $H$ large enough the firm never hands off, $c^* = \infty$ for every $f$ in the range, and $V = (F_u - F(d))\,z_\infty = d\,(F_u - F_d)\,z_\infty$. When hand-offs are so cheap that $c^* = 0$, $z_0 = 0$ and $V = 0$. With $v(d) = \kappa d^2$ the net gain $d(F_u-F_d)z_\infty - \kappa d^2$ is maximized at $d = (F_u - F_d)z_\infty/(2\kappa)$, with value $[(F_u-F_d)z_\infty]^2/(4\kappa)$. $\square$

*(d).* Mark each error with an independent uniform variable and let the agent transfer the task at an error whose mark is below $\theta_h$. A larger $\theta_h$ makes $\tau_h$ weakly earlier on every path, so the event $\{T < \min(\tau_c, \tau_h)\}$ shrinks, and since the payoff $\pi(S_{T+1}) \ge 0$ does not depend on $\theta_h$, $z_c$ is nonincreasing in $\theta_h$; $z_\infty$ is its limit in $c$. $\square$

We checked (a), (b), and (c) numerically in 40 random parameter sets each, with and without self-transfer (half of the sets had $\theta_h = 0$): no violations of the monotonicity of $a_c$, $z_c$, and $P_c$, of the monotonicity of the optimal threshold in $H$ and in $d$ (with costs within $10^{-9}$ treated as tied, since neighbouring large thresholds are reached with probability below $10^{-16}$ and have identical cost up to rounding), of the monotonicity and the plateau of the value of verification, or of the envelope identity.

### Proof of Proposition 4

Let $A(P)$ be the lower convex hull of the points (probability that a task is handed to a person, cost excluding the hand-off cost) of the threshold policies; randomizing over thresholds makes every point of the hull achievable. $A$ is convex and decreasing. The system cost per task is $f(P) = A(P) + hP + \omega P\,W(\Lambda P)$, which is convex because $\lambda W(\lambda)$ is convex (Lemma A2). The decentralized outcome is the point at which each task, taking $\tilde H = h + \omega W(\Lambda P)$ as the price of a hand-off, minimizes $A(P') + P'\tilde H$ over the hull; because the best response is nonincreasing in $\tilde H$ and $\tilde H$ is increasing in $P$, the resulting $P_{\text{dec}}$ is unique.

Suppose $P_{\text{dec}} < P_{\text{sys}}$. Write $A'_\pm$ for the one-sided derivatives. The equilibrium condition at $P_{\text{dec}}$ (which is not the upper corner) gives $-A'_+(P_{\text{dec}}) \le h + \omega W(\Lambda P_{\text{dec}})$. Optimality of $P_{\text{sys}}$ (above the lower corner, since $P_{\text{sys}} > P_{\text{dec}}$) gives $h + \omega M(P_{\text{sys}}) \le -A'_-(P_{\text{sys}})$, where $M(P) = \frac{d}{dP}[P\,W(\Lambda P)] = W + \Lambda P\,W' \ge W$. Convexity of $A$ gives $A'_+(P_{\text{dec}}) \le A'_-(P_{\text{sys}})$. Chaining,
$$h + \omega M(P_{\text{sys}}) \le -A'_-(P_{\text{sys}}) \le -A'_+(P_{\text{dec}}) \le h + \omega W(\Lambda P_{\text{dec}}) < h + \omega W(\Lambda P_{\text{sys}}) \le h + \omega M(P_{\text{sys}}),$$
a contradiction. Hence $P_{\text{dec}} \ge P_{\text{sys}}$. The wedge between the marginal and the average delay cost is $\omega\Lambda P W'$. The two outcomes can coincide at a vertex of the hull, where the subdifferential is an interval, or at a corner. $\square$

### Lemma A2 (convexity of the queueing delay)

In the M/M/1 queue the mean number waiting is $L_q = \rho^2/(1-\rho)$ with $\rho = \lambda/m$, whose second derivative is positive, and the mean wait $W_q = \lambda/(m(m-\lambda))$ increases with $\lambda$. In the M/G/1 queue with Poisson arrivals, $L_q = \lambda^2 E[S^2]/(2(1-\rho))$ is convex and increasing. For the M/M/c queue, convexity of the mean queue size in the traffic intensity is due to Grassmann (1983). Since $L_q(0) = 0$, $W_q = L_q/\lambda$ is nondecreasing. Adding the service time, which is constant, adds a term linear in $\lambda$ to $\lambda W(\lambda)$. In the Allen–Cunneen approximation (Allen 1990; Whitt 1993) the delay is the M/M/c delay multiplied by a constant $(C_a^2 + C_s^2)/2$, so $\lambda W(\lambda)$ is a positive multiple of $L_q$ and remains convex. We checked convexity and the monotonicity of $W_q$ numerically for $c \in \{1, 2, 3, 5, 10, 20, 50\}$ on a grid of 4,001 loads. The Allen–Cunneen formula is an approximation, and convexity for the exact G/G/c queue is not guaranteed. $\square$

## Appendix B. Details of the experiments

*Models and access.* All agents were accessed through OpenRouter at temperature 0.5. The commercial models were run with low reasoning effort, and prompt caching was enabled for Claude Sonnet 5.5. Requests to a given model may be served by several providers. We excluded two providers for the Llama models that rejected histories containing parallel tool calls, and providers of DeepSeek-V3.1 whose tool templates failed. Llama-3.1-8B often returned tool arguments that were not valid JSON, for example two objects concatenated; in both studies we kept the first object and recorded the event instead of ending the run. Failures caused by the provider were retried, and failures caused by the agent's output were kept as outcomes.

*Study 1.* We used $\tau^2$-bench version 2.0 in text mode with its airline and retail task sets, the default language-model agent, and the default user simulator, played by GPT-4.1-mini. Success is the benchmark's environment check, which compares the final database with the database produced by the correct sequence of actions; we did not use language-model judges. The injection intercepts the environment's response to the agent's tool calls. Injected calls are not executed, and the benchmark's evaluation replays them with the same injected response, so that injections cannot change the database. Llama agents were run with three repetitions, and DeepSeek-V3.1 and the commercial models with two because of provider rate limits and cost.

*Study 2.* The 87 bugs come from youtube-dl (38), thefuck (32), tqdm (7), httpie (5), fastapi (3), cookiecutter (1), and tornado (1). For each bug we built the buggy version with its dependencies in a separate environment, added the developer's test files from the fixed version, and recorded the fail-to-pass and pass-to-pass tests by running them before and after applying the developer's patch. Each run starts from a clean copy of the buggy version and is reverted afterwards, and runs on the same bug are serialized across agents. The agent's prompt contains the identifiers of the failing tests and the last lines of their output. Tool outputs are truncated to 4,000 characters, file views to 150 lines, and test runs to 300 seconds.

*Analysis.* Agent errors are tool calls that the real environment rejected. Success estimates use all runs, pair injected and control runs by task and repetition, and use a task-clustered bootstrap with 1,000 resamples (2,000 for the splits of Section 5.3). The split into $\theta_h$ and $\theta_w$ counts a run as a transfer if it contains a call to `transfer_to_human_agents`; the additive and the model-consistent estimators are defined in Section 5.3. The classification of the two calls after the injection point into cross-check, retry, and neither uses the tool names logged for each call; arguments were not logged. The total cost of the 11,352 runs, including pilots, was about US\$330.

*Replication.* The replication package contains the run-level logs and the code of the experiments. The scripts for the splits, the tables, the figures, the numerical checks of the propositions, and the build of this document are in the repository.

| Agent | Total θ | θ_h, additive | θ_w, additive | θ_h, model-consistent | θ_w, model-consistent |
|---|---|---|---|---|---|
| Llama-3.1-70B | +0.12 [-0.03, +0.25] | +0.21 [+0.05, +0.35] | -0.09 [-0.26, +0.06] | +0.17 [+0.08, +0.26] | +0.13 [-0.07, +0.31] |
| DeepSeek-V3.1 | +0.29 [+0.21, +0.37] | +0.16 [+0.08, +0.23] | +0.14 [+0.05, +0.21] | +0.13 [+0.05, +0.20] | +0.26 [+0.17, +0.36] |
| GPT-6.1-terra | +0.01 [-0.06, +0.08] | +0.02 [-0.03, +0.07] | -0.01 [-0.07, +0.04] | +0.03 [+0.00, +0.11] | -0.01 [-0.13, +0.07] |
| Claude Sonnet 5.5 | +0.03 [-0.03, +0.08] | +0.00 [-0.02, +0.03] | +0.02 [-0.03, +0.07] | +0.00 [+0.00, +0.02] | +0.00 [-0.07, +0.07] |

*Table A1. Customer service, transient failure. Same definitions as Table 4.*


## Appendix C. Calibration of costs

The numerical results use the costs in Table C1, expressed in dollars. We checked the following against the source text: the SQM Group white paper ($8.82 per call, 1.4 calls per resolution, $12.35 per resolution, $9.70 for world-class centers), the Bureau of Labor Statistics pages (customer service representatives, $21.53 per hour in May 2025; software developers, a median annual wage of $135,980, with an hourly figure of $64.44 given only for the combined group that includes quality assurance analysts and testers, so our $65.38 is the annual median divided by 2,080 hours), the Optoro executive's statement of 30% (CNBC, June 2025), and the bibliographic records of the preprints. The $128 cost per chargeback is quoted from a Mastercard-sponsored white paper by Javelin Strategy & Research (2026) through a chargeback vendor's article, and its sample is 200 large subscription and e-commerce merchants ($100 million or more in annual revenue). We also checked the EU compensation amounts of Article 7 of Regulation (EC) No 261/2004 in the text as adopted, the *Moffatt* amounts (CA\$650.88, CA\$36.14, and CA\$125, quoted from a Dentons article; a total of CA\$812 and a decision date of February 14, 2024, from a Fox Business report), and the bibliographic data of the Javelin white paper (Apgar 2026). We could not open the text of the *Moffatt* decision, the Gartner pages (the figures of the 2024 abstract are known from a search summary of the abstract), the Mastercard article, the full Javelin white paper (the $128 comes from a chargeback vendor's article), or the ICMI, MetricNet, and Zendesk reports; those figures come from consistent secondary summaries and should be checked against the originals. Values measured in our own experiments come from the run logs in the replication package.

| Quantity | Symbol | Value used (range) | Basis | Reliability |
|---|---|---|---|---|
| Cost of a human-handled contact | $H$, $h$ | $8.82 ($6–13.5) | Average cost per call of $8.82 in the SQM Group first-call-resolution white paper (text checked); Gartner's 2024 median cost per assisted contact of $13.50 and, in a 2019 poll, $8.01 for live channels (known from a summary of the Gartner abstract; the pages were not accessible to us, and the two figures come from different methods); $6–12 in other benchmarks (vendor roll-up) | SQM: industry survey, checked. Gartner: secondary |
| Cost to detect and repair a wrong output | $F$ | $12.35 base ($8.82–44) | Base is the cost for a human to resolve the issue: the SQM cost per call resolution, $8.82 × 1.4 calls per resolution = $12.35 (text checked). A repeat contact is reported at $14–30 against $7–15 for a resolved contact, with no source (Kustomer). Values of $22 and $44 add a repair contact and goodwill or refund | Base: industry survey, checked. $22 and $44: assumptions; the domain sets $F/H$. Taking $H$ as the cost per resolution too ($12.35) would lower every $F/H$ by a factor of 1.4 (see the $H$ = $13.5 row of Table C2) |
| Cost of one agent step | $k$ | $0.004 ($0.0017–0.0067) | Our run logs: mean cost per run divided by mean tool calls (GPT-6.1-terra $0.0124 / 7.4; Claude Sonnet 5.5 $0.054 / 8.1), including the simulated customer | Measured in our experiments |
| Cost of an error | $c$ | $0.004 | Assumed equal to $k$ (one wasted call) | Assumption |
| Completion probability per step | $q$ | 0.12 | One over the mean number of tool calls per run in customer service (7.4–8.8) | Measured |
| Error rate per step | $\mu$ | 0.012 (GPT-6.1-terra), 0.014 (Claude Sonnet 5.5), 0.055 (DeepSeek-V3.1) | Agent-error rate per call in control runs, customer service (Table 3 of the earlier analysis; `inject/results`) | Measured |
| Reviewer service rate | $m$ | 8 per hour (average handle time 7.5 min; 6–10 min) | Voice median attributed to ICMI (via an aggregator); MetricNet 2023 voice 7.0 and chat 9.8 minutes; Zendesk chat 8–12 minutes | Secondary; definitions differ by channel |
| Value of customer waiting time | $\omega$ | $21.53 per hour = $2.69 per service time | Median hourly wage of customer service representatives, May 2025 (BLS), used as the value of a customer's time | Wage: official. Use as value of time: assumption |
| For comparison: cost of an AI resolution | – | $0.41–2.00 | Vendor-reported cost per AI resolution; our own cost per simulated customer-service run is $0.012–0.054 | Vendor; measured |

*Table C1. Costs used in the numerical results.*

The wrong-output cost $F$ and the ratio $F/H$ drive the thresholds. Table C2 shows the threshold for an agent with $\theta_w = 0.12$, $\theta_h = 0.05$, and a Claude Sonnet 5.5-like error rate, for a range of $H$ and $F$. The smallest ratio $F/H$ at which the count rule binds within 10, 5, 3, and 2 errors is 1.4, 2.1, 3.1, and 4.4 at $H = \$8.82$.

| Hand-off cost $H$ | $F$ = $8.82 | $F$ = $12.35 | $F$ = $22 | $F$ = $44 |
|---|---|---|---|---|
| $6 | 9 | 6 | 3 | 2 |
| $8.82 | more than 10 | 10 | 4 | 2 |
| $13.5 | more than 10 | more than 10 | 8 | 3 |

*Table C2. Count at which the firm should hand off, by hand-off cost $H$ (rows) and wrong-output cost $F$ (columns), for $\theta_w = 0.12$ and $\theta_h = 0.05$.*

The cost of a wrong output depends on the domain. Table C3 gives the evidence we found for each domain and the resulting range of $F$ and of the ratio $F/H$ with $H = \$8.82$.

| Domain | Evidence | $F$ (ratio $F/H$) | Reliability |
|---|---|---|---|
| Any customer service | A human resolving the issue: $8.82 per call and $12.35 per resolution (SQM); a repeat contact is reported at $14–30 (Kustomer, no source cited) | $8.82–30 (1.0–3.4) | SQM: industry survey, checked. Repeat-contact cost: vendor, unsourced |
| Retail | Return processing at about 30% of the purchase price (Optoro's chief operating officer, CNBC, June 2025), or $10–20, $20–30, or $15–30 per return (vendor blogs); chargeback fees of $15–50 and an all-in cost of $128 per chargeback ($46 external, $82 internal; Mastercard-sponsored Javelin white paper, Apgar 2026; sample of 200 large e-commerce and subscription merchants) | $29 (repair contact plus $20 return processing) to $157 (plus one chargeback): 3.3–17.8 | 30%: executive statement, checked. Per-return amounts: vendor blogs. Chargeback: quoted from the white paper through a vendor article; large merchants only |
| Airline | *Moffatt v. Air Canada*, 2024 BCCRT 149: CA\$650.88 in damages, CA\$36.14 interest, and CA\$125 fees, CA\$812.02 in all (about US\$600; the exchange rate is approximate), after a chatbot gave wrong fare information. EU261 flat compensation of €250, €400, or €600 by distance for cancellations and denied boarding | $8.82 (repair only) to about $609 (every wrong output a severe case); $39 if one in twenty is severe (assumption): 1–69 | Case: amounts quoted from a law-firm article and a news report (decision text not opened). EU261: Article 7 as adopted, checked. Share of severe cases: assumption |
| Code repair | Developer time to repair the defect; median wage of software developers about $65 per hour (BLS, May 2025, derived from the annual median of $135,980); hours per defect not sourced | Of the same order as the cost of a hand-off, because a developer repairs it (about 1–3) | Wage: official. Hours: assumption |

*Table C3. Evidence on the cost of repairing a wrong output, by domain.*

*Sources.* *Moffatt v. Air Canada*, 2024 BCCRT 149 (decision: https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do, not opened; amounts from https://www.legal500.com/intelligence/canada/technology/airline-ordered-to-compensate-a-bc-man-because-its-chatbot-provided-inaccurate-information and https://www.foxbusiness.com/lifestyle/air-canada-chatbot-gave-customer-wrong-info-airline-pay); Regulation (EC) No 261/2004, Article 7, as adopted (https://www.legislation.gov.uk/eur/2004/261/article/7/made); Javelin Strategy & Research white paper page (https://javelinstrategy.com/node/35291); return processing costs (https://www.nbclosangeles.com/news/business/money-report/retailers-are-rushing-returns-back-to-resale-market-as-trump-tariff-costs-hit-item-economics/3732335; https://www.clickpost.ai/blog/how-much-do-returns-cost-retailers); chargeback costs (https://www.chargebackgurus.com/blog/mastercard-case-for-coordination, quoting the Mastercard-sponsored Javelin white paper; https://www.chargeflow.io/blog/understanding-chargeback-fees-and-costs-a-merchants-guide); Gartner (2024 abstract: https://www.gartner.com/en/documents/5164231; 2019 poll: https://www.gartner.com/en/newsroom/press-releases/2019-09-25-gartner-says-only-9--of-customers-report-solving-thei, a different methodology that should not be mixed with the 2024 median); repeat-contact costs (https://www.kustomer.com/glossary/cost-per-contact/); U.S. Bureau of Labor Statistics, software developers (https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm); SQM Group first-call-resolution white paper (https://survey.sqmgroup.com/pdf/FCRWhitepaper2020.pdf); vendor roll-up of cost-per-resolution benchmarks (https://www.retellai.com/learn/cost-per-resolution-benchmarks-for-ai-and-human-handled-calls); vendor-reported cost per AI resolution (https://fin.ai/learn/ai-customer-service-cost-savings-industry);  handle-time benchmarks as summarized by an aggregator (https://stealthagents.com/research/customer-support-average-handle-time-statistics-2026/); U.S. Bureau of Labor Statistics, Occupational Outlook Handbook, customer service representatives (https://www.bls.gov/ooh/office-and-administrative-support/customer-service-representatives.htm).


## Appendix D. Offline evaluation of the count rule

*Replay.* For each recorded customer-service run we take the sequence of calls. A call is an observed error if the environment rejected it, including the injected calls: a "service unavailable" message in the transient arm and a "not found" message in the misleading arm. The kind of a genuine error is "not found" if its message contains those words and "other" otherwise. A rule hands off when the number of observed errors of the chosen kinds reaches $N$. If the rule triggers at call $i$, the run costs $k\,i + H$, unless the agent had already transferred the task at an earlier call, in which case it costs $k$ times the call of the transfer plus $H$. If the rule does not trigger, the run costs $k$ times its number of calls plus $H$ if the agent transferred, plus $F$ if the run failed without a transfer, and plus nothing if it succeeded. Handing off at the start costs $H$. We use $H$ = $8.82$ and $k$ = $0.004$ (Appendix C).

*Mixture.* Let $C_{\text{control}}$, $C_{\text{transient}}$, and $C_{\text{false}}$ be the costs of a rule on the runs of the control, transient, and misleading arms of the same task and repetition, averaged over repetitions. A deployment in which a share $\pi_b$ of runs meets a false message and a share $\pi_t$ a transient failure has cost $(1-\pi_b-\pi_t)\,C_{\text{control}} + \pi_t\,C_{\text{transient}} + \pi_b\,C_{\text{false}}$. Tasks are the resampling unit of the bootstrap (2,000 resamples). The arm with repeated transient errors is not used.

*Rules.* No rule; hand off at the first observed error of any kind; count by type (every kind except "service unavailable," $N = 1$); the threshold of Proposition 1 with the model-consistent $\theta_w$ of each agent (set to zero if its interval includes zero) and the error rate of the agent, counting all observed errors; and a benchmark that counts only the false messages. We fixed these rules before looking at the results. In an earlier exploratory pass that chose the best of 44 fixed rules in sample, the selected rule gained little out of sample, which is why Table 9 compares fixed rules.

| Agent | $F$ | No rule: cost per run | Hand off at the first error | Count by type (not 503) | Rule of Proposition 1 | Knowing which messages are false |
|---|---|---|---|---|---|---|
| DeepSeek-V3.1 | $12.35 | $5.74 | -1.66 [-2.03, -1.27] | -1.52 [-1.88, -1.15] | +0.00 [+0.00, +0.00] (N = 7) | -0.59 [-0.76, -0.40] |
| DeepSeek-V3.1 | $22 | $8.10 | -0.30 [-0.88, +0.29] | -0.40 [-0.94, +0.14] | +0.00 [-0.10, +0.11] (N = 3) | +0.10 [-0.20, +0.42] |
| DeepSeek-V3.1 | $44 | $13.48 | +2.79 [+1.66, +4.04] | +2.15 [+1.10, +3.29] | +0.86 [+0.35, +1.40] (N = 2) | +1.67 [+1.04, +2.33] |
| GPT-6.1-terra | $12.35 | $5.67 | -0.90 [-1.10, -0.70] | -0.54 [-0.73, -0.38] | no rule | -0.44 [-0.58, -0.31] |
| GPT-6.1-terra | $22 | $6.63 | -0.58 [-0.85, -0.30] | -0.32 [-0.57, -0.08] | no rule | -0.26 [-0.44, -0.07] |
| GPT-6.1-terra | $44 | $8.81 | +0.16 [-0.35, +0.72] | +0.19 [-0.25, +0.69] | no rule | +0.16 [-0.18, +0.53] |
| Claude Sonnet 5.5 | $12.35 | $3.38 | -2.19 [-2.51, -1.91] | -1.67 [-1.98, -1.39] | +0.00 [+0.00, +0.00] (N = 9) | -1.33 [-1.52, -1.13] |
| Claude Sonnet 5.5 | $22 | $4.90 | -1.36 [-1.80, -0.94] | -0.96 [-1.37, -0.57] | +0.01 [-0.03, +0.05] (N = 4) | -0.69 [-0.99, -0.38] |
| Claude Sonnet 5.5 | $44 | $8.36 | +0.53 [-0.25, +1.33] | +0.65 [-0.04, +1.37] | +0.03 [-0.19, +0.24] (N = 2) | +0.76 [+0.15, +1.36] |

*Table D1. As Table 9, with false "not found" messages in 30% of runs and transient failures in another 10%.*

The code is in `sim/policy_eval.py`.
