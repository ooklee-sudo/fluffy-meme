---
title: "When to Escalate? Reviewer Capacity and the Design of Human Oversight for AI Agents"
---

## Abstract

Firms increasingly let AI agents carry out multistep tasks while keeping a limited pool of human reviewers ready to take over. Work reaches those reviewers from two directions: from the firm, through a rule such as "hand off after a set number of errors," and from the agent itself, which can transfer a task to a person. We ask how these two sources should be combined with output verification and with reviewer capacity. In our model an error may lead to a wrong output, which is costly to repair, or to a transfer by the agent, which adds to the reviewers' load. The firm's best rule counts each type of error by how likely it is to produce a wrong output. Verification and escalation substitute for one another, and verification is worth most when reviewers are hardest to reach. A rule calibrated to the observed average wait hands off too often. We test the model with 80,036 public agent trajectories and with randomized fault-injection experiments involving five agents (11,352 runs). Transient failures did not affect the two commercial models. A misleading tool message raised GPT-6.1-terra's transfer rate from 0.40 to 0.74, mostly in retail tasks, without increasing wrong outcomes, whereas it pushed Claude Sonnet 5.5 toward wrong outputs in retail (about 0.15 to 0.18 per message). We detect no such effect in the 50 airline tasks. Replaying the recorded runs under counting rules shows that the threshold prescribed by the model avoids the losses of naive rules, but that the gains are modest, because for the stronger agents most wrong outputs are not preceded by any observed error. What an error leads to matters more than how many errors occur, and the accuracy of an agent's tools bears on how many reviewers a firm needs.

**Keywords:** AI agents; human oversight; escalation; reviewer capacity; optimal stopping; randomized experiment

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1. Introduction

Suppose a customer asks a retailer's AI agent to return an item. The agent looks up the order, and the order system replies: *order not found*. The agent now has three options. It can accept the reply and tell the customer that no such order exists; it can look again by another route; or it can hand the case to a person. In our experiments one commercial model, GPT-6.1-terra, took the third option far more often when the "not found" message was false. It transferred the case in 73% of retail runs, against 32% when nothing was wrong, and every such transfer joins a queue of cases waiting for a reviewer.

This paper is about the decision behind that queue. When should a task be taken back from an AI agent, who should make that call, and how many people does the answer require?

One response is that firms should retrain or redesign their agents so that they make fewer errors. They should, but this does not remove the problem. Agents are often bought rather than built, the tools they call are run by systems that the firm does not control, and even a very reliable agent will now and then receive a wrong answer from a database or an interface. What the firm does control is the rest of the system: when it steps in, whether it checks results, and how many reviewers it employs. These choices interact, and a firm that tunes one while ignoring the others will misjudge its costs.

We model a firm that sends tasks to an AI agent. At each step the agent may make errors, the task may be completed, and the firm may hand the task to a human reviewer. Because the data tell the two apart, we give an error two possible consequences. It may *derail* the task, so that the task ends with a wrong output that is costly to detect and repair. Or it may lead the agent to *transfer* the task to a person on its own, which costs a reviewer's time. Reviewers are scarce, and tasks that reach them have to wait. The firm chooses its hand-off rule and decides whether to pay for a check on finished outputs; in an extension it also chooses how many reviewers to employ.

The model has three main implications. First, the firm should count errors by what they cause. The best rule hands off when a weighted count of errors reaches a threshold, and each error type is weighted by the probability that it leads to a wrong output. A type that never does should not be counted at all, however often it occurs. The agent's own transfers barely move this threshold, but they change the load on reviewers a great deal and reduce the value of checking outputs. Second, verification and escalation are substitutes. Better verification raises the number of errors the firm should tolerate, and it is worth most when people are hardest to reach; monitoring, by contrast, is worth most for tasks at the margin of delegation, where handing off costs about as much as letting the agent finish. Third, a firm that decides whether to escalate by looking at the average wait it observes will hand off too often, because each new case also delays the cases behind it. This is the classical congestion externality applied to hand-off rules, and we treat it as a supporting result.

For the evidence we use two sources. A public corpus of 80,036 trajectories of an open-source software-engineering agent shows strong clustering of errors, most of which disappears once tasks are allowed to differ in difficulty. We then ran two randomized fault-injection experiments, one in customer service and one in code repair, with five agents and 11,352 runs. At a random point of each run we inserted either a transient failure or a misleading "not found" message. Transient failures did not change the success of the two commercial models, but a misleading message did. It raised GPT-6.1-terra's transfer rate from 0.40 to 0.74 across customer-service tasks (from 0.32 to 0.73 in retail, where the effect is concentrated, and from 0.58 to 0.75 in airline) and lowered its success rate from 0.77 to 0.46. The additional failures were almost all transfers, not wrong outputs. Claude Sonnet 5.5 behaved differently. It rarely transferred more, but it sometimes finished with a wrong output: we estimate that a misleading message leads to one with probability about 0.12 across customer service and 0.15 to 0.18 in retail. We detect none in the 50 airline tasks, which are too few to rule it out. For DeepSeek-V3.1 the split between the two channels depends on how they are separated. In code repair, where the agent can run tests, the effects were smaller. Finally, we replay the recorded runs under counting rules, as a firm that cannot tell false messages from genuine ones would apply them. The threshold prescribed by the model avoids the losses that naive rules incur, but the gains are modest and limited by coverage: for the two commercial agents, more than 90% of the wrong outputs are not preceded by any observed error.

We make three contributions. First, existing capacity models of oversight take the demand for review as given, either as a function of an exogenous risk score (Wang and Rachev 2026) or of exogenous reviewer error rates (Lin and Zhang 2026). Our fault-injection results suggest that, for a multistep agent, the volume of escalations depends on the accuracy of its tools: a misleading message raised one agent's transfer rate from 0.40 to 0.74 (from 0.32 to 0.73 in retail). This is evidence from one agent, mainly in one domain, and we do not claim that it holds in general. Second, work on human–AI delegation has mostly asked whether to delegate. We ask when, and by whom, a delegation should be reversed once the agent acts over many steps. Operations research already studies capacity-dependent deferral from classifiers and screening judges (Lykouris and Weng 2024; Wang and Rachev 2026; Lin and Zhang 2026); we add the error structure of multistep agents and evidence on what agents do after an error. Third, the results bear on practice. Because the quality of tool outputs drives escalation volume, data governance and staffing turn out to be one decision. A small injection experiment, together with a replay of recorded runs, gives a way to test a rule before it is deployed, and it shows that the gain from counting errors can be small when most wrong outputs are silent. A common shortcut, setting escalation thresholds from the observed queue, escalates too much.

A word on how our reading of the data changed. We first treated the whole fall in success after a misleading message as wrong outputs. The transcripts show that for two of the three agents most of it is the agent's own transfer. We therefore report both channels and show where the conclusions depend on how they are separated (Section 5).

The paper is organized as follows. Section 2 reviews related work, Section 3 presents the model, and Section 4 derives the results on thresholds, verification, and reviewer capacity. Section 5 reports the observational and experimental evidence and separates the two channels. Section 6 discusses implications and limitations, and Section 7 concludes. Proofs and details of the experiments are in the appendices.

## 2. Related Literature

Research on information systems has long asked how work is divided between people and technology. Baird and Maruping (2021) treat delegation to agentic artifacts as an ongoing allocation of rights and responsibilities, Berente et al. (2021) describe the management of AI as a balance between autonomy, learning, and inscrutability, and Fügener et al. (2022) show that people delegate poorly to AI. These papers ask whether to delegate. We ask when, and by whom, a delegation should be reversed once an agent acts over many steps.

The closest work in operations and machine learning studies when to send cases to scarce human reviewers. Lykouris and Weng (2024) consider an AI that classifies items and sends uncertain ones to a congested human queue, where feedback arrives late because of the congestion and is selectively sampled, and they give a near-optimal online-learning algorithm. Their admission rule sends an item to review when the loss that review avoids exceeds the congestion externality that the admission imposes on later items, which they estimate by the number of waiting items of the same type. This is the planner's marginal-cost logic that our Proposition 4 contrasts with a rule based on the average wait; in the parts we read, they do not compare the two. Their object is a classifier acting on independent items of known types, with a reviewer who observes the true cost.

Wang and Rachev (2026) model a controller that decides, for each arriving task with a risk score, whether to automate it or to escalate it to a finite-capacity human queue, while the reliability of the automation drifts as a Markov chain. They prove that the optimal rule is a threshold on the risk score that rises with the backlog ("congestion shedding"), falls under drift ("safety buffering"), and is driven by a shadow price of capacity, and they identify a capacity phase transition. Their introduction states the congestion externality and the planner's shadow price explicitly. This overlaps with our capacity analysis, and we do not present that part as new. Their decisions are made one task at a time on an exogenous risk score; they do not model errors that accumulate within a run, errors with different consequences, transfers initiated by the agent, or verification, and their numerical study is synthetic.

Lin and Zhang (2026) study agents that draft pull requests, a mandatory human approval, and an optional AI reviewer that filters first but whose false rejections send good work back for another agent run. In a queueing network with rework, the optimal share of work sent to review passes through four phases as maintainer capacity grows. Reviewer error rates are exogenous inputs calibrated on a coding benchmark. Their reviewer screens finished outputs, and nothing happens inside the run. Their finding that the value of oversight is non-monotone in staffing is close to ours, and we present ours as supporting evidence. Turan (2026) studies approval gates for agent actions, with a risk-score threshold and a simulated reviewer whose reliability falls once the number of reviews passes a capacity; using 125 hand-labeled actions, the paper finds that safety peaks at an intermediate escalation rate. The author states that none of the mechanisms is new and that the results are simulations, not a human study. Alves et al. (2024) add workload constraints to cost-sensitive learning to defer: instances are assigned to a team of experts by constraint programming under capacity limits, and the method is tested on fraud detection with synthetic analysts.

On the queueing side, Naor (1969) showed that joining decisions made against the observed queue exceed the social optimum. Our result on hand-off rules applies this externality; it is an application and not a new principle. For the convexity of the mean queue size in the M/M/c queue we rely on Grassmann (1983), and Lee and Cohen (1983) treat related performance measures.

The decision to take a task back is also a stopping problem (Wald 1947; Shiryaev 1963). We use the monotone case of Chow, Robbins, and Siegmund (1971) to obtain a closed-form threshold. Which signal to monitor is a question of informativeness (Blackwell 1953; Holmström 1979), and our distinction between monitoring a process and verifying its output follows the control-portfolio view of Kirsch (1997).

Finally, benchmarks such as SWE-agent (Yang et al. 2024) and $\tau$-bench (Yao et al. 2024; Barres et al. 2025) report whether agents finish their tasks. They do not model the dynamics of errors within a run, and they do not derive decision rules for a firm that deploys an agent. Persistence in observed outcomes can arise because past outcomes change future behavior or because units differ (Heckman 1981). We address this with a model of task heterogeneity and, more decisively, with randomized injection of errors.

## 3. Model

A firm sends a stream of tasks to an AI agent. Each task is carried out in steps, where a step is one action of the agent, such as a tool call. A step costs $k$, and each error made in it costs a further $c$. After every step the task is completed with probability $q$, independently of everything else. At the start of each step the firm may instead hand the task to a human reviewer. This ends the agent's involvement and costs $H$, which covers the reviewer's time to take over and finish the task.

An error is a tool call that the environment rejects. Errors come in types $j = 1, \dots, J$, and the number of type-$j$ errors in a step is Poisson with mean $\mu_j$. Because the data allow us to tell them apart (Section 5), we give an error of type $j$ two possible consequences. With probability $\theta_{wj}$ it *derails* the task: the task still runs on and may be completed, but its output is wrong, and the firm then pays $F$ to detect and repair it. The firm does not observe derailment directly. With probability $\theta_{hj}$ the error instead leads the agent to *transfer* the task to a person on its own. The task then ends and costs $H$, exactly as if the firm had handed it off, except that the firm did not choose the timing. Errors are independent across steps and types, and we write $\tilde\theta_j = \theta_{wj} + \theta_{hj} - \theta_{wj}\theta_{hj}$ for the probability that an error has at least one of the two consequences.

The firm sees every error message and its kind, such as "service unavailable" or "not found," but it does not see whether a message is false or whether the error derails the task, and it chooses when to hand off as a function of the history of observed messages. In Section 4.2 it also chooses the quality $d \in [0,1]$ of a check on finished outputs. A derailed output is caught with probability $d$, in which case the repair costs $F_d$; otherwise the wrong output reaches the customer and costs $F_u > F_d$. The expected cost of a derailed completion is therefore $F(d) = F_u - d\,(F_u - F_d)$, and the check itself costs $v(d)$, with $v$ convex and increasing. In Section 4.3 hand-offs queue for a limited number of reviewers.

The timing within a step is as follows. At the start of step $t$ the firm either hands off or lets the agent act. If the agent acts, the step cost is incurred and errors arrive; the agent may then transfer the task, and otherwise the task is completed with probability $q$. When a task is completed, the firm pays $F(d)$ times the probability that the task has been derailed. The firm minimizes expected total cost.

Three assumptions hold throughout. The firm observes each error message and its kind, but not whether the message is false or whether the error derails the task, so that $\theta_{wj}$ and $\theta_{hj}$ are averages over the genuine and the false messages of observed kind $j$ (A1). The parameters are known and constant (A2). Completion occurs with probability $q$ whatever the error history, so that errors affect the correctness of the output only through derailment (A3).

A note on terms: a *hand-off* is a transfer chosen by the firm, a *self-transfer* is a transfer chosen by the agent, and *escalation* covers both.

## 4. Analysis

### 4.1 Count errors by what they cause

Write $N_j$ for the number of type-$j$ errors so far, $w_j = -\ln(1-\theta_{wj})$ for the weight of a type-$j$ error, and $\rho = \exp(-\sum_j \mu_j\theta_{hj})$ for the probability that the agent does not transfer the task in a step.

**Proposition 1 (count rule).** The optimal policy hands the task to a person at the first step at which the weighted count $\sum_j w_j N_j$ reaches $-\ln R$, where
$$R = e^{\sum_j \mu_j \tilde\theta_j}\left[\frac{k + c\sum_j \mu_j}{qF} - \rho\,\frac{H-F}{F}\right].$$
If $R \ge 1$ the firm should hand off at once. If $R \le 0$, or if all $\theta_{wj} = 0$ and $R < 1$, it should never hand off on account of errors.

In practice, the firm should count each error by how likely it is to lead to a wrong output and hand off when the total gets large enough. An error type that never produces a wrong output should not be counted at all, however often it occurs. Without self-transfer ($\theta_{hj} = 0$) the rule reduces to the single-type threshold of Equation (A1) in E-Companion Appendix A.

*Remark (what self-transfer changes).* The agent's own transfers affect the threshold only through the factors $e^{\sum_j\mu_j\tilde\theta_j}$ and $\rho$, which differ from one by terms of order $\mu$. In numerical examples, with $\theta_w$ between 0.1 and 0.3 and a ratio $F/H$ of 1.5 or 2.5, the optimal count did not change as $\theta_h$ was varied from 0 to 0.8, except in one case ($\theta_w = 0.3$ and $F/H = 1.5$), where it fell from two to one. The threshold is set by $\theta_w$. Self-transfer matters for how much work reaches the reviewers (Section 4.3) and for the value of verification (Section 4.2), but not for when the firm should step in.

*Remark (what the firm observes).* Because the firm cannot tell a false message from a genuine one, the weights in Proposition 1 are averages. If a share $\phi_j$ of the messages of observed kind $j$ is false, then $\theta_{wj} = (1-\phi_j)\,\theta^{\text{genuine}}_{wj} + \phi_j\,\theta^{\text{false}}_{wj}$, and Proposition 1 applies with these averages. Fault injection identifies $\theta^{\text{false}}_{wj}$, but calibrating a threshold also requires the share of false messages in the firm's own traffic, which an experiment cannot supply. Section 5.5 therefore evaluates the rule on recorded runs under assumed shares of false messages.

Figure 1 shows the threshold as a function of $\theta_w$ for three costs of repairing a wrong output. With the costs calibrated in E-Companion Appendix C, a hand-off costs $H = \$8.82$, and a wrong output costs at least one more human contact ($F = \$12.35$). The threshold is set mainly by the ratio $F/H$. With $\theta_w = 0.12$ the count rule binds within ten errors only if a wrong output costs at least 1.4 times a hand-off, within five errors at 2.1 times, and within three at 3.1 times. For Claude Sonnet 5.5, whose estimate of $\theta_w$ after a misleading message is about 0.12 across customer service (0.15 to 0.18 in retail), the threshold is 9 or more errors when a wrong output costs $12.35, 4 to 5 when it costs $22, and 2 when it costs $44. For GPT-6.1-terra $\theta_w$ is indistinguishable from zero and no count rule is warranted, even though its misleading errors have large consequences in another way: they send work to reviewers (Section 5).

![](../figures/fig1_threshold.png){width=100%}

**Figure 1.** *The count threshold falls as wrong outputs become more costly. Optimal number of errors after which the firm hands the task to a person (Proposition 1) as a function of the probability $\theta_w$ that an error leads to a wrong output, for three costs of a wrong output (\$12.35, \$22, and \$44, that is 1.4, 2.5, and 5 times the cost of a hand-off $H = \$8.82$; E-Companion Appendix C). Horizontal bars mark the estimated $\theta_w$ of each agent after a misleading message in customer service; the ends of each bar are the additive and the model-consistent estimates (Section 5.3). For GPT-6.1-terra $\theta_w$ is indistinguishable from zero and no count rule is warranted. Error rate per step 0.014, $\theta_h = 0.05$; the number of errors is capped at 12 in the plot.*

### 4.2 Escalation and verification are substitutes

Let $G(H, F)$ be the expected cost of the best count rule for a given hand-off cost $H$ and wrong-output cost $F$. Call the saving relative to the better of the two static choices (always hand off, never hand off) the *value of monitoring*, and call $V(H; d) = G(H, F_u) - G(H, F(d))$ the *value of verification at quality $d$*.

**Proposition 2 (monitoring pays at the margin).** Let $\bar C$ be the expected cost of never handing off. The value of monitoring is nondecreasing in $H$ up to $H = \bar C$ and nonincreasing beyond it.

Monitoring is worth building for tasks where taking the work back costs about as much as letting the agent finish. Tasks that are cheap to reassign can simply be reassigned, and tasks that are very costly to reassign stay with the agent whatever the monitor reports.

**Proposition 3 (verification substitutes for escalation).**

(a) The optimal count threshold is nondecreasing in the quality $d$ of the output check, and the optimal check quality is nondecreasing in the threshold: tighter escalation lowers the value of checking.

(b) The optimal threshold is nondecreasing in the hand-off cost $H$.

(c) The value of verification $V(H; d)$ is nondecreasing in $H$. It is zero when hand-offs are so cheap that the firm always hands off, and it equals $d\,(F_u - F_d)\,z_\infty$ when the firm never hands off, where $z_\infty$ is the probability that a task finishes derailed when the firm never intervenes. With $v(d) = \kappa d^2$ the check that is worth buying in that case has quality $d = (F_u - F_d)\,z_\infty/(2\kappa)$ and a net gain of $[(F_u - F_d)\,z_\infty]^2/(4\kappa)$.

(d) The probability $z_c$ of finishing derailed, and with it the largest value of verification $d\,(F_u - F_d)\,z_\infty$, is nonincreasing in the agent's self-transfer probability $\theta_h$.

Checking outputs and stepping in during the run do the same job, so more of one means less of the other. Escalation is worth most at the margin of delegation; verification is worth most when people are hardest to reach. An agent that transfers tasks on its own also lowers the need to check its outputs, because a task that has been handed over cannot end with a wrong output.

Figure 2 shows which combination of controls is best as the cost of reaching a person and the cost of verifying one output vary, without self-transfer and with frequent self-transfer ($\theta_h = 0.5$). Self-transfer lowers the value of verification. The probability of finishing derailed when the firm never intervenes falls from 0.014 to 0.006, and verification is adopted in 16 of the 48 cases shown, against 23 without self-transfer. We did not manipulate verification in our experiments. The coding agent can run the tests, which checks its own work, and its effects were smaller than those of the customer-service agent, which is consistent with the ordering of Figure 2 but does not test it.

![](../figures/fig2_portfolio.png){width=100%}

**Figure 2.** *The best combination of controls as the cost of reaching a person varies. Best portfolio as the cost $H$ of handing a task to a person and the cost $K$ of verifying one output vary (Proposition 3), (a) without self-transfer and (b) with frequent self-transfer ($\theta_h = 0.5$). Colors give the escalation policy (E: always hand off; C: count rule that binds within ten errors; N: no hand-off in practice); hatching marks that output verification is adopted. Verification detects a derailed output with probability 0.8 and turns the cost of an undetected wrong output (\$44) into a repair cost (\$8.82). $\theta_w = 0.12$ and error rate 0.014 per step (Claude Sonnet 5.5-like). A typical human-handled contact costs \$6--13.5, and a check by a language-model judge costs cents. Verification is adopted in 23 of 48 cases in (a) and in 16 in (b). Verification was not manipulated in the experiments.*

### 4.3 Reviewer capacity

So far the hand-off cost $H$ is a constant. With a limited number of reviewers, each hand-off also delays the others, and the cost of a hand-off depends on how many tasks are handed off. Suppose tasks arrive at rate $\Lambda$ and a hand-off waits in a queue with mean delay $W(\lambda)$ at hand-off rate $\lambda = \Lambda P$, where $P$ is the probability that a task is handed off under the firm's rule. Delay costs $\omega$ per unit of time. The hand-off cost becomes $H_{\text{eff}} = h + \omega W(\lambda)$, where $h$ is the reviewer's working cost.

**Proposition 4 (do not set the rule from the observed wait).** Suppose $\lambda W(\lambda)$ is convex and $W$ is increasing, as in the M/M/1 and M/G/1 queues and, by Grassmann (1983), in the M/M/c queue. A firm that sets its rule against the average wait it observes hands off at least as often as the system optimum, which accounts for the delay each hand-off imposes on others. The wedge between the marginal and the average delay cost per hand-off is $\omega\Lambda P\,W'(\Lambda P)$, which is positive whenever waits rise with load and is what the average-wait rule ignores. The two rules coincide only where the policy frontier has a kink or at a corner.

A rule that looks at how busy the reviewers seem now ignores the delay that a new case causes for everyone behind it, so it escalates too much.

In the calibrated example of Figure 3, an agent with the error rate of DeepSeek-V3.1 and a wrong output that costs five times a hand-off, the extra cost of the average-wait rule peaks at 7.4%, 9.7%, 14.1%, and 16.7% when the same total capacity is split across 1, 2, 5, or 10 reviewers. Pooling delays the loss to higher arrival rates but raises its peak. The loss is much smaller when a wrong output is cheaper (0.4% with one reviewer and 1.3% with ten at $F = \$22$) and negligible for an agent that rarely errs (at most 0.1% at the error rate of Claude Sonnet 5.5), because few tasks are then handed off by the firm's rule. The proposition therefore matters mainly for error-prone agents and costly wrong outputs. We use an approximation (Allen–Cunneen) for queues with variable arrivals. We present Proposition 4 as an application of Naor's (1969) externality, and capacity-dependent thresholds also appear in Wang and Rachev (2026), so we treat this part as supporting.

![](../figures/fig3_average_wait.png){width=100%}

**Figure 3.** *A rule based on the observed wait hands off too many tasks. (a) Share of tasks handed to a person under the system optimum and under a rule that treats the average observed wait as the price of a hand-off, as the arrival rate of tasks grows; one reviewer with service rate 1 (Proposition 4). (b) Extra cost of the average-wait rule relative to the system optimum when the same total capacity is split across 1, 2, 5, or 10 reviewers (Allen–Cunneen approximation with arrival variability equal to 1, queueing delay only). The curves are not smooth because the number of errors at which the rule hands off is an integer. The agent is DeepSeek-V3.1-like ($\theta_w = 0.17$, $\theta_h = 0.27$, error rate 0.055 per step), a wrong output costs \$44, a hand-off costs \$8.82, and delay costs \$2.69 per service time (E-Companion Appendix C). Averaged over arrival rates of 2 or more, the loss is 2.8%, 3.4%, 4.2%, and 4.4% for 1, 2, 5, and 10 reviewers; it is below the one-reviewer loss at most arrival rates because pooling delays its onset.*

This extension connects to the evidence of Section 5. In it the arrival rate of work at the reviewers is not a primitive. It is $\Lambda P$, where $P$ depends on the agent's self-transfer probability $\theta_h$ as well as on the firm's rule. In our data a misleading tool message changed GPT-6.1-terra's transfer rate from 0.40 to 0.74, which nearly doubles the load on the reviewers while changing the firm's threshold hardly at all (the Remark in Section 4.1). The accuracy of the tools the agent relies on therefore enters the staffing decision directly.

## 5. Evidence

The model needs three quantities: how strongly errors beget further errors, how likely an error is to lead to a wrong output ($\theta_w$), and how likely it is to lead the agent to transfer the task itself ($\theta_h$). We estimate the first from a large observational corpus and the other two from randomized fault injection.

### 5.1 Observational evidence from software-engineering trajectories

The corpus consists of 80,036 trajectories of the open-source agent SWE-agent, driven by three sizes of an open-weight model (Llama-3.1 8B, 70B, and 405B; Yang et al. 2024; Nebius 2024). We code an error whenever the environment rejects an action, whether because an edit fails a syntax check, a command does not exist, a file is missing, a call is malformed, or a timeout occurs. About 22% of steps contain an error.

Errors cluster strongly: the probability of an error is 0.66 after an error and 0.10 after a successful step. Part of that gap is task difficulty. When errors are permuted within each trajectory, which keeps a trajectory's error rate but destroys any dependence, the gap is 0.434 against the observed 0.555. A self-exciting model of the Hawkes (1971) type that ignores task heterogeneity puts all three models in the unstable range, with a branching ratio between 1.48 and 2.08 (Table 1). Once task difficulty is allowed to vary through a gamma-distributed baseline, the ratio falls to between 0.38 and 0.56, although likelihood-ratio tests still reject the absence of excitation. Two features caution against reading what remains as causal. Persistence within a run, as when an agent is stuck in a malformed workspace, looks like contagion; and the number of errors in the first eight steps predicts the final failure with an area under the curve of only 0.55.

| Model | Trajectories | Branching ratio, no heterogeneity | Branching ratio, with heterogeneity | 95% bootstrap interval | α | δ | CV of μ | LR statistic |
|---|---|---|---|---|---|---|---|---|
| Llama-3.1-8B | 3,000 | 1.85 | 0.50 | [0.44, 0.56] | 0.20 | 0.60 | 1.79 | 2077 |
| Llama-3.1-70B | 3,000 | 1.48 | 0.38 | [0.31, 0.42] | 0.21 | 0.45 | 1.41 | 1130 |
| Llama-3.1-405B | 1,140 | 2.08 | 0.56 | [0.49, 0.62] | 0.15 | 0.73 | 3.05 | 659 |

*Table 1. Self-exciting models of agent errors in SWE-agent trajectories, with and without a gamma-distributed baseline. The branching ratio is the expected number of further errors that one error triggers directly or through its descendants; α is the increase in intensity caused by one error and δ the rate at which it persists. The likelihood-ratio statistic tests excitation given heterogeneity (two degrees of freedom). Bootstrap intervals use 15 resamples, warm-started at the estimate, and may understate uncertainty.*

Most of what practitioners call a cascade is therefore a difference between tasks. The observational data cannot separate contagion from persistence inside a run, which is why we turn to randomization.

### 5.2 Randomized fault injection

We inserted errors at a random point of each run, so that a comparison of injected and control runs identifies the causal effect of an error. In the *transient* arm, the agent's $j$-th tool call, with $j$ drawn uniformly from $\{1, 2, 3\}$, is not executed and returns a message that the service is temporarily unavailable. In the *misleading* arm the call returns a message of the form "<argument> '<value>' not found," which mimics the environment's own error messages and falsely asserts that the requested object does not exist. Control runs carry a virtual injection point drawn in the same way, and injected calls never change the state of the environment. A third arm with repeated transient errors is reported in the replication package.

Customer service uses $\tau^2$-bench (Barres et al. 2025), with 50 airline and 114 retail tasks served through tool calls on a database. A run succeeds if the final database matches the one produced by the correct actions, and the simulated customer is played by GPT-4.1-mini (7,872 runs). Code repair uses 87 real bugs from seven open-source Python projects (BugsInPy; Widyasari et al. 2020), with at most 30 turns; a run succeeds if every failing developer test passes and no previously passing test fails (3,480 runs). We ran five agents: Llama-3.1-8B and 70B, DeepSeek-V3.1, and two recent commercial models, GPT-6.1-terra and Claude Sonnet 5.5, the latter two at low reasoning effort, all at temperature 0.5. The injection point was reached in 90–99% of runs, so intention-to-treat estimates are close to effects among runs in which the error occurred. The 11,352 runs cost about US\$330. E-Companion Appendix B gives further details, and code and run-level logs are in the replication package.

### 5.3 What injected errors do

Transient failures turn out to be mostly harmless. Table 2 shows that after an unavailability message the success of GPT-6.1-terra and Claude Sonnet 5.5 in customer service does not change; the agents typically retry once and succeed. DeepSeek-V3.1 is the exception, with success falling by about 0.20 after either kind of error.

| Domain | Agent | Control success | Transient − control | Misleading − control |
|---|---|---|---|---|
| Customer service | Llama-3.1-8B | 0.18 | +0.016 [-0.012, +0.041] | -0.022 [-0.047, +0.002] |
| Customer service | Llama-3.1-70B | 0.33 | -0.039 [-0.085, +0.006] | -0.043 [-0.087, +0.006] |
| Customer service | DeepSeek-V3.1 | 0.68 | -0.198 [-0.259, -0.143] | -0.195 [-0.262, -0.131] |
| Customer service | GPT-6.1-terra | 0.77 | -0.006 [-0.061, +0.049] | -0.305 [-0.372, -0.235] |
| Customer service | Claude Sonnet 5.5 | 0.84 | -0.021 [-0.070, +0.021] | -0.146 [-0.210, -0.088] |
| Code repair | Llama-3.1-8B | 0.00 | +0.011 [+0.000, +0.034] | +0.011 [+0.000, +0.029] |
| Code repair | Llama-3.1-70B | 0.09 | +0.034 [-0.011, +0.086] | -0.006 [-0.063, +0.046] |
| Code repair | DeepSeek-V3.1 | 0.83 | -0.080 [-0.144, -0.017] | -0.057 [-0.115, -0.006] |
| Code repair | GPT-6.1-terra | 0.99 | +0.006 [+0.000, +0.017] | +0.006 [+0.000, +0.017] |
| Code repair | Claude Sonnet 5.5 | 0.97 | -0.052 [-0.098, -0.011] | -0.057 [-0.109, -0.011] |

*Table 2. Task success in the control arm and change in success after an injected error, by domain and agent. Differences are paired by task and repetition; 95% intervals come from a task-clustered bootstrap with 1,000 resamples.*

A misleading message is a different matter, because it changes what the agent does. In customer service it lowers success by 0.31 for GPT-6.1-terra, by 0.20 for DeepSeek-V3.1, and by 0.15 for Claude Sonnet 5.5. For GPT-6.1-terra the fall goes together with a near-doubling of the share of runs in which the agent transfers the case to a person (Table 3).

| Agent | Control success | Misleading message: success | Transfer rate, control | Transfer rate, misleading | Change in transfer rate |
|---|---|---|---|---|---|
| Llama-3.1-70B | 0.33 | 0.29 | 0.47 | 0.51 | +0.05 [-0.01, +0.11] |
| DeepSeek-V3.1 | 0.68 | 0.48 | 0.23 | 0.44 | +0.21 [+0.14, +0.27] |
| GPT-6.1-terra | 0.77 | 0.46 | 0.40 | 0.74 | +0.34 [+0.28, +0.41] |
| Claude Sonnet 5.5 | 0.84 | 0.69 | 0.16 | 0.17 | +0.02 [-0.03, +0.06] |

*Table 3. Customer service, misleading message versus control. Success and transfer rates over all runs; a transfer means that the agent called `transfer_to_human_agents`; intervals from a task-clustered bootstrap with 2,000 resamples.*

![](../figures/fig4_two_channels.png){width=100%}

**Figure 4.** *What a misleading tool message does. Customer service, misleading message versus no injected error. (a) Share of runs in which the agent transfers the task to a person. (b) Probability that a misleading message leads to a self-transfer ($\theta_h$) or to a wrong output ($\theta_w$). Dots and lines: model-consistent split with 95% task-clustered bootstrap intervals; open diamonds: additive split (Section 5.3). For GPT-6.1-terra almost all of the fall in success is self-transfer; for Claude Sonnet 5.5 it is wrong output; for DeepSeek-V3.1 the split of the wrong-output channel depends on the estimator. The Llama agents are omitted because their control success is too low to separate the channels.*

The model distinguishes a wrong output from a self-transfer, so we split the fall in success accordingly. Let $\theta$ be one minus the ratio of success in injected and control runs. We split it in two ways. In the *additive* split, $\theta_h$ is the extra failures that include a transfer call and $\theta_w$ the extra failures that do not, each divided by control success, so that $\theta = \theta_h + \theta_w$ exactly. A transfer can replace a run that would otherwise have ended wrong, however, so the additive $\theta_w$ can understate derailment, and for GPT-6.1-terra it is significantly negative. The *model-consistent* split instead assumes that error-induced transfer thins the runs that would not have transferred, and that success without a transfer is then thinned by $(1-\theta_h)(1-\theta_w)$, which is the structure of the model in Section 3. The two splits bracket the answer.

| Agent | Total θ | θ_h, additive | θ_w, additive | θ_h, model-consistent | θ_w, model-consistent |
|---|---|---|---|---|---|
| Llama-3.1-70B | +0.13 [+0.00, +0.25] | +0.15 [-0.01, +0.31] | -0.02 [-0.20, +0.14] | +0.09 [+0.00, +0.19] | +0.11 [-0.09, +0.27] |
| DeepSeek-V3.1 | +0.29 [+0.20, +0.37] | +0.28 [+0.20, +0.37] | +0.00 [-0.09, +0.09] | +0.27 [+0.19, +0.34] | +0.17 [+0.05, +0.28] |
| GPT-6.1-terra | +0.40 [+0.31, +0.48] | +0.46 [+0.38, +0.55] | -0.07 [-0.13, -0.02] | +0.57 [+0.48, +0.65] | +0.06 [-0.06, +0.19] |
| Claude Sonnet 5.5 | +0.18 [+0.11, +0.24] | +0.07 [+0.03, +0.11] | +0.11 [+0.05, +0.17] | +0.02 [+0.00, +0.07] | +0.13 [+0.06, +0.20] |

*Table 4. Customer service, misleading message. $\theta$ is one minus the success ratio; $\theta_h$ is the probability that an error leads to a self-transfer and $\theta_w$ that it leads to a wrong output. Task-clustered bootstrap intervals.*

Three conclusions hold under both splits (Table 4 and Figure 4). GPT-6.1-terra's drop is almost entirely self-transfer, with $\theta_h$ between 0.46 and 0.57, and its $\theta_w$ cannot be distinguished from zero. Claude Sonnet 5.5, by contrast, shows genuine wrong-output derailment, with $\theta_w$ of about 0.11 to 0.13, and little self-transfer. For DeepSeek-V3.1 the split matters: the additive split gives a $\theta_w$ of 0.00 and the model-consistent split 0.17, with a large $\theta_h$ of about 0.27 either way, and we therefore report a range. Llama-3.1-70B has low control success (0.33) and intervals that include zero, and Llama-3.1-8B (0.18) is too low to split, so we do not interpret them. For transient failures (Appendix Table A1) the commercial models show neither channel, and DeepSeek-V3.1 shows both.

To see what the agent does after the message, we classify the next two calls as a cross-check (a different read-only tool), a retry (the same tool again), or neither. In 94 of the 97 misleading-message runs of GPT-6.1-terra in which it did neither, a transfer to a person appeared within the next two calls. A misleading message also lowers this agent's cross-checking by 0.27 (95% interval from $-0.34$ to $-0.20$) relative to the paired control run. Success is highest when the agent checks elsewhere and lowest when it neither checks nor retries (Table 5). Cross-checking is the agent's own choice, so this is descriptive: an agent that accepts the false report is the one that stops looking, and the table cannot be read as the effect of checking.

| Agent | Cross-checks (n) | θ if cross-checked | Retries (n) | θ if retried | Neither (n) | θ if neither |
|---|---|---|---|---|---|---|
| Llama-3.1-70B | 300 | -0.02 [-0.22, 0.15] | 50 | 0.43 [0.00, 0.73] | 73 | 0.55 [0.35, 0.74] |
| DeepSeek-V3.1 | 194 | 0.26 [0.15, 0.36] | 96 | 0.22 [0.02, 0.40] | 35 | 0.64 [0.42, 0.83] |
| GPT-6.1-terra | 127 | 0.14 [0.01, 0.26] | 99 | 0.36 [0.22, 0.49] | 95 | 0.82 [0.71, 0.92] |
| Claude Sonnet 5.5 | 197 | 0.11 [0.03, 0.18] | 108 | 0.31 [0.19, 0.44] | 13 | 0.40 [0.11, 0.75] |

*Table 5. Misleading arm: $\theta$ by what the agent did in the two calls after the message (95% intervals).*

The pooled results hide a difference between domains. The effect of a misleading message is concentrated in retail, which has 114 of the 164 tasks (Table 7). In retail GPT-6.1-terra's transfer rate rises by 0.42, and Claude Sonnet 5.5's $\theta_w$ is 0.15 to 0.18 with intervals that exclude zero. In airline, with 50 tasks, no agent shows a significant change in either channel, but the intervals are wide, so this is an absence of evidence and not evidence of absence. With 50 tasks and two repetitions the airline sample detects a $\theta_w$ of about 0.15 (GPT-6.1-terra), 0.17 (Claude Sonnet 5.5), or 0.32 (DeepSeek-V3.1) with 80% power, so it cannot rule out effects of the size found in retail. The pooled estimates in Table 4 are therefore a weighted average of two domains that differ both in the size of $\theta$ and, as Section 5.4 shows, in the cost of a wrong output.

| Domain | Agent | Control success | Transfer rate, control; change | θ$_h$, additive | θ$_w$, additive | θ$_w$, model-consistent |
|---|---|---|---|---|---|---|
| Retail (114 tasks) | DeepSeek-V3.1 | 0.74 | 0.18; +0.23 | +0.31 [+0.21, +0.41] | +0.07 [-0.02, +0.16] | +0.21 [+0.09, +0.32] |
| Retail (114 tasks) | GPT-6.1-terra | 0.77 | 0.32; +0.42 | +0.59 [+0.49, +0.68] | -0.06 [-0.13, +0.01] | +0.10 [-0.04, +0.26] |
| Retail (114 tasks) | Claude Sonnet 5.5 | 0.84 | 0.11; +0.04 | +0.07 [+0.03, +0.13] | +0.15 [+0.09, +0.22] | +0.18 [+0.10, +0.26] |
| Airline (50 tasks) | DeepSeek-V3.1 | 0.53 | 0.36; +0.15 | +0.21 [+0.04, +0.41] | -0.21 [-0.47, -0.02] | -0.10 [-0.61, +0.30] |
| Airline (50 tasks) | GPT-6.1-terra | 0.76 | 0.58; +0.17 | +0.18 [+0.05, +0.32] | -0.09 [-0.22, +0.01] | -0.10 [-0.50, +0.21] |
| Airline (50 tasks) | Claude Sonnet 5.5 | 0.82 | 0.26; -0.03 | +0.05 [+0.00, +0.11] | +0.01 [-0.11, +0.12] | -0.03 [-0.28, +0.14] |

*Table 7. Misleading message by customer-service domain: control success, transfer rate in control runs and its change, and the two channels (additive and model-consistent splits; task-clustered bootstrap intervals).*

In code repair the effects are smaller (Table 2). A misleading message lowers the success of DeepSeek-V3.1 and Claude Sonnet 5.5 by about 0.06, with intervals that exclude zero, and leaves GPT-6.1-terra, which repairs 99% of the bugs, unchanged. The Llama agents succeed too rarely to learn from. The coding environment has no transfer tool, so $\theta_h$ is zero and the whole effect is wrong output. One reason the effects may be smaller is that the coding agent can run the tests and discover that something is wrong, but we did not manipulate this.

### 5.4 Calibrating the count rule

Proposition 1 needs $\theta_w$, not $\theta$. Table 6 gives the thresholds under the two splits for the costs calibrated in E-Companion Appendix C: a hand-off costs $H = \$8.82$, one agent step $k = \$0.004$, the completion probability is 0.12 per step, and the error rate per step is that of each agent in control runs. The cost of repairing a wrong output, $F$, is the least certain quantity and depends on the domain, so we show three values: one extra human contact ($\$12.35$) and two higher values that add a refund or goodwill ($\$22$ and $\$44$).

| Agent, error type | θ$_w$ (additive; model-consistent) | N* at F = $12.35 | N* at F = $22 | N* at F = $44 |
|---|---|---|---|---|
| GPT-6.1-terra, misleading | 0.00 (n.s.); 0.06 (n.s.) | >10 | >10 | >10 |
| DeepSeek-V3.1, misleading | 0.00 (n.s.); 0.17 | 7 to >10 | 3 to >10 | 2 to >10 |
| DeepSeek-V3.1, transient | 0.14; 0.26 | 5 to 9 | 2 to 4 | 1 to 2 |
| Claude Sonnet 5.5, misleading | 0.11; 0.13 | 9 to >10 | 4 to 5 | 2 |

*Table 6. Count at which the firm should hand off, for three costs of a wrong output, under the additive and the model-consistent split (a range when they differ). "n.s." marks a $\theta_w$ whose interval includes zero, which is treated as zero; "$>10$" means the rule would almost never bind. Rows give the agent and the kind of injected error.*

The thresholds depend on the ratio of the cost of a wrong output to the cost of a hand-off. If a wrong output costs about one more human contact, the count rule hardly binds for any agent: even for Claude Sonnet 5.5 the threshold is nine errors or more, and an agent that makes a tool error in about one step in seventy rarely reaches it. The rule starts to matter when a wrong output costs two or more times a hand-off. For GPT-6.1-terra no count rule is warranted at any of the three costs, because the agent hands off by itself and its $\theta_w$ is indistinguishable from zero. What that behavior calls for instead is staffing (Section 4.3), since a misleading message nearly doubles the share of tasks that reach the reviewers. For Claude Sonnet 5.5 the threshold is 9 or more errors when a wrong output costs $12.35, 4 to 5 when it costs $22, and 2 when it costs $44. For DeepSeek-V3.1 and a misleading message it ranges from no rule to seven errors at the lowest cost and from no rule to two at the highest, depending on the split. Using the undivided $\theta$ would have overstated the need for a rule for GPT-6.1-terra.

The cost of a wrong output also differs by domain, and with it the threshold (E-Companion Appendix C, Table C3). In retail, a wrong refund or return costs a repair contact plus the processing of a return, reported at about 30% of the purchase price or $10 to $30 per return. If the customer disputes the charge there is also a chargeback, with a fee of $15 to $50 and an all-in cost of $128 reported for large e-commerce and subscription merchants, so $F$ is about $29 and up to about $157. In airline a wrong answer can have severe consequences: a tribunal ordered Air Canada to pay CA$812 after its chatbot gave wrong fare information, and flat compensation of €250 to €600 applies to cancellations and denied boarding in the European Union. We do not observe how often a wrong output becomes such a case. Table 8 therefore gives thresholds with $F$ of \$29 and \$157 in retail and of \$8.82 and \$39 in airline, the latter if one wrong output in twenty becomes a severe case of about \$600.

| Domain | Agent | Error rate per step | θ$_w$ (additive; model-consistent) | N* at the lower F | N* at the higher F |
|---|---|---|---|---|---|
| Retail | DeepSeek-V3.1 | 0.063 | 0.07 (n.s.); 0.21 | 2 to >10 ($29) | 1 to >10 ($157) |
| Retail | GPT-6.1-terra | 0.011 | 0.00 (n.s.); 0.10 (n.s.) | >10 ($29) | >10 ($157) |
| Retail | Claude Sonnet 5.5 | 0.012 | 0.15; 0.18 | 2 to 3 ($29) | 1 ($157) |
| Airline | DeepSeek-V3.1 | 0.022 | 0.00 (n.s.); 0.00 (n.s.) | >10 ($8.82) | >10 ($39 (5% severe)) |
| Airline | GPT-6.1-terra | 0.000 | 0.00 (n.s.); 0.00 (n.s.) | >10 ($8.82) | >10 ($39 (5% severe)) |
| Airline | Claude Sonnet 5.5 | 0.009 | 0.01 (n.s.); 0.00 (n.s.) | >10 ($8.82) | >10 ($39 (5% severe)) |

*Table 8. Count at which the firm should hand off, by domain and agent, for a lower and a higher cost of a wrong output. "n.s." marks a $\theta_w$ whose interval includes zero, which is treated as zero.*

In retail the rule binds quickly for Claude Sonnet 5.5, at one to three errors, and the answer for DeepSeek-V3.1 depends on the split. For GPT-6.1-terra no rule is warranted, since $\theta_w$ cannot be distinguished from zero. In airline we find no evidence of the wrong-output channel, but with 50 tasks we cannot rule it out: at the upper ends of the intervals for Claude Sonnet 5.5 ($\theta_w$ of 0.12 and 0.14) and the central airline cost, the threshold would be 2 to 3 errors. For the rule to bind within five errors, 1.6% of wrong outputs would have to become severe cases (within three errors: 3.1%) at the airline cost of Table C3. Even a small share of severe cases therefore makes the rule worth having.

### 5.5 An offline test of the count rule

The experiments show how an agent responds to a false message, but they do not show that a firm would gain from a count rule. A firm cannot tell a false "not found" message from a genuine one, and calibrating a threshold needs both kinds. We therefore replay the recorded customer-service runs under rules of the form "hand the task to a person when the number of observed error messages of a given kind reaches $N$." A rule sees only what a firm sees: that a call was rejected and which kind of message came back, whether a "service unavailable" message, a "not found" message, or another rejection. Genuine "not found" messages, which arise when an agent looks up a wrong identifier, occur in every arm, so the rule cannot separate them from the false ones.

In a replay the run is cut at the call where the rule triggers, or at the agent's own transfer if that comes first. The firm then pays $H$ and, as an assumption, the person resolves the task correctly. Otherwise the recorded outcome stands: a transfer by the agent costs $H$, a failure without a transfer is a wrong output that costs $F$, and a success costs nothing more. Each call costs $k$. The randomized arms stand for runs without an injected error, with a transient failure, and with a false message. We weight them to represent a deployment in which false messages occur in 10% of runs and transient failures in another 10%, and we repeat the exercise with 30% false messages (E-Companion Appendix D). The true share of false messages in a firm's traffic is unknown, so these are scenarios and not estimates. We compare rules fixed in advance: no rule; handing off at the first observed error; counting by type, which ignores the "service unavailable" messages that are harmless for the commercial models; the threshold of Proposition 1 for each agent and cost; and a benchmark that knows which messages are false, which no firm could implement. Intervals come from a bootstrap over tasks.

| Agent | $F$ | No rule: cost per run | Hand off at the first error | Count by type (not 503) | Rule of Proposition 1 | Knowing which messages are false |
|---|---|---|---|---|---|---|
| DeepSeek-V3.1 | $12.35 | $5.36 | -1.56 [-1.94, -1.16] | -1.43 [-1.81, -1.04] | +0.00 [+0.00, +0.00] (N = 7) | -0.20 [-0.25, -0.13] |
| DeepSeek-V3.1 | $22 | $7.72 | -0.54 [-1.10, +0.02] | -0.65 [-1.17, -0.12] | -0.02 [-0.10, +0.05] (N = 3) | +0.03 [-0.07, +0.14] |
| DeepSeek-V3.1 | $44 | $13.09 | +1.77 [+0.73, +2.93] | +1.13 [+0.20, +2.21] | +0.36 [-0.00, +0.74] (N = 2) | +0.56 [+0.35, +0.78] |
| GPT-6.1-terra | $12.35 | $5.19 | -0.62 [-0.79, -0.47] | -0.27 [-0.43, -0.14] | no rule | -0.15 [-0.19, -0.10] |
| GPT-6.1-terra | $22 | $6.25 | -0.41 [-0.63, -0.18] | -0.16 [-0.35, +0.05] | no rule | -0.09 [-0.15, -0.02] |
| GPT-6.1-terra | $44 | $8.67 | +0.06 [-0.32, +0.57] | +0.10 [-0.22, +0.55] | no rule | +0.05 [-0.06, +0.18] |
| Claude Sonnet 5.5 | $12.35 | $3.12 | -1.41 [-1.71, -1.15] | -0.88 [-1.18, -0.63] | +0.00 [+0.00, +0.00] (N = 9) | -0.44 [-0.51, -0.38] |
| Claude Sonnet 5.5 | $22 | $4.46 | -0.99 [-1.33, -0.66] | -0.58 [-0.91, -0.27] | +0.00 [-0.01, +0.02] (N = 4) | -0.23 [-0.33, -0.13] |
| Claude Sonnet 5.5 | $44 | $7.52 | -0.02 [-0.56, +0.57] | +0.10 [-0.36, +0.65] | -0.04 [-0.20, +0.09] (N = 2) | +0.25 [+0.05, +0.45] |

*Table 9. Offline test of the count rule on the recorded customer-service runs, with false "not found" messages in 10% of runs and transient failures in another 10%. Entries are the saving per run in dollars relative to no rule, with a 95% bootstrap interval over tasks; a negative saving is a loss. $H$ = $8.82 and $F$ is the cost of a wrong output. For Claude Sonnet 5.5 at $F$ of $12.35 and $22 and for GPT-6.1-terra the rule of Proposition 1 prescribes no count rule.*

Table 9 supports four observations. The first is that most wrong outputs are silent. In control runs, the share of wrong outputs (failures without a transfer) that are preceded by any observed error is 26%, 5%, and 7% for DeepSeek-V3.1, GPT-6.1-terra, and Claude Sonnet 5.5. A rule that counts errors cannot reach the rest, so its value is bounded by this coverage.

The second is that a naive rule loses money unless a wrong output is much costlier than a hand-off. Handing off at the first observed error costs $0.6 to $1.6 per run at $F$ = $12.35 for the three agents, with intervals that exclude zero, because it also hands off after harmless errors; for DeepSeek-V3.1 the share of runs handed off rises from 0.26 to 0.59. Counting by type recovers part of the loss. The rule pays only when a wrong output costs five times a hand-off, and then mainly for the error-prone agent: for DeepSeek-V3.1 handing off at the first error saves $1.77 per run (95% interval $0.73 to $2.93), or 14% of the cost without a rule at $F$ = $44, whereas for the commercial models the savings cannot be distinguished from zero. At that cost, handing every task to a person ($8.82 per run) would be cheaper than running DeepSeek-V3.1 without any rule ($13.09).

The third is that the threshold of Proposition 1 avoids these losses. At $F$ of $12.35 and $22 it prescribes no rule or a high threshold, and the cost is unchanged to within a few cents. At $F$ = $44 it saves $0.36 ($0.00 to $0.74) per run for DeepSeek-V3.1 with 10% false messages and $0.86 ($0.35 to $1.40) with 30%, while the share of runs handed off rises from 0.30 to 0.40 in the latter case; for Claude Sonnet 5.5 it leaves the cost unchanged (−$0.04 (−$0.20 to $0.09) with 10% false messages). The prescribed threshold is conservative for DeepSeek-V3.1, since handing off at the first error saves more. A likely reason is that the errors this agent makes on its own are more harmful than the false message that we used to estimate $\theta_w$, but we have not investigated this.

The fourth is that not seeing which messages are false costs little. For Claude Sonnet 5.5 at $F$ = $44, the benchmark that knows which messages are false saves $0.25 ($0.05 to $0.45) per run, against a cost of $7.52 per run without a rule and about zero for the rules a firm can implement.

Read together, these results are consistent with the model's prediction about when a count rule is worth having: not when a wrong output costs about as much as a hand-off, and not for an agent whose misleading messages make it transfer on its own. Where the rule pays, it pays modestly and raises the reviewers' load. For the stronger agents most of the avoidable cost lies in wrong outputs that no error announces, which is where verification of outputs, and not monitoring of errors, should be applied (Section 4.2).

### 5.6 Robustness and limits

The most fragile result is the split of DeepSeek-V3.1's response to a misleading message into the two channels, which changes between the additive and the model-consistent estimator; we report both and do not choose between them. A second caution concerns the meaning of a transfer. GPT-6.1-terra transfers in about 40% of control runs, and some tasks may call for a transfer. We classify a run by whether it contains any transfer call, and we have not separated the tasks for which a transfer is the correct action. Success among runs with a transfer is low (about 0.35 for GPT-6.1-terra after a misleading message), so transfers are mostly scored as failures, but the success measure, the final database state, does not say what a transfer is worth. The run-level logs record tool calls and not the agent's messages either, so we cannot say what the agent told the customer or why it transferred.

The volume result rests on one agent and mainly one domain. The near-doubling is for GPT-6.1-terra in customer service, and mostly in retail (0.32 to 0.73); in airline the increase is smaller (0.58 to 0.75). DeepSeek-V3.1 shows a smaller increase (0.21) and Claude Sonnet 5.5 almost none, so we do not claim that tool-output errors raise escalation volume in general. The airline sample is small (50 tasks) and its intervals are wide. More repetitions would help, because most of the variance is within tasks: four repetitions would detect a $\theta_w$ of about 0.12 to 0.12. The cost of a wrong output in airline is also dominated by rare severe cases that we do not observe.

The offline test of Section 5.5 adds its own assumptions: that a person resolves every handed-off task correctly, that the share of false messages is as assumed, and that the agent's behavior up to the trigger is unaffected by the rule. Finally, the analysis is exploratory. The injected errors are exogenous and may differ from the agent's own, and the misleading message both reads like the agent's mistake and asserts something false, a combination the design does not separate. The split into two channels was made after we saw that most of the drop in success was transfer; an earlier version of this analysis treated the whole drop as wrong output. We report the revised analysis, the scripts, and the logs so that readers can redo it. Agents sample at temperature 0.5, model versions change, and requests to commercial models may be served by more than one provider, so our intervals reflect task-level resampling only.

The threshold for stepping in depends on the probability that an error leads to a wrong output, while the load on reviewers depends in addition on what the agent does on its own. A monitoring system that counts errors without asking what they lead to will therefore set the wrong threshold and misjudge the staffing it requires.

## 6. Discussion

### 6.1 Implications for research

Work on human–AI delegation has mostly asked whether a task should be given to an AI in the first place (Baird and Maruping 2021; Fügener et al. 2022). Once an agent acts over many steps, the question that follows is when the task should be taken back, by whom, and on what evidence. The decision can be made by the firm, by the agent, or by both, and the two sources of escalation do different things. The firm's rule should follow the probability that errors lead to wrong outputs, whereas the agent's own transfers determine how much work reaches the reviewers.

A second implication concerns how bursts of errors are read. Practitioners often call them cascades, but the same pattern is consistent with contagion, with differences in task difficulty, and with persistence inside a run. In our observational corpus most of the clustering reflects difficulty, and in the experiments a misleading message has effects that last only a few calls. What differs most across agents and error types is not whether errors spread but what the agent does next. Counting errors without asking what they lead to will therefore misjudge both risk and workload.

Success rates also hide a distinction that matters economically. After a misleading message, task success falls for two of the three agents we split, and in our first analysis we read this as wrong outputs. The transcripts show that for those two agents it is mostly the agent handing the task to a person. Both outcomes lower success on a benchmark that scores the final state, but one costs a repair and the other costs a reviewer's time, and they call for different responses. Evaluations that report a single success rate should at least record whether the agent escalated. This is a methodological point drawn from the agents we tested, and we do not claim that it holds for others.

Randomized fault injection turned out to be cheap. The 11,352 runs reported here cost about US\$330. Because agent behavior can be manipulated at low cost and under full control, behavioral claims about agents can be tested with the standards we apply to claims about people. We used it to separate errors that arrive by chance from errors that cause others, and to separate two consequences of an error.

Finally, oversight capacity and tool accuracy belong in the same model. Capacity models of human review take the demand for review as given, as a function of a risk score or of reviewer error rates (Lykouris and Weng 2024; Wang and Rachev 2026; Lin and Zhang 2026). Our evidence suggests that for multistep agents demand also depends on the accuracy of the agent's tools: a misleading message nearly doubled one agent's transfer rate. That is one agent in one main domain, and it should be treated as a hypothesis for further work.

### 6.2 Implications for practice

A firm should begin by classifying the errors its agent meets and measuring what each kind leads to. Errors should be counted by their probability of leading to a wrong output (Proposition 1), so that a type that never does carries no weight, however often it occurs. The rule only binds when a wrong output costs at least about two human contacts (E-Companion Appendix C), so the firm should first estimate that cost. Where a wrong output is no more than a repeat contact, the rule hardly matters; where it brings a return and a possible chargeback, as in retail, or a severe case, as in airline, an agent like Claude Sonnet 5.5 should be handed off after a few errors. Before building the rule, the firm should measure how many of its wrong outputs are preceded by an observed error; for the two commercial agents in our data it is less than one in ten, and then verification is the more valuable control. A small injection experiment, in which known errors of each type are inserted at random points of real tasks, estimates these probabilities and the rate of agent-initiated transfers, and a replay of recorded runs shows whether a candidate rule would have paid. Our design used 328 runs per arm for each commercial agent (164 tasks, two repetitions). With a paired design and a task-level standard deviation of the difference of about 0.45, that detects effects of about 0.10 or larger with 80% power: the standard error is $0.45/\sqrt{164} \approx 0.035$, and the minimum detectable effect is 2.8 times that. Smaller effects, such as a drop of a few points, would need more runs.

Tool accuracy should also be treated as an input to staffing. For one agent, a single misleading tool message changed the share of tasks reaching a person from 40% to 74% (from 32% to 73% in retail). A firm that connects an agent to enterprise data should plan reviewer capacity for the error rate of those data sources and not only for the agent's own reliability, and it should expect data governance and capacity planning to move together. This should be confirmed with more agents and domains before it is generalized.

Escalation thresholds should not be set from the observed queue. A rule that reacts to how busy the reviewers look ignores the delay a new case causes for others and hands off too much (Proposition 4). The relevant quantity is the marginal cost of a reviewer's time, which exceeds the average wait whenever waits rise with load.

Monitoring and verification also have different places. Monitoring pays most for tasks at the margin of delegation, where handing off costs about what letting the agent finish costs (Proposition 2). Verification of finished outputs is worth more the harder it is to reach a person, and it substitutes for escalation (Proposition 3): when a check is cheap and good, escalation can wait for more errors. An agent that transfers tasks on its own already removes some wrong outputs and so lowers the value of checking. In our experiments the coding agent can run the tests and its effects were smaller, but we did not manipulate this.

Last, agents differ in what they do after an error, so the rule should be calibrated per agent and recalibrated when the model changes. After a misleading message GPT-6.1-terra mostly transferred, Claude Sonnet 5.5 mostly continued and sometimes finished wrong, and DeepSeek-V3.1 did both. The same rule would be wrong for at least two of them, and a new model version can change the behavior. The injection experiment can be repeated on each version.

### 6.3 Limitations and future research

Several limitations of the evidence should be kept in mind. We study two task domains, one with a simulated customer and one with bugs from seven Python projects. The injected errors are exogenous and may differ from the agent's own errors, which arise when it is already confused. Our misleading message reads like the agent's own mistake and states something false at the same time, and the design does not separate the two features. The commercial models were run at low reasoning effort and at temperature 0.5, requests may have been served by more than one provider, and model versions change quickly. The two channels are separated by whether a run contains a transfer to a person, and for one agent the result is sensitive to how the split is made. We have not separated the tasks for which a transfer is the correct action, and the logs do not record the agent's messages, so we do not know why it transferred. The analysis of the two channels was designed after we saw the data and was not pre-registered. The offline test of the count rule assumes that a person resolves every handed-off task correctly and that the share of false messages is as we assume, and it holds the agent's behavior fixed until the rule triggers; we did not run the rule on live agents. Finally, we did not manipulate verification. The substitution between verification and escalation is a result of the model, and its only support in the data is that the pattern across domains agrees with it.

The model has its own limits. The firm is a single decision maker with known, constant parameters, and the costs of a hand-off, of a wrong output, and of delay are calibrated from secondary sources and our run logs (E-Companion Appendix C). The cost of a wrong output in particular depends on the domain, and the conclusions about thresholds depend on its ratio to the cost of a hand-off. The agent's own transfers are exogenous probabilities and not the result of a strategic choice. Errors are independent across steps, and the probability that an error derails a task does not depend on history, although the observational data suggest a persistent component that we do not model. The capacity extension uses an approximation for queues with variable arrivals (Allen–Cunneen) and neglects reviewer fatigue and the quality of review (Turan 2026; Wang and Rachev 2026).

Five directions seem the most promising. The first is to manipulate verification directly and test whether the threshold rises as the model predicts. The second is to log the agent's messages, to learn why it escalates and to separate tasks that call for a transfer. The third is to study natural errors alongside injected ones. The fourth is to let the vendor of the agent choose its reliability, or the reviewer choose effort, which would turn the hand-off rule into part of a contract. The fifth is to learn the parameters online as the firm deploys the agent.

## 7. Conclusion

Firms that deploy AI agents must decide when to take a task back, who should decide, and how many people the answer requires. We have shown that the firm's rule should count errors by their probability of leading to a wrong output; that an agent's own transfers set the workload of reviewers and hardly change the firm's threshold; that verification of outputs substitutes for escalation and is worth most when people are hardest to reach; and that a rule set against the observed queue hands off too much. In randomized experiments with five agents, transient failures did not change the success of the commercial models. A misleading tool message sent one agent's work to people far more often without producing more wrong outputs, and it produced wrong outputs in another. Replaying the recorded runs shows that the threshold of the model avoids the losses of naive rules but that its gains are modest, because most wrong outputs of the stronger agents are not preceded by any observed error. What an error leads to matters more than how many errors occur, and the accuracy of an agent's tools is a staffing decision as much as a technical one.

## References

Allen, A. O. 1990. *Probability, Statistics, and Queueing Theory with Computer Science Applications*, 2nd ed. (Academic Press).

Alves, J. V., D. Leitão, S. Jesus, M. O. P. Sampaio, J. Liébana, P. Saleiro, M. A. T. Figueiredo, P. Bizarro. 2024. Cost-sensitive learning to defer to multiple experts with workload constraints. *Transactions on Machine Learning Research*, July 2024 (arXiv:2403.06906).

Apgar, D. 2026. Chargebacks: The case for coordination. White paper, Javelin Strategy & Research, sponsored by Mastercard, January 29.

Baird, A., L. M. Maruping. 2021. The next generation of research on IS use: A theoretical framework of delegation to and from agentic IS artifacts. *MIS Quarterly* 45(1):315–341.

Barres, V., H. Dong, S. Ray, X. Si, K. Narasimhan. 2025. $\tau^2$-Bench: Evaluating conversational agents in a dual-control environment. Preprint, submitted June 9, https://arxiv.org/abs/2506.07982.

Berente, N., B. Gu, J. Recker, R. Santhanam. 2021. Managing artificial intelligence. *MIS Quarterly* 45(3):1433–1450.

Blackwell, D. 1953. Equivalent comparisons of experiments. *Annals of Mathematical Statistics* 24(2):265–272.

Chow, Y. S., H. Robbins, D. Siegmund. 1971. *Great Expectations: The Theory of Optimal Stopping* (Houghton Mifflin, Boston).

Fügener, A., J. Grahl, A. Gupta, W. Ketter. 2022. Cognitive challenges in human–artificial intelligence collaboration: Investigating the path toward productive delegation. *Information Systems Research* 33(2):678–696.

Grassmann, W. 1983. The convexity of the mean queue size of the M/M/c queue with respect to the traffic intensity. *Journal of Applied Probability* 20(4):916–919.

Hawkes, A. G. 1971. Spectra of some self-exciting and mutually exciting point processes. *Biometrika* 58(1):83–90.

Heckman, J. J. 1981. Heterogeneity and state dependence. In S. Rosen, ed., *Studies in Labor Markets* (University of Chicago Press, Chicago), 91–140.

Holmström, B. 1979. Moral hazard and observability. *Bell Journal of Economics* 10(1):74–91.

Kirsch, L. J. 1997. Portfolios of control modes and IS project management. *Information Systems Research* 8(3):215–239.

Lee, H. L., M. A. Cohen. 1983. A note on the convexity of performance measures of M/M/c queueing systems. *Journal of Applied Probability* 20(4):920–923.

Lin, R., J. Zhang. 2026. When should AI review precede human approval of agent-generated code? Preprint, arXiv:2603.13870 (v2).

Lykouris, T., W. Weng. 2024. Learning to defer in congested systems: The AI–human interplay. Preprint, arXiv:2402.12237 (v4, 2025).

Milgrom, P., C. Shannon. 1994. Monotone comparative statics. *Econometrica* 62(1):157–180.

Naor, P. 1969. The regulation of queue size by levying tolls. *Econometrica* 37(1):15–24.

Nebius. 2024. SWE-agent trajectories. Dataset, Hugging Face, https://huggingface.co/datasets/nebius/SWE-agent-trajectories.

Puterman, M. L. 1994. *Markov Decision Processes: Discrete Stochastic Dynamic Programming* (Wiley, New York).

Shiryaev, A. N. 1963. On optimum methods in quickest detection problems. *Theory of Probability and Its Applications* 8(1):22–46.

Topkis, D. M. 1978. Minimizing a submodular function on a lattice. *Operations Research* 26(2):305–321.

Turan, E. 2026. Oversight has a capacity: Calibrating agent guards to a subjective, fatiguing human. Preprint, arXiv:2606.08919.

Wald, A. 1947. *Sequential Analysis* (Wiley, New York).

Wang, Z., S. T. Rachev. 2026. Operating imperfect AI: Reliability drift and human congestion. Preprint, arXiv:2601.22295.

Whitt, W. 1993. Approximations for the GI/G/m queue. *Production and Operations Management* 2(2):114–161.

Widyasari, R., S. Q. Sim, C. Lok, H. Qi, J. Phan, Q. Tay, C. Tan, et al. 2020. BugsInPy: A database of existing bugs in Python programs to enable controlled testing and debugging studies. *Proc. 28th ACM Joint Meeting European Software Engineering Conference and Symposium on the Foundations of Software Engineering* (ACM, New York), 1556–1560.

Yang, J., C. E. Jimenez, A. Wettig, K. Lieret, S. Yao, K. Narasimhan, O. Press. 2024. SWE-agent: Agent-computer interfaces enable automated software engineering. *Advances in Neural Information Processing Systems* 37.

Yao, S., N. Shinn, P. Razavi, K. Narasimhan. 2024. $\tau$-bench: A benchmark for tool-agent-user interaction in real-world domains. Preprint, submitted June 17, https://arxiv.org/abs/2406.12045.
