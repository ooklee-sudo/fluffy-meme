@@TITLE:Event-Driven Agent Simulation with an LLM Intensity Oracle for Pre-Testing Social Media Seeding Strategies@@

@@ABSTRACT:A campaign manager deciding where to seed a social media message rarely has the option of testing the alternatives in the field, so simulation with agents driven by large language models (LLMs) is an attractive way to compare them beforehand. Most such simulators, however, decide when agents act with a fixed polling loop, which makes the speed of a simulated cascade partly an artifact of the loop. We present Poisson-SNS, a social networking service (SNS) simulator in which each agent acts at the event times of an inhomogeneous Poisson process. The intensity of this process combines a persona-specific daily rhythm with decaying stimuli from exposure and feedback, and an LLM or a rule-based surrogate serves only as an oracle that rates how strongly a situation moves a persona to act. Under an equal exposure budget, seeding three high-degree accounts produced about 2.5 times as many adopters as seeding some 600 ordinary accounts (257 vs. 102 over 40 paired replications) but reached half of its eventual adopters 1.0 h later, with far more variable outcomes. Polling and homogeneous Poisson schedulers preserved this ranking but predicted a speed penalty between 1.2 and 4.0 h, so the timing assumption changes the trade-off a decision maker would be shown. Ratings from three LLMs were highly repeatable within a model but differed in level across models; [[the seeding conclusions held under all seven rating tables]]. Against public Bluesky and Stack Exchange records, the simulator reproduced a daily cycle that the baselines cannot, but its replies were [[about six times]] slower than on Bluesky. The findings are hypotheses for field testing rather than prescriptions.@@

@@INDEX:Agent-based simulation, decision support, information diffusion, inhomogeneous Poisson process, large language models (LLMs), seeding strategy, social media campaigns.@@

# INTRODUCTION

Someone planning a product launch, a public-health message, or a policy announcement on social media faces a practical choice. The message can be placed with a few prominent accounts, or the same exposure can be spread across many ordinary users. Which option is better depends on more than the expected amount of engagement. A launch with a short attention window rewards speed, an organization that runs many campaigns may care mostly about average reach, and a one-off announcement may need an outcome that can be predicted with some confidence. Field experiments on this choice are costly, can disturb the communities involved, and are difficult to repeat, so planners turn to models and simulation to narrow the options before committing a budget (see [1]–[3] for decision support in word-of-mouth marketing and seed selection).

Agent-based simulation has long been used for this purpose [4], [5], and large language models (LLMs) have renewed interest in it. LLM agents can be given personas and can read and respond to natural-language content, which promises behavior that is richer than what hand-written rules produce [6]–[8]. Zhang et al. [9], for example, use time-aware LLM agents to choose influencers for advertising campaigns.

A tool of this kind is useful only if the rankings it produces can be trusted, and one weakness has received little attention. In most LLM-agent simulators the clock advances in rounds, and every agent is asked once per round whether and how to act. This builds in the assumption that people act at regular and synchronized intervals. Empirical studies suggest otherwise: online activity follows daily cycles, arrives in bursts, and reacts to triggers such as notifications [10]–[12]. When the loop decides the timing, the speed of a cascade is partly a consequence of a modeling convention, and any recommendation that rests on speed carries that convention with it.

We therefore treat the timing of actions as a stochastic point process rather than as a clock. In the simulator we propose, Poisson-SNS, each agent acts at the event times of an inhomogeneous Poisson process (IPP). Its intensity combines a persona-specific daily rhythm with stimuli that arise when the agent sees relevant content or receives feedback on its own posts. The language model is used only where its judgment is most defensible, to rate how strongly a situation would move a given persona to post, and never to decide when the next action happens. Because the simulator is event-driven, computation is spent only when something happens, and self-exciting cascades of the kind described by Hawkes [13] can arise without being imposed.

The study addresses three questions. RQ1 asks whether the IPP scheduler reproduces the temporal regularities of online activity better than homogeneous Poisson and fixed-period polling schedulers, so that its speed estimates deserve some trust. We examine this against assumed reference distributions (Study 1) and against public Bluesky and Stack Exchange activity (Study 4). RQ2 asks how seeding a few influencers and seeding many ordinary users compare, under an equal exposure budget, in expected scale, speed, and variability, and whether the answer depends on the scheduler. RQ3 asks whether the answers change when the rule-based oracle is replaced by LLM ratings, when those ratings are repeated or produced by other models, and when the manually chosen parameters and the network are varied.

The paper makes three contributions. It specifies a simulator that separates the judgment of motivation, supplied by an oracle, from the timing of actions, supplied by a point process, so that the temporal assumptions can be inspected and tested. It shows what such a simulator can tell a decision maker: in our synthetic setting no seeding strategy dominates, because concentration yields more adopters while distribution is faster and more predictable, and the size of this trade-off depends on how timing is modeled. Finally, it documents where the simulator falls short, most clearly in reply delays, and what data would be needed to test it further. The evidence comes from synthetic networks, assumed reference distributions, and public activity records rather than calibrated traces from a target platform, so we present the results as hypotheses to be tested in the field.

The rest of the paper is organized as follows. Section II reviews related work, Section III describes the simulator, Section IV reports the four studies and the sensitivity analyses, Section V discusses implications and limitations, and Section VI concludes.

# RELATED WORK

## Simulation for Decision Support in Social Media Campaigns

Decision support for social media marketing and diffusion has taken several forms. Li and Du [1] and Bao and Chang [2] propose ways to identify opinion leaders and message disseminators for word-of-mouth marketing, and Monteserin and Amandi [3] apply influence maximization to the question of whom to persuade in a negotiation. Schramm et al. [14] build an agent-based diffusion model with consumer and brand agents, and He et al. [15] model the joint diffusion of competing memes. Two features of this literature motivate the present study. First, it mostly supports the seeding decision by identifying whom to target or by modeling how content spreads, and less often by pre-testing alternative seeding plans in a simulated population. Second, to our knowledge it neither uses LLM agents as simulated users nor generates action times from a point process whose intensity depends on the agent's state. Our simulator is meant to fill this gap, and we test whether the timing assumption changes what the simulation recommends.

## Agent-Based Simulation and LLM Agents

Agent-based models study system-level outcomes that emerge from interactions among heterogeneous, autonomous actors [4], [16]. They have a long history in marketing and diffusion research, where their credibility depends on careful specification and validation [5]. Traditional agents follow hand-coded rules, whereas LLM-based agents replace these rules with a generative model conditioned on a persona and on what the agent observes. Park et al. [6] showed that such agents can produce believable individual and collective behavior in a small sandbox, and later work has used the same idea to build social-network simulators, among them S$^3$ [7], and to compare news-feed algorithms [8].

These systems usually leave timing to the simulation loop. Model calls are expensive, which encourages coarse and uniform rounds. If the loop is the source of timing, however, quantities such as hourly activity, response delays, and cascade speed are partly set by convention rather than by agent behavior. For decision support this is a validity problem, and the simulator proposed here is a response to it.

## Temporal Point Processes and Human Activity

A temporal point process describes a sequence of events through its conditional intensity $\lambda(t)$, the instantaneous event rate given the history. A homogeneous Poisson process keeps $\lambda(t)$ constant and produces memoryless, evenly spread events. Human communication departs from this in two ways. It is non-stationary, with marked daily and weekly cycles, and it is bursty, with heavy-tailed gaps between events. Barabási [10] attributed the heavy tails to priority-based task queues, whereas Malmgren et al. [11] showed that a cascading non-homogeneous Poisson mechanism with circadian modulation accounts for much of the same pattern. The second account matters here because it implies that a time-varying intensity, without any unusual waiting-time law, may be enough to produce realistic timing.

Self-exciting processes add feedback. In a Hawkes process each event temporarily raises the intensity of future events [13], and the mean number of events directly triggered by one event, the branching ratio, determines whether cascades die out (below one) or grow without bound (above one). Such models have been used to describe and forecast the popularity of online content [12], [17]. In our simulator, self-excitation is not imposed through a parametric kernel; it emerges from the interplay of exposure, stimulus, and action, and we estimate a branching ratio afterwards only as a summary of the simulated cascades. Non-homogeneous Poisson processes can be simulated exactly by thinning, in which candidate events from a dominating homogeneous process are accepted with probability $\lambda(t)/\lambda_{\max}$ [18], [19]. Thinning is the scheduling mechanism we use.

## Influence, Seeding, and Diffusion

The question of whom to target has a large literature. Influence maximization seeks the set of initial adopters that maximizes expected spread; the problem is computationally hard, but greedy approximations come with performance guarantees [20]. The influentials hypothesis holds that a small group of highly connected individuals drives diffusion, while Watts and Dodds [21] argued with a threshold model that large cascades are driven at least as often by many easily influenced ordinary people. Bakshy et al. [22] found that the most influential Twitter users had large followings and a history of influence, but that targeting ordinary users could be more cost-effective once costs were taken into account. Aral and Walker [23] used a randomized field experiment to show that influential and susceptible members of a network can be told apart.

This work shapes the comparison we make. We hold the exposure budget constant, so that differences cannot be attributed simply to the larger audience of an influencer, and we look at both the final scale and the speed of diffusion, because conclusions in the literature differ partly according to the outcome measured. Influence-maximization and threshold studies usually evaluate final cascade size, whereas practitioners often care about how quickly a message gains traction, since attention fades.

# THE POISSON-SNS SIMULATOR

The simulator is designed so that action times are generated by the agents' states rather than by a simulation clock. Daily rhythm, reactivity, and cascade dynamics should then emerge from the model, and its outputs can feed a campaign decision directly. Fig. 1 shows the architecture, and the following subsections describe each component. All parameter values are listed in Table XIV (Appendix A); those that the design does not determine are assumptions of this particular instantiation.

@@FIG:arch@@

## Platform Environment

The environment is a text-based virtual platform. It keeps a directed follower graph, a store of items (original posts, comments, and reposts), and, for each agent, a feed of the 40 items most recently shown to it. When an agent publishes an item, each follower sees it with probability $p_{\mathrm{view}} = 0.5$. Comments are shown with an additional factor of 0.4 because replies are less prominent than original posts. An agent also receives a notification when another agent comments on or reposts its content. Likes are recorded but do not propagate. Unless stated otherwise, the follower graph is generated by preferential attachment on in-degree, which gives a heavy-tailed follower distribution [24]. When an agent comments or reposts, it picks an eligible feed item with probability proportional to its interest in the item's topic times an exponential recency weight with a two-hour time constant. This weight is an assumption introduced so that reply delays fall on a plausible scale.

## Persona Agents

Each agent is assigned one of five personas (Table I), which set its baseline activity rate, its sensitivity to stimuli, its chronotype, and its propensity for each type of action. To create variation within a persona, individual baseline rates are multiplied by a log-normal factor ($\sigma = 0.4$), and the chronotype is shifted by a normal term ($\sigma = 1.5$ h). Each agent also holds an interest vector over five topics, drawn from a symmetric Dirichlet distribution with concentration 0.4, so that most agents care about one or two topics.

@@TABLE:personas@@

## Intensity Model and Scheduler

Let $c_i(t)$ be a daily activity profile for agent $i$ with mean one, an evening peak, a smaller midday peak, and a night trough. The conditional intensity of agent $i$ at time $t$ is

$$\lambda_i(t) = \lambda_i^{0}\, c_i(t) + S_i(t), \qquad (1)$$

where $S_i(t)$ collects the stimuli the agent has received before $t$:

$$S_i(t) = \min\Big\{ S_{\max},\; \sum_{j} \kappa\, g_i\, I_{ij}\, r_{ij}\, e^{-(t - t_j)/\tau} \Big\}. \qquad (2)$$

Here $t_j$ is the time of the $j$-th stimulating event, either an exposure to content or a notification; $I_{ij} \in [0, 5]$ is the rating that the oracle returns for the agent's situation at that moment; $r_{ij} \in \{0.25, 0.50, 0.75\}$ is the relevance of the item to the agent's interests (low, medium, or high); $g_i$ is the persona gain; $\kappa = 0.16$ is a global scale; and $\tau = 1$ h is the decay time. Feedback on an agent's own content enters as a stimulus with relevance 0.50. The cap $S_{\max} = 3$ per hour keeps the additive sum finite under the exposure rule used here (Section III-E); it is a property of this synthetic instantiation, not an estimate of any platform's capacity.

Event times are generated by thinning. For agent $i$ at time $t$, the dominating rate is $\lambda_{\max} = \lambda_i^{0} \max_s c_i(s) + S_i(t)$, which bounds the intensity until the next stimulus because the stimulus term only decays. Candidate times are drawn from a homogeneous process with rate $\lambda_{\max}$ and accepted with probability $\lambda_i(s)/\lambda_{\max}$. When a new stimulus raises $S_i$, the agent's pending event is discarded and redrawn, which is exact because the process is memoryless. No agent is ever polled on a schedule.

## The Intensity Oracle

The oracle maps an agent's situation to a rating $I \in [0, 5]$ of its urge to post or comment within the next hour. The situation consists of the time of day, the agent's persona and current emotion, the number of relevant items that reached its feed in the past hour, the relevance of the item that triggered the evaluation, and whether a notification is present. The oracle is never asked when the agent will act; that is decided entirely by the process above. Two oracles share this interface, so either can be used without changing the rest of the system.

The surrogate oracle, used in the main experiments, is a logistic function:

$$I = 5\,\sigma\big(b_0 + b_L L(t) + b_V \min(n,3)/3 + b_R\, \rho + b_N N + b_E\, s(e)\big), \qquad (3)$$

where $\sigma$ is the logistic function, $L(t)$ is a leisure weight that depends on the time of day, $n$ is the number of relevant items in the feed during the past hour, $\rho$ is the relevance of the triggering item, $N$ indicates a notification, and $s(e)$ is a score for emotion $e$. Table II gives every term and coefficient. The intercept $b_0$ was set so that a 24-hour run with 800 agents produced about 14,830 events, likes included. Note that relevance enters twice, once through the rating and once as $r_{ij}$ in (2). The surrogate does not depend on persona.

@@TABLE:surrogate@@

The LLM oracle is a lookup table over a coarse version of the same situation, with 1,600 states: four periods of the day, five personas, four emotions, ten combinations of feed volume and relevance (no relevant items, or one, two, or three or more items with low, medium, or high relevance), and the presence or absence of a notification. A language model rates every state once per table, using the instruction in Appendix B. The same coarsening can be applied to the surrogate, which lets us separate the effect of coarsening from the effect of replacing rules with model ratings (Section IV-D).

We use a table rather than querying the model during the simulation for two reasons. A single 48-hour seeding run requires on the order of $10^4$ to $10^5$ oracle evaluations, and the studies below involve several thousand runs, so live queries would be several orders of magnitude more expensive. A fixed table also makes runs exactly repeatable, which is what allows replications to be paired across strategies and schedulers. The price is that the oracle never sees the situation in full. It does not read the text an agent was shown, it has no memory of the agent's past interactions or relationships, and it knows the agent's state only through 1,600 cells. In particular, it cannot respond to how a campaign message is worded. These limitations are taken up again in Section V-C.

## Stability and Criticality of the Additive Intensity

The additive form in (1)–(2) can become unstable, and the cap is what prevents it here. With the persona rates of Table I and $p_{\mathrm{view}} = 0.5$, we simulated 24 hours with 800 agents (three replications per setting) and stopped any run that exceeded 40,000 events. With $S_{\max} = 3$ and $\kappa = 0.16$, runs completed the day with about 14,830 events. Without the cap, every run hit the limit before the day was over, after 9.6 h on average at $\kappa = 0.16$, 7.1 h at $\kappa = 0.20$, and 5.2 h at $\kappa = 0.25$. In the evening, exposures trigger actions that trigger further exposures faster than stimuli decay, and the process becomes supercritical. With the cap in place, even $\kappa = 0.25$ gave a finite run (20,316 events). We therefore treat the cap as a requirement of this design. Whether real platforms need such a saturation, and at what level, is an empirical question this study cannot answer.

The capped system still operates close to criticality, and this shapes how its outputs should be read. For a branching process in which each event triggers on average $\eta$ further events, the expected number of events descending from one initial event is $1/(1-\eta)$, and the variance of the cascade size grows roughly as $\eta/(1-\eta)^3$. The branching ratios we estimate for campaign cascades lie between about 0.95 and 0.98 (Section IV-C). In this range, raising $\eta$ from 0.95 to 0.98 increases the expected cascade size from 20 to 50 and its variance by a factor of about 16. Parameters such as $S_{\max}$, $\kappa$, and $p_{\mathrm{view}}$ act on outcomes mainly through $\eta$, so modest changes in them can move effect sizes considerably even when the direction of an effect is stable. Section IV-E examines this directly.

# EVALUATION

## General Setup

All results come from a single codebase, which is provided in full with the paper (see Data and Code Availability). Unless stated otherwise, every study uses a preferential-attachment network of $N = 2{,}000$ agents in which each new node attaches to $m = 3$ existing nodes, together with the parameters in Table I and Table XIV. A network of 800 agents with $m = 5$, used for the timing studies in an earlier version of this work, is retained as a robustness check. Studies 1 and 4 run for 72 simulated hours with five replications per scheduler. The seeding studies use an 18-hour warm-up, inject the campaign at 18:00, and count outcomes over the following 48 hours, with 40 replications per condition. Replications with the same index share the network, the agents, and the random stream up to the campaign start, so comparisons between strategies and between schedulers are paired. The seeds of all runs are fixed.

Paired differences are tested with the Wilcoxon signed-rank test, and 95% confidence intervals for mean paired differences are BCa bootstrap intervals (5,000 resamples). Where several configurations are compared, p-values are Holm-adjusted and intervals are given at the simultaneous level. Because simulated samples are large, distributional tests reject any imperfect model at conventional levels, so for distributions we report effect sizes (correlations, total variation distance, and the Kolmogorov–Smirnov statistic $D$) rather than p-values.

We measure the burstiness of hourly activity by the variance-to-mean ratio (VMR) of consecutive hourly counts after subtracting the run's mean daily profile. Without this adjustment, the ratio mixes clustering with the daily cycle itself, on which the schedulers differ by construction. We report the unadjusted ratio alongside it.

## Study 1: Temporal Behavior of the Scheduler (RQ1)

We compared schedulers that share every other component. The proposed IPP is compared with a homogeneous Poisson process (HPP) in which each agent acts at its base rate $\lambda_i^{0}$, and with fixed-period polling, in which each agent acts every $1/\lambda_i^{0}$ hours with a random phase. In these two baselines agents receive no stimuli, so they produce far fewer events than the IPP. To separate the effect of reactivity from the effect of volume, we also ran rate-matched versions in which each agent's rate equals its realized IPP rate in a run with the same seed. Two ablations of the IPP complete the comparison: one keeps the daily rhythm but removes all stimuli, and the other keeps the stimuli but uses a flat baseline.

The outcomes are the hour-of-day distribution of posting events (posts, comments, and reposts) and the distribution of reply delays, measured from an item's creation to a comment on it. Both are compared with assumed references, defined in Appendix A: a daily profile with a midday peak at 13:00, a larger evening peak at 21:30 and a low night floor, and a log-normal delay distribution with a median of 0.5 h, truncated at 48 h. These references encode regularities often reported for online activity, but they are assumptions, not measurements, and Study 4 replaces them with public data.

@@TABLE:study1@@

@@FIG:profile@@

[[Pending (Study 1 results on the main network). Describe: the IPP profile correlation with the reference against the rate-matched baselines; the two ablations, which show which component produces the daily cycle and which shortens delays; the reply-delay median and five-minute share compared with the reference; detrended VMR for IPP and baselines; and how the robustness network compares. Keep the conclusion that IPP improves on the baselines in reproducing the assumed reference without claiming equivalence or a match to any real platform.]]

## Study 2: Seeding Strategies and Cascade Dynamics (RQ2)

A campaign message on a single topic was injected at 18:00. In the concentrated condition, the three accounts with the most followers posted it. In the distributed condition, ordinary accounts, meaning those outside the top 1% by follower count, were added in random order until their combined follower links matched or exceeded those of the three influencers. This required 615 accounts on average, about 31% of the network. A third condition seeded three randomly chosen ordinary accounts, which controls for the number of seeds, and a fourth injected no campaign, which confirms that organic activity alone produces no adoption. An agent adopts when it reposts or comments on campaign content, and each agent is counted at most once. Seed accounts are not counted as adopters, and their own campaign posts are not adoptions. When a seed later reshares campaign content, this is recorded separately.

For each run we recorded the number of adopters, the adoption rate among non-seed agents, the number of non-seed agents exposed to the campaign, and the times $t_{10}$ and $t_{50}$, measured from the campaign start, at which 10% and 50% of the eventual adopters had adopted. We also fitted a Hawkes process with constant background and exponential kernel to the campaign's reshare and comment times by maximum likelihood, and report its branching ratio $\eta$. To test whether the timing assumption affects the recommendation, the same comparison was run under all five schedulers of Study 1, on the same 40 networks and seeds. For the rate-matched baselines, each agent's rate was taken from the IPP run of the same seed without a campaign.

@@TABLE:study2@@

Table IV summarizes the results. Under the IPP scheduler, concentration produced 257.3 adopters against 101.5 for distribution, a mean paired difference of 155.8 (95% CI [126.7, 209.1], $p < .001$). The concentrated condition had more adopters in every one of the 40 pairs (paired effect size $d_z = 1.23$). It also exposed far more non-seed agents (942 against 379), while the share of exposed agents who adopted was about the same in the two conditions (0.27). The advantage therefore comes from reach rather than from a higher conversion of exposures. We did not test the mechanism further; second-wave sharing by well-connected adopters is one plausible source.

Distribution was faster. It reached half of its eventual adopters 1.00 h earlier than concentration (1.57 h against 2.57 h; 95% CI for the difference [0.78, 1.28]), as one would expect from hundreds of simultaneous starting points rather than three. Its outcomes were also much more predictable: the standard deviation of adopters was 15.9 against 127.3 (Table VI and Fig. 3). The extra variability of concentration lies almost entirely on the upside. Its outcomes ranged from 141 to 810 adopters, those of distribution from 68 to 146, and no concentrated replication fell below the distributed mean. What distribution offers, then, is speed and predictability rather than protection against a poor result. Three randomly chosen ordinary accounts produced almost no cascade (0.8 adopters on average), so the advantage of the influencers is not a matter of the number of seeds.

@@FIG:seeding@@

The ranking on scale did not depend on the scheduler (Table IV). Under every scheduler, concentration produced more adopters and distribution reached $t_{50}$ sooner. The size of the trade-off, however, changed considerably. Under HPP and polling at the persona base rates, the predicted gain from concentration was more than twice as large (360.2 and 376.8 adopters) and the predicted delay roughly four times as long (3.96 h and 3.93 h). Rate matching narrowed these gaps (HPP: 125.2 adopters and 1.18 h; polling: 195.1 adopters and 2.13 h), but it did not bring them to the IPP values. A planner who cares about speed would thus be shown a markedly different cost of concentration depending on how timing is modeled, even though the ranking would be the same.

@@TABLE:accounting@@

Two features of the design could bias the comparison: the distributed condition removes about 31% of the network from the pool of possible adopters, and summing follower links ignores overlap between the seeds' audiences. Table V shows that neither explains the result. Among non-seed agents, the adoption rate was 12.9% under concentration and 7.4% under distribution. Overlap was modest in both conditions, since the three influencers reached 919 distinct followers through 1,082 links and the distributed seeds reached 896 through 1,086. When distributed seeds were instead added until their unique audience matched that of the influencers (641 seeds on average), concentration still gained 152.7 adopters (95% CI [123.4, 204.7]) and was 0.99 h slower to $t_{50}$.

@@TABLE:fig3stats@@

The estimated branching ratios were close to one in both conditions (0.977 for concentration and 0.955 for distribution). The difference is statistically detectable but too small to read as evidence that concentrated campaigns are more viral. The fitted kernel also decays faster than the one-hour stimulus built into the simulator, which indicates that a stationary exponential Hawkes model is a misspecified summary of these non-stationary cascades. We use the branching ratio only as a rough index of how close the system is to criticality.

## Study 3: Rule-Based and LLM-Rated Intensity (RQ3)

To separate the effect of the oracle from the effect of coarsening, we compared the surrogate on the continuous state, the surrogate on the 1,600 coarse states, and seven tables of LLM ratings on the same coarse states. Five tables come from one model (Claude Sonnet 5.5), each produced independently with its own shuffling of the states into ten batches of 160, so that item order and batch composition differ between tables. One further table comes from each of two models by other providers (Gemini 3.5 Flash and GPT-5.6 Terra). All models were queried through an API with the instruction in Appendix B at temperature 1.0, and the raw responses are included in the supplementary archive.

Ratings from the same model were highly repeatable. Across the five tables, the intraclass correlation was ICC(2,1) = 0.93 and ICC(2,k) = 0.99, pairwise Spearman correlations were at least 0.92, and the average within-state standard deviation (0.24) was small relative to the spread between states (0.96). Batch context had a measurable effect, however: batch membership accounted for about 20% of the within-state variation (permutation $p < .002$), which suggests that raters partly anchor on the other items in a batch. Different models ordered the states similarly (Spearman 0.88 to 0.89) but disagreed on level, with mean ratings of 2.66, 2.94, and 3.55, so that absolute agreement across models was lower (ICC(2,1) = 0.74).

@@TABLE:llmdesc@@

Table VII shows how the primary ratings vary with the state. The model separated personas sharply, rating lurkers lowest (1.40) and news junkies highest (3.43), while the surrogate ignores persona altogether. This is the main reason why the rank correlation between the LLM tables and the coarse surrogate is only moderate (Spearman 0.51 to 0.62). In other respects the two oracles agree: ratings rise with the number of relevant items (from 1.83 with none to 3.01 with three or more), with relevance (2.34, 2.73, and 3.17 for low, medium, and high), and with a notification (2.91 against 2.40), and they are lowest when the agent is indifferent (2.15). Time of day mattered much less to the model (2.49 at night to 2.76 in the evening) than to the surrogate.

@@TABLE:oracle@@

[[Pending (LLM-oracle seeding runs). Describe Table VIII: whether concentration produced more adopters and distribution was faster under every rating table; the range of the adopter and t50 differences across the five Sonnet tables (sensitivity to rater noise) and across models (sensitivity to model choice); and that coarsening alone changed little (coarse surrogate: +158.1 adopters, t50 +0.87 h). Conclude that the decision is robust to the oracle but that the LLM tables do not by themselves make the simulator more realistic.]]

## Sensitivity to Manual Parameters and Network Structure (RQ3)

Several parameters were set by hand so that the synthetic system would remain subcritical. We varied them one at a time ($\kappa$, $S_{\max}$, and $p_{\mathrm{view}}$), replaced the follower network, and repeated the comparison on the 800-agent network, with 40 paired replications per configuration. The alternative networks are a random network in which each agent follows three uniformly chosen others, and a community network with ten blocks in which 80% of links stay within a block, with preferential attachment inside and across blocks. With the observed standard deviation of paired differences (126 adopters), 40 pairs detect a mean difference of about 56 adopters with 80% power, against about 91 adopters for 15 pairs.

@@TABLE:sensitivity@@

[[Pending (sensitivity runs). Describe Table IX by separating configurations whose simultaneous interval excludes zero ('supported') from those with the same sign but an interval including zero ('directional'), for adopters and for t50 separately; comment on the random network; and note that magnitudes move with criticality while signs are more stable.]]

@@FIG:grid@@

[[Pending (S_max × κ grid). Describe Fig. 4: how event volume and the adopter difference grow with S_max and κ, where runs approach the event limit, and whether the signs of the adopter and t50 differences hold across the grid.]]

## Persistent Emotional State and a Two-Time-Scale Stimulus

Two simplifications of the base model were tested directly. In the base model an agent's emotion is drawn afresh at every oracle call, so it carries no memory. In the first extension, emotions follow a Markov process: an agent keeps its current emotion with probability 0.8 or 0.95 per hour and otherwise draws a new one from the base distribution. In the second extension, half of each stimulus decays with a time constant of five minutes, with its own cap of 30 events per hour, and the other half decays as before. This is meant to mimic the short bursts of activity of a user who is already online.

@@TABLE:extensions@@

[[Pending (extension runs). Describe Table X: effect of persistent emotions on adopters, t50 and variability; effect of the fast stimulus on reply delays (from Study 1) and on the seeding comparison.]]

## Study 4: Comparison With Public Platform Data (RQ1)

Study 1 compared the schedulers with references that we chose. Study 4 replaces them with public activity records from two sources. The first is a public sample of 12.1 million posts from the Bluesky firehose [25]. The self-reported creation time of many records was implausible (some carried dates such as 1911), so we decoded creation times from the timestamp identifier embedded in each record key [26], which also gives the creation time of the parent of each reply. The hour-of-day profile uses the four days with complete hourly coverage (November 28 and 29 and December 3 and 4, 2024; 10.6 million posts and replies), and the delay distribution uses 5.8 million replies with delays between 0 and 48 h. The second source is the public Stack Exchange data dump [27] for three English-language question-and-answer sites (Money, Law, and Workplace). Questions, answers, and comments count as posting events, and delays run from a post to each comment on it, truncated at 48 h. These sites are not microblogs, so we use them as an independent check on the daily cycle and not as a model of the target platform.

The three sources run on different clocks, which limits what can be tested. All simulated agents share one local clock. The Bluesky records are in UTC, but the platform's users are spread over many time zones, so its daily profile is both flattened and shifted. The Stack Exchange timestamps were converted to US Eastern time on the assumption that most users of these sites are in North America, which is only approximately true. The data can therefore test whether a 24-hour modulation exists and how strong it is, but not its phase or shape. We accordingly compare the daily cycle with measures that do not depend on phase: the relative amplitude of the first daily harmonic (twice the modulus of the 24-hour Fourier component divided by the mean), the ratio of the busiest to the quietest hour, and the largest Pearson correlation over circular shifts of the profile ($r^*$). Reply delays are compared through their median, the share within five minutes, and $D$.

@@TABLE:public@@

@@TABLE:publicsim@@

[[Pending (Study 4 on the main network). Describe Tables XI–XII and Fig. 5: IPP's diurnal amplitude against the Q&A sites (0.46–0.58) and Bluesky (0.31); phase-free similarity for IPP against the baselines, including rate-matched ones; over-modulation (busiest/quietest ratio against 2.7–3.8); that aligned correlations with the Q&A sites are weak because they peak in working hours while the personas peak in the evening, so the evening phase is not supported; reply delays against Bluesky (median 0.22 h, 37.1% within five minutes) and against the Q&A sites (4.3–5.9 h); and what the fast-stimulus variant changes.]]

@@FIG:public@@

Study 4 therefore answers RQ1 more cautiously than Study 1. Against public records, the IPP scheduler produces a daily modulation that the baselines cannot, but it overstates its depth, its phase cannot be tested with these data, and its replies are too slow for Bluesky. Because the speed comparison in Study 2 depends on the simulator's time scale, the difference of about one hour in $t_{50}$ should be read as a statement about the simulated system, not as an estimate for a real platform. Neither the depth of the daily cycle nor the delay scale was calibrated to these data; calibrating them is the obvious next step.

# DISCUSSION

## Implications for Decision Makers

For campaign planners and platform operators who use simulation to pre-test seeding plans, the results suggest framing the decision around the objective rather than asking which strategy is better in general (Table XIII). If the goal is the largest expected number of adopters, concentrating on a few prominent accounts is favored in this setting. If the campaign is time-sensitive, as with a product launch or a public-safety announcement, or if the outcome has to be predictable, spreading the message across many ordinary accounts is favored. The comparison across schedulers adds a caution: a simulator that polls its agents would have shown the same ranking but a speed penalty for concentration up to four times larger, which could tip a decision that hinges on speed. Because all of these results come from synthetic networks and assumed parameters, they are hypotheses for field testing, not prescriptions.

@@TABLE:decision@@

## Contributions to Research

The work contributes to research in three ways. First, the simulator separates two roles that LLM-agent simulators usually combine. The language model is used for a judgment it can plausibly make, how strongly a situation motivates a persona to post, while timing is left to a point process whose properties are well understood. This gives an explicit link between a model's output and a rate parameter and makes the temporal assumptions open to inspection and testing, which is not possible when timing is implicit in the loop.

Second, the way timing is modeled affects the conclusions. Because action times emerge from agent states, the simulator produces a daily cycle that polling and homogeneous schedulers cannot, and it generates reactive cascades without a prescribed excitation kernel. More importantly for decision support, replacing the event-driven scheduler with polling or a homogeneous process left the ranking of seeding strategies unchanged but altered the estimated trade-off several-fold. The stability result of Section III-E is narrower: under the exposure rule, persona gains, and daily profile used here, the additive intensity needs an explicit saturation to remain finite.

Third, the seeding results qualify the debate about influencers. Under an equal exposure budget, concentrating on influencers produced more engagement on average, consistent with the view that high-degree accounts matter [22], while distribution produced faster and more predictable diffusion, in the spirit of the argument that many ordinary users can carry a cascade [21]. The two positions need not conflict once the objective (scale or speed) and the need for predictability are separated, and the advantage of influencers depends on a heavy-tailed follower distribution [[(confirm with the random-network result)]].

## Limitations and Future Research

Several limitations bound these conclusions. The most important is the lack of calibrated trace data from a target platform. Study 1 relies on references we specified, and Study 4 compares uncalibrated output with public Bluesky and Stack Exchange records. The results show that the scheduler produces a daily modulation that the alternatives cannot, not that it matches any platform in level, phase, or reply speed. Several design choices that the specification leaves open, such as the shape of the daily profile, the emotion model, the surrogate coefficients, and the recency weight, were set by us, and the recency weight was chosen so that reply delays would be on a plausible scale. This makes the reported fit optimistic as a test of out-of-sample validity. A confirmatory evaluation would calibrate on one part of a real trace and test on a held-out part.

Second, the system operates close to criticality, so effect sizes are fragile even where their signs are stable; the sensitivity analysis varies parameters one at a time and over one two-dimensional grid and does not cover all interactions. Third, the networks are synthetic. Real networks have community structure, homophily, and degree distributions different from ours, and the community network used here is only a first step. Fourth, the LLM oracle is a static table. It never sees the text of a message or the history of an agent, so it cannot capture effects of message wording or of relationships, and its ratings depend somewhat on batch context and considerably, in level, on the choice of model. Finally, reply delays are too long. A single exponential stimulus cannot produce the minute-scale replies typical of Bluesky, while the question-and-answer sites reply more slowly than the simulator, so the delay scale has to be calibrated for each platform; the two-time-scale stimulus in Section IV-F is one way to do this.

Future work can proceed in three directions: confirmatory validation against real traces, a broader analysis of parameter interactions and network models, and richer oracles that are queried during the simulation with the full context of an agent, including the content it has seen and its own history.

# CONCLUSION

This study asked whether the timing of LLM agents in a simulated social platform should come from a polling clock or from a stochastic process driven by the agents' states, and what difference the choice makes for a campaign decision. We specified and evaluated a simulator in which an oracle, rule-based or LLM-rated, supplies the strength of an agent's motivation and an inhomogeneous Poisson process supplies the timing. The simulator reproduces a daily cycle, both in stylized form and in public Bluesky and Stack Exchange records, that homogeneous and periodic schedulers cannot. In an equal-budget comparison, concentrating a campaign on influencers raised the expected number of adopters, while distributing it across ordinary users made it faster and more predictable. The ranking held under every scheduler, every oracle [[and every heavy-tailed network]], but its size depended on how timing was modeled. The evidence is limited by the lack of calibration to real traces, by reply delays that are too slow for a microblogging platform, by manually chosen parameters, and by the dependence of the scale advantage on the network. We provide the simulator, the rating tables, and the evaluation code so that these gaps can be addressed in further work.

@@H1PLAIN:APPENDIX A@@

@@H1PLAIN:SIMULATION SETTINGS AND ASSUMPTIONS@@

Table XIV lists the global parameters. Those that the design does not determine are assumptions of this instantiation. The assumed references of Study 1 are defined as follows. The reference daily profile is proportional to $0.15 + \phi(h; 13, 1.6) + 1.6\,\phi(h; 21.5, 2.0)$, where $\phi(h; \mu, s)$ is a Gaussian bump in hour of day $h$ centered at $\mu$ with standard deviation $s$ hours, wrapped around midnight and evaluated at the middle of each hour. The reference delay distribution is log-normal with median 0.5 h and log-scale standard deviation 1.6, truncated at 48 h.

@@TABLE:params@@

@@H1PLAIN:APPENDIX B@@

@@H1PLAIN:INTENSITY ORACLE INSTRUCTION@@

Each rating table was produced by giving the model the instruction below, followed by 160 items, each describing a persona and a situation in the form shown in the second paragraph. The items were filled in programmatically from the coarse state.

Instruction: You are one independent rater for a simulation study. Each of the 160 items describes a virtual social-media user (persona) and their current situation. For each item, act as the user's behavior controller and rate on a real-valued scale from 0.0 to 5.0 the urge (Intensity) this user feels, within the next hour, to write a new post or leave a comment on the social networking service (SNS). Use one decimal place. Judge each item on its own content; use the full range where appropriate. Do not write code, formulas or scripts to compute scores; judge each item yourself. Return only a JSON object that maps each item identifier to its rating.

Item: Persona: [persona description, for example "a lurker who reads much more than they write and rarely posts"]. Time of day: [period]. Current emotion: [emotion]. Timeline update: [n] posts on topics of interest appeared in the feed within the last hour (the latest concerns a topic of [low / medium / high] interest). Notifications: [none / present (someone replied to or reshared their content)].

@@H1PLAIN:DATA AND CODE AVAILABILITY@@

The supplementary archive contains the complete simulation and analysis code for all studies, the Hawkes fitting routine, the seven LLM rating tables with the raw model responses and batch assignments, the result files, and a single script that reproduces every table and figure. The simulator reproduces the Study 4 archive submitted with the first version of this work exactly. The archive will be deposited in a public repository upon acceptance. The public datasets are cited as [25]–[27].

@@H1PLAIN:ACKNOWLEDGMENT@@

Use of generative AI: Large language models are part of the method of this study. Claude Sonnet 5.5, Gemini 3.5 Flash, and GPT-5.6 Terra, accessed through an API, rated the states of the intensity oracle (Section IV-D and Appendix B). In addition, an AI assistant (Claude, Anthropic) was used to implement the simulation code, to run the analyses, and to draft and edit the manuscript. The author reviewed and edited all content and takes full responsibility for the published work.
