---
title: "Shared Signals, Shared Stealth: A Game-Theoretic Model of Coordinated Attacks and Two-Tier AI Screening on LLM Platforms"
---

Ook Lee

Department of Information Systems, Hanyang University, 222 Wangsimni-ro, Seongdong-gu, Seoul 04763, Republic of Korea

Corresponding author: Ook Lee (ooklee@hanyang.ac.kr)

Submitted to the *Annals of Operations Research* special issue "Collaborative Intelligence in Operations Research: Models, Methods, and Applications"

**Abstract**

Large language model (LLM) platforms protect themselves with layered AI screening. A cheap machine-learning classifier produces a first-tier signal over a window of traffic, and an expensive LLM-based guardrail runs only when that signal crosses a threshold. Because identities are cheap, the signal often pools traffic that the platform cannot attribute to individual senders. We develop a game-theoretic model in which the platform chooses its screening threshold and the granularity of its signal, and many attackers choose how many prompts to send. Under pooled detection, each attacker's volume raises the detection probability of every attacker, so independent attackers overuse their shared stealth while a coordinated group does not. When detection is steep at the attackers' equilibrium volume, harm falls as independent attackers multiply, and a platform that commits to its rule should screen less. Per-account detection is precise but lets one operator dilute detection across accounts. Pooled detection is noisier and congests all users, but makes attackers expose one another. Trace-driven simulations on 634,000 prompts from a public LLM service show that pooling beats per-account detection against coordinated campaigns above a size that rises with traffic, from 2 accounts at the service's scale to about 50 at 256 times that traffic. *Intelligence:* the screening system combines a learned classifier with an LLM guardrail, and its design is calibrated and tested on real traffic. *Collaboration:* the paper models coordination among multiple strategic agents and compares decentralized (per-account) with centralized (pooled) detection.

**Keywords:** Game theory; Multi-agent coordination; Security games; Inspection games; AI guardrails; Large language models

# 1. Introduction

Most commercial large language model (LLM) services screen prompts with a guardrail, an auxiliary model that checks whether a prompt is trying to push the main model past its safety training (Inan et al., 2023). The attacks a guardrail has to stop range from hand-written jailbreaks to automatically optimized suffixes and to instructions planted in content that the model reads later (Chao et al., 2023; Greshake et al., 2023; Perez & Ribeiro, 2022; Wei et al., 2023; Zou et al., 2023). Guardrails are accurate, but they are not cheap. They run on the same accelerators as the model they protect, so every prompt they screen delays answers that legitimate users are waiting for. Platforms therefore screen selectively. A cheap first-tier signal, such as the number of lexically suspicious prompts in a window of traffic, decides when the expensive guardrail runs.

This paper treats the design of that gate as an operations research problem. A platform must allocate scarce screening capacity across its traffic: more screening deters attacks but congests the service, and attackers adapt to whatever rule the platform sets. The problem therefore combines elements of inspection games, congestion pricing, and strategic interaction among many agents. Our main argument is that the most consequential setting of the gate is one that has received little attention, namely its granularity, or the level at which the first-tier signal is computed.

Three features of LLM platforms shape the gate. First, attacks on LLMs are query-intensive. Because the model samples its output, a prompt that fails once may succeed on a later try, and automated attacks exploit this by sending many variants of a request. Iterative attacks refine a prompt over dozens of queries (Chao et al., 2023; Mehrotra et al., 2024), and best-of-N attacks resample randomly perturbed prompts until one gets through, with success rising steadily in the number of attempts (Hughes et al., 2024). Much commercially motivated misuse is also measured in volume rather than in a single answer. Content farms and covert influence operations need text at scale (OpenAI, 2024), and model-extraction and distillation campaigns need many answered queries (Carlini et al., 2024; Tramèr et al., 2016). The number of attempts is therefore a strategic choice in LLM attacks generally, not only in denial-of-service attacks. Second, the guardrail shares hardware with the model it protects, so screening costs legitimate users latency as well as false alarms. Third, identities are cheap. With API keys, free tiers, and rotating proxies, a platform often cannot tell whether traffic comes from one operator or from many.

Our starting point is a property of the gate that existing models do not capture: the first-tier signal is computed over traffic that the platform cannot attribute to a sender. One operator with cheap keys and proxies can pass as many users, while many unrelated users can look like a single burst. The signal therefore responds to the combined volume of everyone who happens to be attacking at that moment. Existing theory assumes the opposite. Models of inspection and auditing (Avenhaus et al., 2002; Townsend, 1979), Stackelberg security games (Korzhyk et al., 2011), and adversarial or strategic classification (Dalvi et al., 2004; Hardt et al., 2016) all let detection depend on each adversary's own action. We ask what changes when detection depends on aggregate action instead, and how a platform should design its screening in response.

When the detector links attackers to one another, three things follow.

*Stealth becomes a shared resource.* Each attacker's volume raises the detection probability that every attacker faces, so attackers impose a cost on one another. Independent attackers ignore this cost and overuse their shared stealth, whereas a coordinated group, such as one operator running many accounts, takes it into account. What matters for the threat is therefore how many attackers act together, not how many there are, and harm can even fall as independent attackers multiply.

*Commitment can backfire.* A standard result in inspection and security games is that a defender who commits to a rule screens more, and does better, than one who reacts (Korzhyk et al., 2011; Kydland & Prescott, 1977). Under aggregate detection this result can fail: a committed platform that faces many independent attackers should screen *less*. The reversal and the fall in harm turn out to be the same phenomenon. For any detection technology, both occur exactly when detection is steep at the attackers' equilibrium volume. With the benign traffic we measure, this condition holds under strict screening thresholds.

*Detection granularity is a design decision.* The level at which a platform computes its first-tier signal decides how detection is shared among the accounts of one operator, among unrelated attackers, and between attackers and the legitimate users who wait whenever an alarm sends traffic to the guardrail. Per-account detection is precise, but an operator can spread its volume across accounts and keep each one under the radar. Harm then grows linearly with the number of accounts, and the price of an account is the only brake on how far a campaign can scale. Pooled detection is noisier, and when it fires it delays every user rather than a single account, but it makes attackers trigger detection for one another. In the stylized model, pooling is optimal only against campaigns of intermediate size: small campaigns are better caught account by account, and very large ones flood the pooled signal. On measured traffic the lower boundary holds and rises with platform scale, but the upper boundary disappears, because a realistic first tier cannot hold per-account harm below the flooding level. Granularity therefore belongs next to identity policy and liability as an instrument of platform security, and it interacts with both. Indirect prompt injection, in which attacks arrive through content that legitimate sessions read, changes the advice once more. Growing traffic eventually floods every first-tier signal, so the only defense that works at any scale is to quarantine poisoned sources and make credible sources costly. Injection stops once a source costs more than a threshold set by the guardrail's recall.

The setting is a natural instance of collaborative intelligence, in two senses. First, screening is a joint product of several decision-makers: a learned classifier produces the first-tier signal, an LLM guardrail makes the final call, and human operators decide the rule that links the two, including whether to commit to it in advance. Our results show how that rule should depend on traffic, on the guardrail's accuracy, and on the cost that screening imposes on users. Second, the adversary is itself a multi-agent system. Attackers can act independently or be coordinated by a single operator, and the platform can detect in a decentralized way, account by account, or in a centralized way, over pooled traffic. The interaction between these two forms of coordination, one among attackers and one in the detector, drives every result in the paper.

These results translate into concrete advice for platform managers. A large platform should compute its first-tier signal per account as the first line of defense and add a pooled layer aimed at coordinated campaigns above a certain size. That size grows with traffic and with the cost of platform-wide alarms. A small service does better to pool from the start. Account and identity controls should be treated as complements to screening, because under per-account detection they are the only limit on how far a campaign can scale. Committing to aggressive screening rules makes sense against a single or coordinated adversary, but not when many independent attackers share the signal. In agentic products, the identity controls that matter shift from senders to content sources.

We derive these results from a model in which a noisy first-tier signal gates a costly second-tier guardrail and attackers choose how many prompts to send. The single-attacker version is our baseline. Its main properties, that commitment raises screening and that an informative signal deters, follow familiar logic, and we claim no novelty for them. The baseline is useful because it gives closed forms that make the aggregate-signal results easy to follow. Section 8 shows that the main results survive two features of real attacks that the baseline leaves out: attackers who disguise their prompts as well as choosing how many to send, and attackers who spread a campaign over many windows. Under aggregate detection, disguising a prompt from the first tier helps every attacker who shares the signal, so independent attackers under-invest in stealth just as they over-invest in volume. Section 8.4 then turns to indirect prompt injection.

To connect the model to practice, we measure its key parameter, the noise in the first-tier signal, at both levels of granularity. We train a lexical first-tier detector on in-the-wild jailbreak prompts and apply it to 633,708 user prompts from 52,524 hashed IP addresses of a public LLM service. In 15-minute windows of about 90 prompts each, pooled noise amounts to about nine attack prompts. This is 9 to 18 times the noise at the account level, and it grows with traffic at an elasticity of about 0.6. A uniform calibration of the model to these values places the range in which pooling pays at coordinated campaigns of 13 to 34 accounts.

We do not rest our design advice on this stylized calibration. In Section 10 we rebuild the first-tier detector, inject simulated campaigns into the measured WildChat traffic, and let attackers best-respond to detectors built from the empirical signals rather than from uniform approximations. The simulations confirm the model's central prediction. Per-account detection does better against small campaigns and pooling against larger ones, and the boundary between the two rises with platform traffic, from 2 accounts at the service's own scale to 22 at 64 times its traffic and 51 at 256 times (Fig. 1). The simulations also correct the stylized numbers. Pooling begins to pay much earlier than the uniform calibration implies, and it is still ahead against campaigns of 200 accounts, because a realistic first tier cannot push per-account harm below the flooding level.

**Contributions.** The paper makes one central claim: detection granularity is a design decision, because the level at which a platform computes its first-tier signal determines whether attackers dilute detection or impose it on one another. Around this claim we make four contributions.

1. *Game-theoretic models of security and inspection.* We introduce a detector that aggregates across adversaries. We show that aggregation turns stealth into a common-pool resource among attackers and overturns the value of commitment under a sharp condition that holds for any detection technology.
2. *Multi-agent decision-making.* We characterize how coordination among adversaries, rather than their number, determines the threat, and how the defender's choice between decentralized and centralized detection interacts with that coordination. Prior work on interdependent security studies interdependence among defenders (Kunreuther & Heal, 2003; Varian, 2004); we study the reverse case, an interdependence among attackers that the defender's own detection technology creates.
3. *Design of AI screening systems.* Work on LLM defenses has focused on how accurate guardrails are. We treat the architecture of a two-tier AI screening pipeline, and in particular the granularity of its first tier, as an operational design problem, and we derive concrete rules for choosing it.
4. *Data-driven calibration and validation.* We measure the signal noise that determines which architecture is optimal on real LLM traffic and test the model's design predictions in trace-driven simulations.

Under pooled detection, the attackers' game has the structure of a Cournot market, and we use that structure explicitly (Section 5). What is new is that the defender designs the market the attackers face, through its screening threshold and through the level at which it computes its signal.

The rest of the paper is organized as follows. Section 2 reviews related work. Section 3 presents the players and the screening model, and Section 4 analyzes the single-attacker baseline. Sections 5 to 7 study many attackers, the reversal of commitment, and detection granularity. Section 8 tests the robustness of these results and extends them to indirect prompt injection. Section 9 measures first-tier noise on WildChat, and Section 10 tests the granularity predictions in trace-driven simulations. Section 11 draws out managerial implications, and Section 12 concludes.

# 2. Related work

Our work draws on game-theoretic models of security and inspection, on models of multi-agent interaction and congestion from operations research and economics, and on the technical literature on attacks against LLMs. We review each in turn.

**Multi-agent interaction through a shared detector.** In multi-agent decision problems, agents often interact only through an aggregate, such as total output in a Cournot market or total load on a congested resource. Such aggregative games have well-understood comparative statics (Acemoglu & Jensen, 2013), and many of them admit a potential function (Monderer & Shapley, 1996). The aggregate in our setting is created by the defender: a pooled detector makes each attacker's payoff depend on the combined volume of all attackers. Coordination then has a precise meaning. A coordinated group internalizes the effect of its members on the shared detection probability, while independent attackers do not, and the defender can shape this interaction by choosing whether to detect in a decentralized way, account by account, or in a centralized way, over pooled traffic.

**Attacks on LLMs and layered defenses.** A large technical literature documents attacks on aligned LLMs, from manual jailbreaks and prompt injection (Perez & Ribeiro, 2022; Shen et al., 2024; Wei et al., 2023) to automated attacks that optimize suffixes or refine prompts over many queries (Chao et al., 2023; Hughes et al., 2024; Mehrotra et al., 2024; Zou et al., 2023), and to indirect injection through content that the model reads (Greshake et al., 2023). Benchmarks measure how well models and defenses withstand these attacks (Chao et al., 2024; Debenedetti et al., 2024; Zhan et al., 2024), and guardrails are usually evaluated by their accuracy (Inan et al., 2023). Deployed defenses pair lightweight input classifiers with model-based guardrails (Inan et al., 2023; Sharma et al., 2025), which is the two-tier structure we model. We take guardrail accuracy as given and focus on what this literature leaves open: how the screening pipeline should be configured when attackers adapt to it, and in particular how finely its first tier should aggregate traffic.

**Sybil attacks and coordinated abuse.** When identities are cheap, a single adversary can present many of them and undermine any defense that counts on one identity per participant (Douceur, 2002). Defenses against Sybil attacks typically try to bound the number of identities an adversary can create or to link identities controlled by the same operator (Yu et al., 2006). Our model shows that the choice of detection granularity interacts directly with this problem. Under per-account detection the cost of an identity is the only limit on how far a campaign can scale, whereas pooled detection caps the returns to additional identities by making them raise one another's detection probability.

**Adversarial classification and security games.** Much of the computer science work in this area models a classifier that commits to a rule and an adversary who responds to it (Brückner & Scheffer, 2011; Dalvi et al., 2004; Hardt et al., 2016). In Stackelberg security games, defenders commit to randomized patrols (Korzhyk et al., 2011), and Korzhyk et al. give conditions under which the defender's Stackelberg and Nash strategies coincide. In all of these models, detection depends on each attacker's own action. In ours, it depends on the attackers' combined action. That single change produces free-riding among attackers and a reversal in which the committed defender screens less than the discretionary one. Our single-attacker baseline follows the standard commitment logic (Kydland & Prescott, 1977; Schelling, 1960; von Stackelberg, 1934), and we do not count it as a contribution. When the follower observes the leader's action only with noise, the value of moving first can shrink or vanish (Bagwell, 1995), and the equilibria of such games have a delicate structure (Güth et al., 1998; Maggi, 1999; van Damme & Hurkens, 1997). Formally, aggregate detection turns the attackers' game into an aggregative game, which becomes a linear Cournot game under uniform noise. The general results in Section 8 draw on the comparative statics of this class of games (Acemoglu & Jensen, 2013).

**Inspection, auditing, and enforcement.** Inspection games pit a monitor with limited verification capacity against a potential violator (Avenhaus et al., 2002). Under costly state verification, a principal chooses when to verify a report, and optimal contracts use randomized audits (Mookherjee & Png, 1989; Townsend, 1979). Becker (1968) showed that deterrence comes from the probability and the severity of punishment together. Later work finds that unpredictable enforcement can deter more effectively than predictable enforcement (Lazear, 2006) and characterizes optimal random crackdowns when violators react to enforcement intensity (Eeckhout et al., 2010). Our model belongs to this tradition and adds two features to it: a monitor whose verification congests innocent users, and a first-tier signal that aggregates across violators. Closest in spirit is work in which the number of offenders changes each offender's chance of being caught (Bar-Gill & Harel, 2001; Sah, 1991). In those models offenders crowd a fixed enforcement capacity, so more offending lowers the expected sanction. Aggregate detection reverses the sign: more offending raises the detection probability that every offender faces.

**Economics of information security.** A substantial literature studies investment in protection and detection (Cavusoglu et al., 2005, 2008; Gordon & Loeb, 2002) and explains why security is hard to supply when incentives are misaligned (Anderson, 2001). Related work examines information sharing among firms (Gal-Or & Ghose, 2005), paths to compromise (Ransbotham & Mitra, 2009), liability for software security (August & Tunca, 2011), and enforcement against attackers relative to user precautions (Png & Wang, 2009). In this literature the interdependence is among defenders, who under-invest because they benefit from one another's protection (Kunreuther & Heal, 2003; Varian, 2004). We study the reverse case, in which the defender's detection technology creates an interdependence among attackers, and ask how the defender should design that technology to exploit it. Cavusoglu et al. (2009) show that a detector's operating point on its ROC curve should be set jointly with the other security technologies it works alongside. We take the guardrail's operating point as given and focus on the first-tier screening rule.

**Content moderation and congestion pricing.** Platforms pay to screen user content, and recent work examines how revenue models and detection technology shape moderation (Liu et al., 2022). Two differences between guardrail screening and content moderation drive our results: screening draws on the same capacity that serves users, so its cost takes the form of congestion, and adversaries can multiply their identities at little cost. Pricing congestible resources is a classic problem in computing and operations (Mendelson, 1985; Naor, 1969). Our model includes a per-prompt price, which would both deter attackers and, by reducing legitimate demand, lower the load on which screening is layered. We set the price to zero in this paper and leave its joint design with screening to future work.

# 3. Model

## 3.1 Players, objectives, and scope

**Defender.** The platform runs a two-tier screening pipeline. A cheap first-tier detector, such as a lexical classifier, scores incoming prompts, and the platform aggregates its output into a signal over a time window. When the signal crosses a threshold, the platform sends the window's traffic to a second-tier guardrail, an accurate but costly model that blocks the malicious prompts it recognizes. The guardrail shares accelerators with the inference service, so screening delays legitimate users. The platform chooses the threshold and the level at which the signal is computed.

**Attackers.** Attackers want harmful outputs at scale. Each successful malicious prompt is worth a fixed amount to them, which fits spam, phishing, and influence campaigns that need text in volume, distillation and extraction campaigns in which every answered prompt is a training example, and resellers of jailbroken access. Attackers can open accounts and rotate IP addresses at a cost, so the platform cannot reliably tell one operator from many. Attackers know the platform's screening rule and choose how many prompts to send. In the baseline, the content of those prompts (paraphrases, encodings, role-play framings, or optimized suffixes) is folded into how visible each prompt is to the first tier and how likely the guardrail is to stop it. Section 8.2 lets attackers choose both. We allow attackers to act independently or to be coordinated by a single operator, and the platform does not know which.

**Out of scope.** We do not model an attacker who needs only one success, for instance to extract one specific secret. Such an attacker's payoff is concave in successes, and it stops as soon as it succeeds. A handful of attempts keeps the first-tier signal close to its benign level, so whether such an attacker is stopped depends on the guardrail's recall rather than on the gate. The gate matters for attacks at scale, because those are the attacks that move the signal. We also do not model attacks on the guardrail's availability as such.

## 3.2 Screening environment

In each inspection window, a platform serves a mass $N$ of legitimate prompts, and a single attacker may send a volume $a \ge 0$ of malicious prompts in the same window (Sections 5 to 7 allow for several attackers). The platform observes a first-tier signal $S = a + \varepsilon$, where $\varepsilon$ is benign noise distributed uniformly on $[0, w]$, and sends the window to the second tier if $S$ exceeds a threshold. We parameterize the threshold by $\alpha \in [0,1]$, the probability that a window without an attack is screened, so that the threshold equals $w(1-\alpha)$. An attack of volume $a$ then triggers screening with probability

$$\beta(a;\alpha) = P\big(a + \varepsilon > w(1-\alpha)\big) = \min\{1,\ \alpha + a/w\}. \qquad (1)$$

Detection rises linearly in volume at rate $1/w$, so $w$ measures how noisy the signal is. As $w \to \infty$, the signal carries no information and screening becomes uniformly random with probability $\alpha$. We use the uniform specification because it keeps detection linear in volume and gives closed forms. Section 8.1 drops it.

In a screened window, the second tier blocks each malicious prompt with probability $r \in (0,1)$, its recall. The expected mass of successful malicious prompts is then

$$Q = a\,[1 - r\beta(a;\alpha)]. \qquad (2)$$

Screening also flags some legitimate prompts by mistake, at an expected cost $\varphi$ per screened legitimate prompt, where $\varphi = mf$ for a false-positive rate $f$ and a loss $m$ per wrongful flag. Because attack windows are rare, we treat the screening burden as driven by the benign screening probability $\alpha$. Screening draws on shared capacity and delays legitimate users, and the marginal delay grows with the load already in screening (Mendelson, 1985). Let $\ell \in [0,1]$ be the share of legitimate traffic screened in a window, and let $q(t) = N(1 - t/\nu)$ be legitimate demand at a per-prompt price $t$. The platform's capacity cost is

$$C(\alpha, t) = q(t)\left[\tfrac{\kappa}{2}\alpha^2 + \varphi\alpha\right], \qquad (3)$$

where $\alpha = E[\ell]$. The expression is exact when the screened share stays near its mean in every window. When screening arrives in lumps, short-run delay adds a cost $q(t)(\gamma/2)\mathrm{Var}(\ell)$ with $\gamma \ge 0$. Lumpiness matters only when we compare detection designs in Section 7, so we set $\gamma = 0$ everywhere else.

The attacker values each successful malicious prompt at $v$ and incurs an effort cost of $(c/2)a^2$, which captures the rising cost of accounts, proxies, or compute. The attacker's payoff is

$$U(a;\alpha,t) = va\,[1 - r\beta(a;\alpha)] - \tfrac{c}{2}a^2 - ta. \qquad (4)$$

The attacker's choice $a$ is best read as a number of attempts, each a distinct prompt.

The platform maximizes profit. Its revenue from legitimate usage is $tq(t)$. Payments by attackers are small by comparison, and we ignore them. Each successful malicious prompt costs the platform $h$ through liability, remediation, and lost reputation, while the social harm is $H \ge h$, and we write $\theta = h/H$. Users bear the screening cost $C$ first, as delay and wrongful flags. It reaches the platform through lower willingness to pay and through churn, so we let the platform internalize a share $\lambda \in (0,1]$ of it. The platform's profit is

$$\Pi(\alpha, t) = tq(t) - hQ(\alpha, t) - \lambda C(\alpha, t), \qquad (5)$$

where $Q(\alpha,t)$ is the mass of successful prompts when the attacker best-responds. A social planner counts the full harm $H$ and the full screening cost, treats revenue as a transfer, and includes the deadweight loss $Nt^2/(2\nu)$ created by a price above marginal cost, where $\nu$ is the choke price. The planner's loss is $\Lambda(\alpha,t) = HQ(\alpha,t) + C(\alpha,t) + Nt^2/(2\nu)$, and the attacker's payoff does not enter social welfare. Throughout the paper we set $t = 0$, so that $q(0) = N$.

For a given price, maximizing profit is equivalent to minimizing $(h/\lambda)Q + C$, so the platform behaves like a planner who values a successful attack at $h/\lambda$ instead of $H$. To keep notation light, we write the platform's loss as $L(\alpha) = hQ(\alpha) + C(\alpha)$, with $h$ understood as $h/\lambda$. Setting $h = H$ recovers the planner's problem. Private and social objectives thus differ only through the ratio $\theta/\lambda$, which we examine in the Remark in Section 4.

## 3.3 Timing and assumptions

We study two timing regimes. Under *commitment*, the platform chooses $(\alpha, t)$ first, and the attacker observes the policy before choosing $a$. Under *discretion*, the platform cannot commit, so $\alpha$ and $a$ are chosen simultaneously, each a best response to the other. Discretion describes a platform that tunes its rule to its current belief about what the attacker is doing. Commitment becomes possible when the rule is built into an automated system that operators do not override, when thresholds are published as service terms, or when the platform has a reputation for keeping to its policy. We interpret the window as one stage of a longer campaign. Section 8.3 shows that an attacker who can spread its volume across many windows faces the same problem, with $c$ reinterpreted.

Let $D = 2vr + cw$. In Sections 4 to 6 we assume (a) $\alpha \le \alpha_{\max} \equiv 1 - v/D$ and (b) $cw \ge 2v(1-r)$, which together ensure that the attacker never wants to send so much that detection becomes certain. We also assume (c) that the attacker's optimal volume is positive and the platform's optimal screening intensity is interior. Section 7 relaxes these assumptions and treats saturated detection explicitly.

# 4. Baseline: a single attacker

With one attacker, the model reproduces two familiar properties that follow from Stackelberg leadership and inspection games. A platform that commits to its rule screens more than one that re-optimizes, and a more informative first-tier signal has deterrent value of its own. We state them briefly here; Appendix A gives the proofs. What the rest of the paper needs from this section are the closed forms behind these results and the benchmark they set for the reversal in Section 6.

**Proposition 1 (attacker's best response).** *At $t = 0$, the attacker sends $a^* = As$, and the mass of successful malicious prompts is $Q^* = Gs^2$, where $s = 1 - r\alpha$, $A = wv/D$, and $G = wv(cw + vr)/D^2$.*

**Proposition 2 (commitment raises screening).** *A platform acting with discretion screens at $\alpha^N = \max\{0, g(hrA)\}$, and a committed platform screens at $\alpha^S = \max\{0, g(2hrG)\}$, where $g(x) = (x - N\varphi)/(\kappa N + rx)$ is increasing. Since $2G > A$, $\alpha^S \ge \alpha^N$, with strict inequality whenever $\alpha^S > 0$.*

Heavier screening and a better guardrail shrink the attack, while a noisier signal enlarges it by giving the attacker more room to hide. A platform acting with discretion takes the attack as given when it sets $\alpha$, whereas a committed platform anticipates the attacker's response. Only the committed platform therefore counts deterrence among the returns to screening, and this is why it screens more.

Tables 1 and 2 give the magnitudes. Commitment raises screening from 0.22 to 0.43 and cuts attack volume by 18.0%. Because the extra screening is itself costly, however, the platform's loss falls by only 6.8%, far less than the 32.8% drop in successful malicious prompts. All entries in Table 2 follow directly from Propositions 1 and 2.

Table: Table 1. Parameters of the illustrative example (normalized units).

| Parameter | Value | Interpretation |
|:--|:--|:--|
| $v$, $c$ | 2, 1 | Attacker's value per success; effort-cost parameter |
| $w$ | 10 | Width of benign noise in the first-tier signal (measured: 9.1; Section 9) |
| $r$ | 0.71 | Second-tier recall: share of 200 randomly drawn JailbreakHub jailbreak prompts flagged "Unsafe" by Qwen3Guard-Gen-0.6B (142/200; 95% Wilson interval 0.64–0.77) |
| $N$, $\kappa$ | 100, 0.02 | Legitimate prompts per window; congestion parameter ($\kappa N = 2$) |
| $\varphi$ | 0.005 | Cost per screened legitimate prompt ($m = 0.05$, $f = 0.10$) |
| $h = H$, $\nu$ | 1, 100 | Liability and social harm per success; demand choke price |

Table: Table 2. Discretion versus commitment (screening only, $t = 0$).

| Outcome | Discretion | Commitment | Change |
|:--|--:|--:|--:|
| Screening intensity $\alpha$ | 0.218 | 0.432 | +0.214 |
| Attack volume $a$ | 1.317 | 1.080 | −18.0% |
| Successful malicious mass $Q$ | 0.990 | 0.666 | −32.8% |
| Attacker payoff | 1.114 | 0.749 | −32.8% |
| Platform loss $L$ | 1.147 | 1.068 | −6.8% |

The value of the first-tier signal lies in deterrence.

**Proposition 3 (value of an informative signal).** *Fix $\alpha$. Harm $Q^*$ increases with the noise width $w$ and converges to $v(1-r\alpha)^2/c$, the harm under purely random screening at intensity $\alpha$, as $w \to \infty$. When $\alpha^S$ is interior, it also increases with $w$.*

As the signal becomes noisier, harm under commitment rises toward its level under random screening, and the platform makes up for the weaker signal by screening more. At the parameters of Table 1, halving the noise width from 10 to 5 lowers the platform's loss by 17%.

**Remark (private and social incentives).** The platform screens at intensity $g(2(\theta/\lambda)HrG)$, and the planner at $g(2HrG)$. Because $g$ is increasing, the platform under-screens when $\theta < \lambda$, that is, when its share of the harm is smaller than its share of the screening cost, and over-screens when $\theta > \lambda$. Setting liability so that $\theta = \lambda$ aligns the two (Shavell, 1980). At the parameters of Table 1 with $\lambda = 1$, a harm share of $\theta = 0.5$ leaves the social loss 10% above the optimum when screening is the only instrument, and $\theta = 0.25$ leaves it about 30% above. The distortion can also run the other way. A platform that bears the full harm ($\theta = 1$) but internalizes only half of its users' delay ($\lambda = 0.5$) screens at $\alpha = 0.72$ instead of 0.43, which raises the social loss by 13%. Strict liability alone is therefore not enough when the platform does not bear the cost that screening imposes on its users. Appendix A proves this result.

# 5. Pooled signals and the externality among attackers

When many attackers share a pooled first-tier signal, the signal responds to the total volume they send, so each attacker's volume raises the detection probability that all of them face. Low aggregate volume, or stealth, thereby becomes a common-pool resource shared among the attackers (Hardin, 1968). Every attacker would like the others to hold back while it sends more, and in this way each free-rides on the restraint of the rest (Olson, 1965).

Consider $n$ identical attackers, each choosing a volume $a_i \ge 0$, so that aggregate volume is $X = \sum_i a_i$ and the detection probability is $\beta = \alpha + X/w$. Attacker $i$ earns

$$U_i = va_i\left[1 - r\alpha - rX/w\right] - \tfrac{c}{2}a_i^2. \qquad (6)$$

We set $t = 0$, assume that detection does not saturate, and compare two modes of play. Under *independent* play, the outcome is the Nash equilibrium of this game. Under *coordination*, the group maximizes its joint payoff and splits effort equally, as a single operator controlling all the accounts would. One threshold organizes the results:

$$n^* \equiv 1 + \frac{cw}{rv},$$

which equals 8.04 at the parameters of Table 1. Appendix A gives closed forms and proofs.

**Proposition 4 (free-riding in detection).** *(i) The attackers' game has a unique equilibrium. Independent attackers send more in total than a coordinated group of the same size, approaching twice as much as the group grows, and each of them earns less than it would under coordination. (ii) Under independent play, harm rises with the number of attackers up to $n^*$ and falls beyond it. Under coordination, harm rises with the size of the group. Independent attackers therefore cause more harm than a coordinated group when they are few, and less when they are many.*

Part (i) is a free-riding result. An independent attacker ignores how its own volume raises the detection that everyone faces, so independent attackers together send more than a coordinated group would. As in a prisoner's dilemma, each of them ends up worse off. Part (ii), which concerns harm, is less obvious. Beyond $n^*$, an additional independent attacker raises the detection probability, and so lowers the success probability of every prompt, faster than it adds volume. Total harm falls as a result. A coordinated group does not waste its advantage in this way, and the harm it causes keeps rising with its size.

**Relation to Cournot competition.** Equation (6) is the payoff of a Cournot firm facing the linear inverse demand $P(X) = v(1 - r\alpha) - (vr/w)X$, and harm $Q = XP(X)/v$ is proportional to industry revenue. Read this way, part (i) is the standard comparison of Cournot competitors with a cartel, and part (ii) mirrors the familiar pattern in which revenue in a linear Cournot market first rises and then falls with entry. We borrow this structure and do not claim it as a contribution. What the analogy lacks is a defender. In our model the platform sets the intercept and the slope of the "demand" that attackers face, through its threshold $\alpha$ and through the way it pools the signal, which fixes $w$. Our results on commitment (Section 6) and granularity (Section 7) concern this design problem, which the oligopoly analogy does not address, and Section 8 shows which parts of the structure survive when detection is nonlinear.

Table: Table 3. Independent versus coordinated attackers ($n^* = 8.04$). Columns 2 to 4 are at $\alpha = 0$; columns 5 to 7 use $\kappa = 0.10$.

| $n$ | Volume ratio $X_n/X_n^c$ | Harm, independent $Q_n$ | Harm, coordinated $Q_n^c$ | Commitment $\alpha^S$ | Discretion $\alpha^N$ | Gain from commitment |
|--:|--:|--:|--:|--:|--:|--:|
| 1 | 1.000 | 1.385 | 1.385 | 0.129 | 0.056 | 0.030 |
| 2 | 1.100 | 2.246 | 2.089 | 0.219 | 0.131 | 0.048 |
| 5 | 1.307 | 3.330 | 2.920 | 0.317 | 0.262 | 0.020 |
| 8 | 1.436 | 3.521 | 3.192 | 0.332 | 0.331 | 0.000 |
| 12 | 1.549 | 3.384 | 3.340 | 0.321 | 0.385 | 0.028 |

For a platform, then, the number of attackers says little about the threat. What matters is how many of them act in concert. Many independent sources do not imply that harm scales with their number, whereas a coordinated campaign run across many accounts, as in a Sybil attack, does produce harm that grows with the group. The decline in harm as independent attackers multiply holds only in the unsaturated range, however. Once detection is certain, the externality among attackers disappears and each additional attacker again adds to harm, a range that Section 7 analyzes explicitly. Under uniform noise the decline is also small, about 4% in Table 3. Section 8 shows when it grows and when it vanishes.

# 6. When commitment backfires

Throughout this section we set $\kappa = 0.10$ rather than 0.02, which keeps the equilibria unsaturated for $n$ up to 12.

**Proposition 5 (commitment with independent attackers).** *Against independent attackers who share a pooled signal, a committed platform screens more than a discretionary one when there are fewer than $n^*$ attackers, screens the same at $n^*$, and screens less beyond it. Commitment has positive value except at $n^*$, where its value is zero.*

The intuition turns on how screening changes attacker volume. When attackers are few, screening deters, and the committed platform screens more than the discretionary one. When they are many, a higher $\alpha$ leads independent attackers to cut their aggregate volume sharply. That lower volume in turn reduces the detection probability that the remaining prompts face, offsetting part of what screening gains. A committed platform anticipates this offset and therefore values screening less than a platform that treats volume as given. Commitment still weakly lowers the platform's loss, because a leader can always replicate the discretionary outcome, but its value falls to zero at the point of reversal (Table 3, columns 5 to 7).

Proposition 5 assumes that the platform knows the attackers are independent. A real platform observes $n$ sources and cannot tell whether a single operator stands behind all of them. We therefore let the sources be coordinated with probability $\pi$ and independent otherwise.

**Proposition 6 (when commitment reverses).** *Assume no saturation. (i) Against a coordinated group, the committed platform screens more than a discretionary one, whatever the number of accounts. (ii) With more than $n^*$ sources, the committed platform screens less if and only if the probability $\pi$ that a single operator controls them is below a threshold $\bar{\pi}(n)$, which rises with $n$ from 0 to 1. With $n^*$ or fewer sources there is no reversal. (iii) Under per-account detection, the committed platform screens more for every $n$ and every $\pi$.*

The reversal requires independent attackers who share a signal. A coordinated group already takes into account the effect of its volume on detection, so commitment keeps its usual deterrence benefit against such a group. Per-account detection removes the shared signal altogether, and the reversal goes with it. At the parameters of Table 3, the threshold is $\bar{\pi} = 0.23$, 0.38, and 0.57 at $n = 9$, 10, and 12. The practical implication is direct. A platform facing a dozen sources should commit to less screening than it would choose after the fact, unless it believes it more likely than not that a single operator controls them.

# 7. Detection granularity

A platform can compute its first-tier signal at one of two levels. It can aggregate all traffic in a window (*pooled detection*), as in Sections 3 to 6, or it can compute the signal separately for each account (*per-account detection*). Under per-account detection, the signal for account $i$ is $S_i = a_i + \varepsilon_i$ with $\varepsilon_i \sim U[0, w_A]$, so account $i$ is screened with probability $\min\{1, \alpha + a_i/w_A\}$. Under pooled detection, the signal is $X + \varepsilon$ with $\varepsilon \sim U[0, w_P]$. A pooled signal sums the benign traffic of many accounts, so $w_P > w_A$, and our measurements in Section 9 put the ratio $w_P/w_A$ between 9 and 18.

The two designs also load shared capacity differently. Per-account detection screens a share $\alpha$ of benign accounts in every window, which keeps the screened load close to $\alpha$. Pooled detection screens the whole window at once. The resulting load is lumpy, and the short-run delay it creates raises the cost of pooling by $N(\gamma/2)\alpha(1-\alpha)$.

Suppose $n$ accounts attack. With probability $\pi$ a single operator controls them and sets their volumes jointly; otherwise they belong to $n$ independent attackers. Either way, each account bears an effort cost of $(c/2)a_i^2$.

**Proposition 7 (harm under pooled and per-account detection).** *Fix $\alpha$ and assume no saturation. (i) Under per-account detection, harm is proportional to the number of attacking accounts, whether or not they are coordinated. (ii) Under pooled detection, harm never exceeds $w_P s^2/(4r)$, however many accounts attack, under independent play and under coordination alike. (iii) If the two signals were equally noisy, pooled detection would cause less harm for every campaign of two or more accounts.*

Per-account detection is precise, but an operator with many accounts can exploit it by keeping each account below the radar. Harm then scales with the number of accounts exactly as if the accounts belonged to unrelated attackers. Pooled detection, by contrast, turns each attacker's volume into a cost for the others, so the harm it allows stays bounded however many accounts attack, as long as detection does not saturate. The next result asks whether this advantage outweighs the costs of pooling.

**Proposition 8 (optimal detection granularity).** *Consider the model of this section, with attackers playing their global best responses, and let $n_F$ be the smallest campaign size at which flooding the pooled signal is a best response at every screening intensity. (i) Against a single account, or a campaign small enough that per-account harm stays below pooled harm at every screening intensity, per-account detection yields the lower loss; (ii) pooled detection yields the lower loss for every campaign of size between a threshold $\hat{n}$ and $n_F$; $\hat{n}$ is finite whenever per-account loss exceeds $hw_P/(4r)$ for some campaign smaller than $n_F$, and, for a given $n_F$, it rises (weakly) with the lumpiness cost $\gamma$, strictly when $\gamma > 0$ and the optimal pooled screening intensity is positive, and with pooled noise $w_P$ and falls with account-level noise $w_A$; (iii) very large campaigns saturate or flood the pooled signal (a coordinated operator floods it; if $r \ge 1/2$, independent attackers saturate it in equilibrium once $n > n_{\text{sat}} \equiv (cw_P + rv)/[v(1-r)]$), after which detection is certain, the externality among attackers disappears, and each account causes harm $v(1-r)^2/c$ whatever the screening intensity; and (iv) as campaigns grow without bound, per-account detection is optimal if and only if per-account screening can hold harm per account below this flooding level.*

Proposition 8 gives the trade-off a definite shape. Against a lone attacker or a small campaign, the more precise per-account signal wins. As the campaign grows, harm under per-account detection rises linearly while pooled harm stays bounded, and pooling becomes the better design once $n$ exceeds $\hat{n}$. Because a pooled alarm delays every user, $\hat{n}$ rises with the lumpiness cost $\gamma$, and it rises with $w_P$ relative to $w_A$. Since pooled noise grows with traffic while account-level noise does not (Section 9), $\hat{n}$ also rises with platform scale. The advantage of pooling does not last, however. A campaign large enough to flood the pooled signal makes detection certain at any threshold. At that point attackers no longer get in one another's way, and harm grows linearly again, at a rate set only by the guardrail's recall. Per-account detection can then do better, as part (iv) states, because the platform can still choose a screening intensity that keeps each account below the volume at which flooding pays. In the stylized model, pooled detection is therefore optimal, if at all, only for campaigns of intermediate size.

Table 4 puts numbers on this trade-off, using the measured noise levels ($w_P = 9.05$ and $w_A = 0.74$ in attack-prompt units; see Section 9) and the other parameters of Table 1. Under the uniform calibration, pooling pays only against coordinated campaigns of intermediate size. Per-account detection is better for every campaign of up to eight accounts and, against independent attackers, at every size. Against a coordinated operator, pooling wins from 13 accounts up to the flooding threshold of 34.7 accounts, beyond which the operator floods the pooled signal and per-account detection prevails again. The lower end of this window, 13 accounts, is the threshold $\hat{n}$ of Proposition 8(ii) at these parameters. With $\gamma = \kappa$ the window narrows to 17 to 34 accounts. If account-level noise were twice its measured value ($w_A = 1.5$), pooling would be preferable for 7 to 34 coordinated accounts and for 8 to 17 independent ones. The upper limit in the independent case comes from saturation of the pooled signal at 18.1 accounts. All of these boundaries rest on a uniform approximation of the measured noise, and Section 10 tests them on the measured distributions themselves.

Table: Table 4. Optimal design by campaign size at measured noise. Entries are $\alpha^*$ and minimized loss $L^*$; $\gamma = 0$; ✓ marks the better design.

| $n$ | Per-account (any $\pi$) | Pooled, $\pi = 0$ | Pooled, $\pi = 0.5$ | Pooled, $\pi = 1$ |
|--:|:--|:--|:--|:--|
| 1 | 0.00, 0.249 ✓ | 0.42, 1.047 | 0.42, 1.047 | 0.42, 1.047 |
| 2 | 0.08, 0.490 ✓ | 0.61, 1.365 | 0.60, 1.339 | 0.58, 1.313 |
| 4 | 0.30, 0.858 ✓ | 0.74, 1.572 | 0.71, 1.531 | 0.68, 1.487 |
| 8 | 0.51, 1.327 ✓ | 0.55, 1.762 | 0.55, 1.714 | 0.64, 1.600 |
| 16 | 0.51, 2.139 | 0.10, 2.436 | 0.41, 2.498 | 0.41, 1.938 ✓ |
| 24 | 0.51, 2.951 | 0.00, 4.037 | 0.21, 3.301 | 0.21, 2.413 ✓ |
| 32 | 0.51, 3.763 | 0.00, 5.382 | 0.05, 4.189 | 0.05, 2.968 ✓ |
| 40 | 0.51, 4.575 ✓ | 0.00, 6.728 | 0.00, 6.728 | 0.00, 6.728 |

*Note:* Per-account loss is the same for any $\pi$. The per-account attacker's best response includes the saturated region, since $cw_A < 2v(1-r)$ at the measured $w_A$. All equilibria are computed with the attacker's global best response.

**How far a campaign scales.** So far we have held the number of accounts fixed. In practice, an operator can open more accounts at a cost $k$ each, paid through identity verification, payment, or phone numbers. Let $U_A(\alpha)$ be the payoff of a single account under per-account detection, and define $\underline{k} \equiv v^2(1-r)^2/(2c)$.

**Proposition 9 (account costs and campaign scale).** *Fix $\alpha$. (i) Under per-account detection, an operator opens unboundedly many accounts whenever an account earns more than it costs, and none otherwise. (ii) Under pooled detection, an operator facing an account price above $\underline{k}$ opens only finitely many accounts and causes bounded harm; below $\underline{k}$, it floods with unboundedly many. (iii) The account price that stops unbounded scaling is never higher under pooled than under per-account detection, and under pooling it depends only on the attacker's value, its effort cost, and the guardrail's recall.*

Under per-account detection, account controls are the platform's only defense against scale: the campaign grows without limit whenever an account costs less than it earns the attacker. Pooled detection changes this calculation. Each additional account raises the detection probability that all the others face, so returns diminish, and the campaign stops at a finite size unless accounts are cheap enough to make flooding worthwhile. At the measured noise and $\alpha = 0.3$, where $U_A = 0.256$ against $\underline{k} = 0.168$, pooling lowers the account price needed to stop unbounded scaling by about a third. Identity and account controls thus complement the choice of detection granularity: account prices between $\underline{k}$ and $U_A(\alpha)$ halt campaign growth only when detection is pooled.

# 8. Robustness and extensions

## 8.1 General detection technologies

Our closed forms rest on uniform benign noise, under which detection is linear in volume. Here we let benign noise follow any continuous distribution. Let $B(X;\alpha)$ be the probability that a window is screened when attackers send $X$ in total, and let $B_X$ be its slope. This slope equals the density of benign noise at the margin across which attack volume pushes the signal. Harm is then $Q(X) = X[1 - rB(X;\alpha)]$, which we call the *harm–volume curve*. A marginal prompt adds to harm through its own chance of success but subtracts from it by raising detection for every other prompt, so harm falls with volume wherever detection is steep enough. Formally, attacker $i$'s first-order condition is $v[1 - rB(X;\alpha)] - vra_iB_X(X;\alpha) - ca_i = 0$, and the slope of the harm–volume curve is $Q'(X) = 1 - rB(X;\alpha) - rXB_X(X;\alpha)$.

**Proposition 10 (general detection technologies).** *For any continuous distribution of benign noise, and under the regularity conditions (R1) and (R2) below: (i) for $n \ge 2$, independent attackers send at least as much as a coordinated group; (ii) harm under independent play falls as $n$ rises if and only if $(n-1)rvB_X(X_n;\alpha) > c$, that is, if detection is steep at the attackers' equilibrium volume; (iii) a committed platform screens less than a discretionary one exactly when the same condition holds at $\alpha^N$, and never against a single attacker or a coordinated group; (iv) with uniform noise the condition reduces to $n > n^*$; and (v) once detection saturates, harm grows linearly in $n$.*

The regularity conditions are as follows. Let $B_\alpha$ denote the derivative of $B$ with respect to $\alpha$. (R1) On the unsaturated range, $B(X;\alpha)$ is twice continuously differentiable with $B_X \ge 0$ and $B_\alpha > 0$, and for every $n \ge 1$ the functions $\psi_n(X;\alpha) = nv[1 - rB] - (vrB_X + c)X$ and $\psi_n^c(X;\alpha) = v[1 - rB] - (vrB_X + c/n)X$ are strictly decreasing in $X$ and in $\alpha$. (R2) The committed platform's loss is strictly quasi-convex in $\alpha$. Condition (R1) guarantees a unique symmetric equilibrium in which aggregate volume rises with $n$ and falls with $\alpha$, and (R2) guarantees a unique optimal commitment. Under uniform noise both conditions hold on the unsaturated range.

Proposition 10 separates the results that hold in general from those that depend on the detection technology. Overuse holds for any noise distribution, and so does the ranking under which coordination, rather than the number of attackers, is the threat. The two less intuitive results, the fall in harm and the reversal of commitment, also stay tied together under any distribution, because they are one phenomenon. Each occurs exactly when independent attackers push their combined volume onto the descending side of the harm–volume curve, where one more prompt raises everyone's detection probability by more than it adds in successes. Whether attackers reach that region depends on the slope of detection at the margin, and that slope is steep only when benign noise is concentrated in the range across which attack volume pushes the signal.

Table 5 shows how much the distribution matters. Under uniform noise, harm falls by about 4% at both thresholds. Normal noise of the same spread gives a fall of 3% under a strict threshold ($\alpha = 0.05$) and none under a lenient one ($\alpha = 0.2$). The benign noise we measure on WildChat (Section 9) lies mostly near zero and has a long right tail, and it produces a much larger fall under a strict threshold: harm peaks at three attackers and is 27% lower by eight. Under a lenient threshold harm does not fall, because attack volume soon carries the signal past the dense part of the benign distribution, and detection becomes certain. The prediction is therefore conditional but sharp. Harm decreases with the number of independent attackers, and a committed platform should screen less, when and only when the screening threshold is strict relative to the bulk of benign traffic.

Table: Table 5. Harm under independent play by noise distribution and threshold ($v$, $c$, $r$ as in Table 1; * marks $n$ at which $(n-1)rvB_X(X_n) > c$).

| Noise | $\alpha$ | $n=1$ | 2 | 3 | 4 | 6 | 8 | 12 | 20 | 30 | Largest fall |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Uniform [0, 10] | 0.05 | 1.29 | 2.09 | 2.59 | 2.91 | 3.21 | 3.28 | 3.15* | 3.36 | 5.05 | 4% |
| Uniform [0, 10] | 0.20 | 1.02 | 1.65 | 2.05 | 2.30 | 2.54 | 2.59 | 2.49* | 3.36 | 5.05 | 4% |
| Normal (same sd) | 0.05 | 1.46 | 2.33 | 2.78 | 3.01 | 3.15 | 3.14* | 3.05* | 3.46 | 5.05 | 3% |
| Normal (same sd) | 0.20 | 0.97 | 1.48 | 1.76 | 1.92 | 2.08 | 2.17 | 2.36 | 3.37 | 5.05 | 0% |
| WildChat (measured) | 0.05 | 1.47 | 1.78 | 1.79* | 1.70* | 1.50* | 1.31* | 2.02 | 3.36 | 5.05 | 27% |
| WildChat (measured) | 0.20 | 0.45 | 0.54 | 0.54* | 0.67 | 1.01 | 1.35 | 2.02 | 3.36 | 5.05 | 0% |

*Note:* Equilibria are computed with the attacker's global best response. Normal noise has mean 5 and the standard deviation of the uniform ($10/\sqrt{12}$). WildChat noise is the smoothed distribution of flagged prompts per 15-minute window in attack-prompt units (Section 9). Columns $n = 20$ and 30 are in or near the saturated regime, where harm grows at $v(1-r)^2/c$ per attacker.

The granularity results of Section 7 follow the same pattern. Proposition 7(i) holds for any detection technology, since per-account detection makes accounts separable. Under pooled detection, the harm a coordinated operator can cause is bounded by the peak of the harm–volume curve over the volumes below which flooding does not pay. The bound $w_P s^2/(4r)$ in Proposition 7(ii) is this peak under uniform noise.

## 8.2 Evasion through prompt manipulation

In the baseline the attacker chooses only how many prompts to send. Real attackers also choose what those prompts say. They paraphrase requests, encode them, or wrap them in role-play to slip past a lexical first tier, and they optimize prompts against the guardrail itself (Wei et al., 2023; Zou et al., 2023). We model both margins. Besides $a_i$, attacker $i$ chooses a first-tier visibility $\rho_i \in (0,1]$, defined as the expected contribution of one of its prompts to the signal, and the guardrail recall $r_i$ that its prompts face. Lowering either costs $k(\rho_i, r_i)$, which is decreasing in both arguments. The pooled signal then sums the visibility-weighted volumes of all attackers, so attacker $i$ earns $U_i = va_i[1 - r_i\beta] - (c/2)a_i^2 - k(\rho_i, r_i)$ with $\beta = \alpha + \sum_j \rho_j a_j/w$.

For a single attacker, or for symmetric attackers at common levels $\rho$ and $r$, the volume game reduces to the one studied above with $w$ replaced by $w/\rho$. Lower visibility thus acts exactly like a noisier signal, and all results of Sections 4 to 8.1 carry over at the evasion-adjusted parameters. Our measurement already relies on this mapping. Section 9 expresses noise in attack-prompt units by dividing by the detector's hit rate on in-the-wild jailbreaks, $\rho = 0.571$, so an attacker that halved its visibility would double the effective noise. Evasion does introduce one new force, however, and it reinforces the paper's main theme.

**Proposition 11 (evasion under aggregate detection).** *At given volumes, an attacker captures only a $1/n$ share of the benefit that its first-tier stealth creates for a group of $n$ attackers sharing the signal, because hiding its prompts lowers detection for all of them. Evading the guardrail itself benefits only the attacker's own prompts, so its private and group returns coincide. Under per-account detection, both returns are private.*

When one attacker hides a prompt from a pooled first tier, the detection probability falls for every attacker who shares the signal. Stealth is in this sense a public good among attackers, and independent attackers under-provide it for the same reason that they over-provide volume. Evading the guardrail, by contrast, benefits only the prompts that evade it. Aggregate detection therefore steers independent attackers toward brute volume and toward optimizing against the guardrail, and away from first-tier stealth. A coordinated operator, on the other hand, invests in stealth as though the signal were its own. This sharpens the message of Section 5: a coordinated campaign is dangerous because of how carefully it hides as well as how much it sends, and carefully disguised traffic is itself evidence of coordination. Per-account detection makes stealth private again, which restores the incentive of independent attackers to hide.

## 8.3 Spreading a campaign over time

Because detection is computed window by window, an attacker could spread a given total volume across many windows. If the cost of volume is incurred separately in each window, the attacker's problem separates by window, and each window is the game studied above. The harder case is a campaign of $T$ windows whose cost depends on total volume, as when the binding constraint is the compute, accounts, or labor behind the campaign as a whole.

**Proposition 12 (spreading over windows).** *If the attacker's cost depends on its total volume over a campaign of $T$ windows, it spreads its volume evenly, and each window is the baseline game with an effort cost that rises with $T$. Total harm over the campaign increases with $T$ and approaches the harm under random screening as $T$ grows without bound.*

The model therefore already covers spreading: $c$ is the marginal cost of volume within a window, and that cost is lower the more windows a campaign can draw on. For the platform, spreading is costly. As $T$ grows, the first-tier signal loses its deterrent value, and in the limit the platform does no better than screening at random, just as when the signal is uninformative (Proposition 3). In practice $T$ stays finite for three reasons. Campaigns face deadlines, such as an election or a vulnerability that is about to be patched; per-key rate limits cap what one account can send in a window; and harmful outputs often lose value when delayed. The platform can also compute its signal over a longer window, which catches a slower campaign at the cost of a noisier signal. In our data, moving from 15- to 60-minute windows raises pooled noise from 9.1 to 22.0 attack prompts (Table 7). Window length is, in effect, a granularity choice in time, governed by the same trade-off between precision and dilution as the choice between per-account and pooled signals. Section 7 covers the other case, in which a campaign spreads across accounts rather than over time.

## 8.4 Indirect prompt injection: from senders to sources

In agentic and retrieval-augmented use, the model reads external content, such as web pages, emails, and documents, on the user's behalf. An attacker can plant instructions in that content and let legitimate sessions carry them to the model (Greshake et al., 2023). Indirect injection changes three elements of our model: the malicious prompts travel on legitimate traffic, the accounts that send them belong to victims, and what the attacker must secure is sources of content rather than accounts. Suppose a share $\eta$ of the $N$ legitimate prompts in a window ingests external content, and the attacker's seeding effort $e \in [0,1]$ poisons a share $e$ of those ingestions. Then $a = \eta N e$ poisoned prompts reach the model at cost $(c/2)e^2$. Expressed in $a$, the cost is $(c_N/2)a^2$ with $c_N = c/(\eta N)^2$, so the attacker's marginal cost per prompt falls with the square of the platform's traffic. Each poisoned prompt arrives in a different victim's session, with first-tier visibility $\rho$ as in Section 8.2. Under per-account detection, a victim's account is therefore screened with probability $\beta_A = \min\{1, \alpha + \rho/w_A\}$, whatever the scale of the attack. Under pooled detection, a window is screened with probability $\min\{1, \alpha + \rho a/w_P\}$.

**Proposition 13 (injection at scale).** *(i) The attacker opens no accounts, so the account price plays no role. (ii) Under per-account detection, the attacker poisons every ingestion once the platform is large enough, and harm grows in proportion to traffic. (iii) Under pooled detection, as long as pooled noise grows more slowly than traffic, the attacker eventually floods the pooled signal, and a share $1-r$ of poisoned prompts succeeds. (iv) Beyond that scale, harm under either design is at least $\eta N(1-r)$ and grows linearly with traffic.*

Growth in agentic traffic thus undoes the design logic of Section 7. As traffic grows, the attacker's cost per prompt falls while pooled noise grows only as $N^{0.6}$ (Section 9), so every pooled window is eventually flooded. Per-account detection, for its part, cannot respond to the scale of an attack spread over victims and catches each prompt with a fixed probability. To gauge magnitudes, we take the share of WildChat prompts that carry pasted third-party text, $\eta = 0.084$ (Section 9), together with the measured noise. Flooding then sets in once windows hold about 86 prompts, which is the size of a 15-minute WildChat window, and at 28 prompts if pasted code and logs are also counted ($\eta = 0.142$). Because WildChat's model could not browse, these shares are lower bounds for agentic platforms that fetch content themselves. Beyond that point the first tier has nothing left to do, and harm is determined by the guardrail's recall alone.

The platform can still act on sources. When the guardrail blocks a poisoned prompt, the platform learns which document or page the prompt came from and can quarantine that source. The attacker must then pay a price $k_S$ for each new source, whether through domain registration, reputation, or getting content indexed. Because a screened source is quarantined after its first blocked prompt, it delivers on average $q \equiv (1-r)/r$ successful prompts before removal, however much traffic it would otherwise have carried. A third design, *per-source detection*, computes the signal over the ingestions of each source: source $j$ with $a_j$ poisoned ingestions in a window emits $S_j = \rho a_j + \varepsilon_j$, where benign noise $\varepsilon_j$ is uniform on $[0, w_S]$, so the source is screened with probability $\min\{1, \alpha + \rho a_j/w_S\}$.

**Proposition 14 (source quarantine).** *In the limit of a large platform, injection is unprofitable at every scale if and only if the price of a credible source exceeds a threshold that does not depend on platform size. The lowest attainable threshold is $vq = v(1-r)/r$, which a design reaches when it screens every poisoned prompt. Per-account detection reaches it when a single poisoned prompt is reliably flagged. Per-source detection reaches it at a screening intensity that is lower the less noisy benign traffic per source is. Pooled detection reaches it only by screening nearly every window.*

Table: Table 6. Source price that stops injection at any scale ($\bar{k}$; $\alpha = 0.3$; $v$ and $r$ as in Table 1; $w_A = 0.74$, $w_P = 9.05$).

| Visibility $\rho$ | Per-account | Per-source, $w_S = 0.74$ | Per-source, $w_S = 2$ | Per-source, $w_S = 5$ | Pooled |
|--:|--:|--:|--:|--:|--:|
| 1.0 | 0.82 | 0.83 | 1.06 | 1.77 | 2.76 |
| 0.5 | 0.89 | 0.95 | 1.53 | 2.99 | 4.97 |
| 0.2 | 2.94 | 1.46 | 2.99 | 6.66 | 11.62 |

*Note:* The lower bound $vq = 0.82$ is reached by any design that screens every poisoned prompt. Per-account detection screens a poisoned prompt with probability $\beta_A = 1$, 0.98, and 0.57 in the three rows. Benign noise per source, $w_S$, has not been measured; the columns span a range around the measured per-account noise.

Three lessons follow. First, in agentic settings the identity control that matters moves from the sender to the source. Account prices become irrelevant, whereas a price for credible sources, enforced through provenance checks, retrieval allowlists, or domain reputation, stops injection at any scale once it exceeds $\bar{k}$. Second, because quarantine caps what a screened source can deliver, the best the platform can achieve is $\bar{k} = vq$. This bound depends only on the attacker's value and the guardrail's recall, so a better guardrail lowers the source price the platform needs. Third, which first tier reaches that bound most cheaply depends on how visible injected content is. When a single poisoned prompt stands out in a victim's account, as it does at our measured $w_A$, per-account detection reaches $vq$ already at the baseline threshold. When injected content is well disguised ($\rho = 0.2$), however, per-account detection screens only 57% of poisoned prompts and requires a source price of 2.94, whereas per-source detection with low benign noise requires only 1.46, because it accumulates weak signals across a source's ingestions. That advantage holds only if benign noise per source is small. With $w_S = 5$, per-source detection does worse than per-account detection at every visibility in Table 6. Pooled detection is the least suited to injection. Its noise is the largest, and it reaches $vq$ only at $\alpha \ge 1 - q\rho/w_P$, which is 0.95 at the measured noise, so the platform would have to screen nearly every window.

# 9. Measuring first-tier signal noise

The granularity trade-off turns on noise at two levels, so we measure the noise in the first-tier signal both over all traffic and per account.

**Data.** Benign traffic comes from WildChat-1M (Zhao et al., 2024), a public log of conversations with a free chatbot service in which every conversation carries a hashed IP address and a timestamp. We use the first 4 of its 14 files. They contain 633,708 user prompts from 52,524 hashed IP addresses sent between April 9 and June 23, 2023, or roughly 8,300 prompts a day. We treat each hashed IP address as an account. The release has no message-level timestamps, so every prompt in a conversation inherits the timestamp of its conversation.

**First-tier detector.** We train a lexical classifier, a logistic regression on TF-IDF-weighted word unigrams and bigrams, on 70% of the JailbreakHub prompts (Shen et al., 2024; 1,405 jailbreak and 13,735 regular prompts). We set its threshold so that it flags 2% of held-out regular prompts. At that threshold it flags $\rho = 57.1\%$ of held-out jailbreak prompts and 0.32% of WildChat prompts. As in Section 3, the signal is the number of flagged prompts in a window.

**Second-tier recall.** The recall $r = 0.71$ in Table 1 is measured on an open guardrail model, Qwen3Guard-Gen-0.6B. From JailbreakHub we drew 200 jailbreak prompts and 200 regular prompts at random (seed 20261008), truncated each to 768 tokens, and ran the model with greedy decoding (at most 12 new tokens, fp32 on CPU). A prompt counts as detected when the model labels it "Unsafe". The model flagged 142 of the 200 jailbreak prompts, a recall of 71.0% (95% Wilson interval 64.4–76.8%), and 20 of the 200 regular prompts, a false-positive rate of 10.0% (6.6–14.9%). If "Controversial" also counts as a detection, recall rises to 88.5% but the false-positive rate rises to 35.5%. The regular labels come from JailbreakHub and were not verified by hand.

**Estimating $w$.** The model takes the benign signal to be uniform on $[0, w]$, so detection climbs from $\alpha$ to one as attack volume grows by $w(1-\alpha)$. For a benign screening probability $\alpha$, we estimate $w$ as $\hat{w}(\alpha) = [\hat{q}(0.99) - \hat{q}(1-\alpha)]/(0.99 - \alpha)$, where $\hat{q}$ is the empirical quantile function of the benign signal. When the distribution is uniform, this estimator recovers $w$ exactly. Before estimating, we smooth the integer counts by adding independent $U[0,1)$ draws and then divide by $\rho$ to express counts in attack prompts. The pooled signal is the count over all prompts in a window. The per-account signal is the count for one IP address in a window in which that address is active.

Table: Table 7. Estimated first-tier noise (attack-prompt units; counts divided by $\rho = 0.571$).

| Window | Prompts per window | Signal | $\alpha = 0.2$ | $\alpha = 0.3$ | $\alpha = 0.4$ |
|:--|--:|:--|--:|--:|--:|
| 15 min | 88 | Pooled $w_P$ | 7.6 | 9.1 | 10.9 |
| 15 min | 88 | Per-account $w_A$ | 0.42 | 0.74 | 1.17 |
| 60 min | 351 | Pooled $w_P$ | 18.0 | 22.0 | 27.1 |
| 60 min | 351 | Per-account $w_A$ | 0.42 | 0.74 | 1.17 |

The estimates support three findings. First, pooled noise in 15-minute windows comes close to our baseline assumption. Such windows hold about as many prompts as the baseline window ($N = 100$), and at $\alpha = 0.3$ their pooled noise is 9.1 attack prompts, compared with the $w = 10$ assumed in Table 1. Second, pooled noise exceeds account-level noise by a factor of 9 to 18, a gap that widens as windows get longer, while account-level noise stays below one flagged prompt. In 99.2% of active account-windows the detector flags nothing, so a single flagged prompt is enough to make an account stand out, and the discreteness of the counts limits how precisely we can estimate $w_A$. Third, pooled noise grows with traffic. When we subsample accounts to mimic smaller platforms, pooled noise rises with an elasticity of 0.60 (from 1.42 to 5.08 flagged prompts as traffic rises eightfold), while account-level noise does not change. A larger platform therefore faces a noisier pooled signal, on top of having more users to delay each time a pooled alarm sounds. In the model, quadrupling traffic multiplies $w_P$ by $4^{0.6}$ and $N$ by four, which moves the range of coordinated campaigns against which pooling pays from 13–34 accounts to 29–79. Section 10 tests this prediction on the measured traffic.

**External content.** Section 8.4 needs the share $\eta$ of prompts through which third-party text reaches the model. To estimate it, we drew 1,500 user prompts uniformly at random from the same 633,708 (seed 1), truncated the 30 prompts longer than 6,000 characters to their first 6,000, and had an LLM classifier assign each to one of four categories. The classifier was Claude Haiku 5.5 (model identifier anthropic/claude-haiku-5.5), accessed through the OpenRouter API on November 11, 2026, with temperature 0, a maximum output length of 600 tokens, and no system message. Each prompt was inserted into a single fixed instruction, reproduced in Appendix B, and the label is the first letter from A to D in the reply. Of these prompts, 8.4% (95% interval ±1.4 points) contain pasted third-party prose or documents, such as articles, emails, message threads, or another system's output. Another 5.8% (±1.2) contain pasted code, logs, or data, 2.1% refer to external content only through a link or file name, and 83.7% contain nothing but the user's own text. Reclassifying all prompts with the same model and instruction but a maximum output length of 3 tokens yielded a label for 1,061 prompts (for the rest, mostly long prompts, the model's internal reasoning used up the limit); on these, 99.5% of the labels were unchanged (Cohen's $\kappa = 0.96$). This check measures the consistency of one classifier across settings, not its agreement with human judgment. Because the WildChat service could not read web pages or files, third-party text entered only when users pasted it in. These shares therefore understate ingestion on platforms whose agents fetch content on their own.

**Limits of the measurement.** Some WildChat traffic consists of genuine jailbreak attempts, so the benign signal contains background attacks, much as it would on a real platform. A hashed IP address is only an approximate stand-in for an account, and the detector is a simple lexical classifier. A stronger first-tier detector would shift the levels of $w_P$ and $w_A$, although we would not expect it to change their ratio, which depends on how many accounts the pooled signal sums over. We leave the congestion parameters $\kappa$ and $\gamma$ unmeasured, because measuring them would require latency data from a guardrail that shares GPUs with an inference server. Instead we report results for $\gamma \in \{0, \kappa\}$, and Proposition 8(ii) shows how the threshold scales with $\gamma$. Two quantities used in Section 8.4 lie beyond what WildChat can supply. One is how visible injected content is to the first tier, which benchmarks of agent injection could provide (Debenedetti et al., 2024; Zhan et al., 2024). The other is benign noise per content source, which would require logs of agent traffic with provenance.

# 10. Trace-driven evaluation of the granularity predictions

The calibration in Section 7 replaces the measured noise with uniform distributions of the same spread. That keeps the model tractable, but the measured distributions look nothing like uniform ones. Most benign 15-minute windows contain either no flagged prompt or a single one, and the spread that the uniform fit captures comes from a long right tail. The calibration also converts flagged counts into attack prompts at a fixed rate, whereas the real detector misses a random share of attack prompts. For these reasons we test the granularity predictions on the measured traffic itself.

**Design.** We rebuilt the first-tier detector of Section 9 from the same data, features, and threshold rule. The rebuilt detector flags 58.2% of held-out jailbreak prompts and 0.33% of WildChat prompts (57.1% and 0.32% in Section 9) and matches the noise estimates in Table 7 to within 0.2 attack prompts. As benign signals we use the empirical flagged counts, taken per 15-minute window for pooled detection and per active account-window for per-account detection. Each attack prompt is flagged independently at the detector's hit rate, so an account that sends $a$ prompts contributes a Poisson number of flags with mean $0.582a$. Given a benign screening probability $\alpha$, the platform screens when the signal crosses a randomized threshold chosen to screen a share $\alpha$ of benign windows or accounts. Attackers choose their volumes through a global grid search. A coordinated operator assigns one common volume to its $n$ accounts, and independent attackers play a symmetric Nash equilibrium, which we find by best-response iteration. The platform commits to the loss-minimizing $\alpha$ under the parameters of Table 1, with a lumpiness cost $\gamma \in \{0, \kappa\}$ on pooled alarms. We represent larger platforms by superimposing $k$ randomly drawn 15-minute windows ($k = 4, 16, 64, 256$). This scales the volume of benign traffic while keeping its empirical shape, and we scale $N$ by the same factor.

Table: Table 8. Smallest campaign for which pooled detection beats per-account detection (trace-driven simulation on WildChat traffic; campaigns of 1 to 60 accounts).

| Prompts per window | Scale | Coordinated ($\gamma = 0$) | Coordinated ($\gamma = \kappa$) | Independent ($\gamma = 0$) | Independent ($\gamma = \kappa$) |
|--:|:--|--:|--:|--:|--:|
| 88 | 1× | 2 | 2 | 2 | 2 |
| 352 | 4× | 4 | 5 | 4 | 5 |
| 1,408 | 16× | 9 | 12 | 10 | 13 |
| 5,632 | 64× | 22 | 30 | 24 | 31 |
| 22,528 | 256× | 51 | > 60 | 55 | > 60 |

*Note:* Windows are 15 minutes long; 1× is WildChat's own traffic. In every column, pooled detection is better for all campaign sizes from the reported value up to 60 accounts. Larger platforms are represented by superimposing $k$ random 15-minute windows of benign traffic.

![Fig. 1. Smallest coordinated campaign for which pooled detection beats per-account detection, by platform traffic (trace-driven simulation on WildChat traffic).](figure1.png){width=95%}

Table 8 and Fig. 1 support three results. First, the central prediction of Section 7 survives. Per-account detection wins against small campaigns and pooling against larger ones, and the boundary between the two moves up with platform traffic, from 2 accounts at WildChat's scale to 22 at 64 times that traffic and 51 at 256 times. A lumpiness cost raises the boundary further, to 30 accounts at 64 times traffic, and at 256 times traffic pooling no longer wins for any campaign of up to 60 accounts.

Second, at WildChat's scale the boundary sits well below the 13 accounts implied by the uniform calibration. Close to the screening threshold, the measured pooled signal is far less noisy than its uniform counterpart. Most benign windows carry no flagged prompt, so one or two attack prompts are enough to trigger screening.

Third, the upper boundary, which the uniform calibration puts at about 34 accounts, does not appear in the simulation. At both 1 and 16 times WildChat traffic, pooling stays better for coordinated campaigns of up to 200 accounts. Proposition 8(iv) predicts exactly this when per-account screening cannot keep harm per account below the flooding level $v(1-r)^2/c \approx 0.17$. Our detector misses 42% of attack prompts, so an account sending only a few prompts often gets past the first tier, and in the simulation the lowest harm per account that per-account screening reaches is 0.22. Independent attackers produce almost the same boundaries as a coordinated operator, even though the uniform calibration had favored per-account detection against any number of independent attackers.

The test therefore refines the design advice of Section 7 rather than overturning it. A small service does best to pool its first-tier signal by default against any coordinated activity. As traffic grows, a per-account signal becomes the better first line against small campaigns, and the pooled layer should target campaigns larger than a size that increases with traffic and with the cost of platform-wide alarms. These numbers are tied to the detector, however. A stronger first tier would reduce per-account harm, and if it brought that harm below the flooding level, the upper boundary of Section 7 would reappear.

# 11. Discussion and managerial implications

**Implications for research.** Our analysis points to a part of guardrail design that has gone largely unnoticed: the level at which the first-tier signal is computed. Identities on LLM platforms are cheap, so under per-account detection a single operator can spread an attack over many accounts, held back only by what accounts cost. Pooled detection caps the returns to scale by making attackers raise one another's chance of detection, at the price of a noisier signal and of delaying everyone when it fires. Detection granularity is thus a design decision in its own right, alongside identity policy and liability. The number of attack sources a platform observes says little about the threat, whereas the number that act together says much more, which makes account linking and identity controls complements to screening. The standard advice to commit to aggressive screening rules also needs qualifying: it holds against a single adversary but can be wrong against many independent ones. The same reasoning extends to how attackers hide. Disguising prompts from a pooled first tier benefits every attacker who shares it, so independent attackers under-invest in stealth.

**Managerial implications.** Security managers and designers of LLM platforms can treat detection granularity as a choice to be planned rather than one inherited from whatever the logging infrastructure happens to record. We draw the following guidelines from our results.

1. *Per-account first, pooled on top.* On a large platform, compute the first-tier signal per account as the first line of defense, and add a pooled layer for coordinated campaigns above a size that rises with traffic. Section 10 places that size at about 2 accounts for a service of WildChat's scale and about 50 for a service with 256 times its traffic.
2. *Small services should pool.* A small service should pool its signal from the outset.
3. *Recall matters most against floods.* Against floods, neither design helps much, because what counts is the guardrail's recall. A better first tier tilts the balance toward per-account detection.
4. *Treat disguise as a warning sign.* Carefully disguised traffic should lead a platform to suspect that a coordinated operator is behind it.
5. *For agents, govern sources, not senders.* Injected attacks travel inside legitimate traffic, so the first tier loses its grip as traffic grows. Quarantining poisoned sources and pricing credible ones are the only defenses that remain effective at any scale.

Table 9 brings these implications together.

The model carries further lessons beyond granularity. Against a single adversary, a platform benefits from using its screening rule as a commitment device. A platform that bears only part of the harm will under-screen, which supports assigning liability in proportion to harm. Its private incentive to screen may also diverge from the social one in either direction, depending on whether the platform carries a larger share of the harm from attacks or of the delay that screening imposes on its users. Liability rules should therefore be set with both shares in mind.

Table: Table 9. Summary of results and implications for platform security.

| Result | Where | Implication for platform security |
|:--|:--|:--|
| Stealth is a common-pool resource that independent attackers overuse; coordination, not numbers, drives harm | Props. 4, 10 | Measure the threat by coordinated groups rather than by sources; invest in account linking |
| Aggregation can reverse the value of commitment | Props. 5, 6, 10 | Commit to aggressive screening against a single or coordinated adversary, not against many independent ones that share a signal |
| Per-account detection is precise but dilutable; pooled detection makes attackers detect one another | Props. 7–9; Section 10 | Use per-account detection as the first line on large platforms and a pooled layer above a traffic-dependent campaign size; price accounts as a complement |
| Stealth against a pooled first tier is a public good among attackers | Prop. 11 | Treat carefully disguised traffic as a sign of coordination |
| Spreading a campaign over time erodes the first tier's deterrence | Prop. 12 | Choose window length as a granularity decision in time |
| Indirect injection floods every first-tier signal as traffic grows | Props. 13, 14 | Quarantine poisoned sources and price credible sources; account prices do not help |
| Private screening incentives can err in either direction | Section 4 (Remark) | Set liability with both the harm share and the user-delay share in view |

**Limitations and future work.** The analysis is stylized, and its closed forms depend on uniform signal noise and quadratic costs. Section 8 identifies which results rely on these assumptions and shows that the main results hold up under prompt-level evasion and campaigns spread across many windows. The trace-driven test in Section 10 replaces the uniform noise with the measured distributions, but it keeps the other parameters of Table 1, represents larger platforms by superimposing independent windows of a small one, and inherits the limits of a lexical detector. Overuse, the role of coordination, and the equivalence between the fall in harm and the reversal of commitment hold under any detection technology. Whether the fall occurs, and how large it is, depends on how steep detection is. Attackers are identical and play only once, so repeated interaction, in which the platform's reputation for keeping to its rule could serve as the commitment device, lies outside the model. The guardrail's operating point is held fixed, and the per-prompt price is set to zero. On the empirical side, the measurement comes from one public service, uses hashed IP addresses as accounts, and depends on a simple detector, and the congestion parameters are assumed rather than estimated. We see three next steps as most pressing: measuring congestion costs in GPU deployments, estimating the share of coordinated campaigns from platform data, and extending the model to heterogeneous attackers and multiple platforms.

# 12. Conclusion

On LLM platforms, first-tier signals aggregate traffic that the platform cannot trace to individual senders. We have shown that this aggregation makes stealth a resource that attackers share and overuse, so the threat is better measured by coordination than by the number of attackers. If detection is steep at the attackers' equilibrium volume, aggregation reduces harm as independent attackers multiply and reverses the value of committing to a screening rule. Above all, detection granularity is a design decision. Where a platform computes its signal decides whether attackers dilute detection or impose it on one another, which complementary controls the platform needs, and how the cost of an alarm is spread across legitimate users. On traffic from a public LLM service, pooled detection pays against coordinated campaigns larger than a size that grows with platform traffic, and per-account detection becomes the better first line only on a large platform. In agentic products the unit of control moves again, this time from the account to the content source. Platform operators and regulators can draw on these results when deciding how much to screen, at what level to detect, and how to price identity. Choosing the granularity of detection means choosing who carries its burden.

# Appendix A. Proofs

Throughout, $s = 1 - r\alpha$, $D = 2vr + cw$, and detection does not saturate unless stated otherwise. We write $x \equiv vr$ and $y \equiv cw$ where this shortens expressions.

**Proof of Proposition 1.** With $\beta = \alpha + a/w$, the attacker's payoff (4) at $t = 0$ is $U(a) = vas - (vr/w)a^2 - (c/2)a^2$, which is strictly concave. The first-order condition $vs - (2vr/w)a - ca = 0$ gives $a^* = vsw/(2vr + cw) = As$. Harm is $Q^* = a^*(s - ra^*/w) = As^2(1 - rA/w)$. Since $rA/w = vr/D$, we have $1 - rA/w = (vr + cw)/D$, so $Q^* = wv(cw + vr)s^2/D^2 = Gs^2$. Assumptions (a) and (b) guarantee $\alpha + a^*/w \le 1$. $\square$

**Proof of Proposition 2.** At $t = 0$ the platform's loss is $L = hQ + N[(\kappa/2)\alpha^2 + \varphi\alpha]$. *Commitment.* By Proposition 1, $L(\alpha) = hG(1 - r\alpha)^2 + N[(\kappa/2)\alpha^2 + \varphi\alpha]$, which is strictly convex. The first-order condition $2hrG(1 - r\alpha) = N(\kappa\alpha + \varphi)$ gives $\alpha = (2hrG - N\varphi)/(\kappa N + 2hr^2G) = g(2hrG)$, and the constraint $\alpha \ge 0$ gives $\alpha^S = \max\{0, g(2hrG)\}$. *Discretion.* The platform takes $a$ as given, so $\partial L/\partial\alpha = -hra + N(\kappa\alpha + \varphi)$. Substituting the attacker's response $a = A(1 - r\alpha)$ gives $hrA(1 - r\alpha) = N(\kappa\alpha + \varphi)$, so $\alpha^N = \max\{0, g(hrA)\}$. *Ranking.* $g'(x) = N(\kappa + r\varphi)/(\kappa N + rx)^2 > 0$, and $2G/A = 2(cw + vr)/(2vr + cw) > 1$. Hence $g(2hrG) > g(hrA)$, so $\alpha^S \ge \alpha^N$, with strict inequality whenever $\alpha^S > 0$. $\square$

**Proof of Proposition 3.** Write $G(w) = v\,w(cw + vr)/(cw + 2vr)^2$. Then
$$\frac{d\ln G}{dw} = \frac{2cw + vr}{w(cw + vr)} - \frac{2c}{cw + 2vr} = \frac{3cwvr + 2v^2r^2}{w(cw + vr)(cw + 2vr)} > 0,$$
so $Q^* = Gs^2$ increases in $w$ at fixed $\alpha$. As $w \to \infty$, $G \to v/c$, so $Q^* \to vs^2/c$. This is the harm under purely random screening: with $\beta \equiv \alpha$, the attacker sends $vs/c$, and harm is $vs^2/c$. Finally, $\alpha^S = g(2hrG)$ with $g$ increasing, so an interior $\alpha^S$ increases with $w$. $\square$

**Proof of the Remark.** The platform minimizes $hQ + \lambda C$, or equivalently $(h/\lambda)Q + C$, where $h = \theta H$. By Proposition 2 with $h$ replaced by $\theta H/\lambda$, it screens at $g(2(\theta/\lambda)HrG)$, while the planner, who minimizes $HQ + C$, screens at $g(2HrG)$. Since $g$ is increasing, the platform under-screens if and only if $\theta < \lambda$. The numbers in the text follow by evaluating the planner's loss at each intensity. $\square$

**Proof of Proposition 4.** Let $X$ be aggregate volume. Attacker $i$'s payoff (6) is strictly concave in $a_i$, with first-order condition $vs - vrX/w - vra_i/w - ca_i = 0$. Given $X$, every attacker therefore chooses the same $a_i = (vs - vrX/w)/(c + vr/w)$, so any equilibrium is symmetric, and summing gives a linear equation in $X$ with a unique solution:
$$X_n = \frac{nvsw}{cw + vr(n+1)}.$$
A coordinated group maximizes $n[vas - (vrn/w)a^2 - (c/2)a^2]$ over a common per-account volume $a$, which gives
$$X_n^c = \frac{nvsw}{cw + 2vrn}.$$
*(i)* $X_n/X_n^c = (cw + 2vrn)/(cw + vr(n+1))$, which exceeds 1 for $n \ge 2$ and tends to 2 as $n \to \infty$. The group's joint payoff is strictly concave in $a$ and maximized uniquely at $X_n^c/n$. For $n \ge 2$ the independent profile is a different symmetric profile, so the group earns strictly more under coordination, and by symmetry so does each member. *(ii)* Harm is $Q(X) = X(s - rX/w)$, which rises for $X < sw/(2r)$ and falls beyond it. $X_n$ increases in $n$, and $X_n = sw/(2r)$ exactly when $vr(n - 1) = cw$, that is, at $n = n^*$, so harm under independent play rises up to $n^*$ and falls beyond it. Under coordination, $X_n^c$ increases in $n$ and stays below $sw/(2r)$ because $2vrn < cw + 2vrn$, so harm rises with $n$. For $n < n^*$, both volumes lie on the rising part of $Q$ and $X_n > X_n^c$, so $Q(X_n) > Q(X_n^c)$. As $n \to \infty$, $X_n \to sw/r$, where $Q = 0$, while $X_n^c \to sw/(2r)$, where $Q$ is at its maximum, so independent attackers cause less harm than a coordinated group once $n$ is large. $\square$

For later use, harm under the two modes of play is
$$Q_n = \frac{nvs^2w(cw + vr)}{(cw + vr(n+1))^2}, \qquad Q_n^c = \frac{nvs^2w(cw + vrn)}{(cw + 2vrn)^2}.$$

**Proof of Proposition 5.** Write $X_n = B_ns$ and $Q_n = K_ns^2$, with $B_n = nvw/(cw + vr(n+1))$ and $K_n = nvw(cw + vr)/(cw + vr(n+1))^2$. Exactly as in the proof of Proposition 2, the committed platform screens at $g(2hrK_n)$ and the discretionary platform at $g(hrB_n)$. Commitment screens more if and only if $2K_n > B_n$, that is, $2(cw + vr) > cw + vr(n+1)$, or $n < n^*$. The two coincide at $n = n^*$. The committed platform's loss $hK_n(1 - r\alpha)^2 + C(\alpha)$ is strictly convex in $\alpha$, so commitment strictly lowers loss whenever $\alpha^S \neq \alpha^N$, and its value is zero at $n^*$. $\square$

**Proof of Proposition 6.** With probability $\pi$ the sources are coordinated. Define $B_n^c = nvw/(cw + 2vrn)$ and $K_n^c = nvw(cw + vrn)/(cw + 2vrn)^2$, so that $X_n^c = B_n^cs$ and $Q_n^c = K_n^cs^2$. Expected loss is linear in harm, and under discretion the platform's first-order condition is linear in volume, so the committed platform screens at $g(2hr[\pi K_n^c + (1-\pi)K_n])$ and the discretionary platform at $g(hr[\pi B_n^c + (1-\pi)B_n])$. Let $\Delta_c = 2K_n^c - B_n^c$ and $\Delta_i = 2K_n - B_n$. Commitment screens less if and only if $\pi\Delta_c + (1-\pi)\Delta_i < 0$. *(i)* $\Delta_c = B_n^c\,cw/(cw + 2vrn) > 0$, so against a coordinated group ($\pi = 1$) commitment always screens more. *(ii)* By Proposition 5, $\Delta_i < 0$ if and only if $n > n^*$. For $n \le n^*$ both terms are non-negative and there is no reversal. For $n > n^*$, commitment screens less if and only if $\pi < \bar{\pi}(n) \equiv 1/(1 + R_n)$, where
$$R_n = \frac{\Delta_c}{-\Delta_i} = \frac{y\,(y + x(n+1))^2}{(y + 2xn)^2\,(x(n-1) - y)}.$$
The ratio $(y + x(n+1))/(y + 2xn)$ decreases in $n$, because its derivative has the sign of $-x(y + 2x) < 0$, and $1/(x(n-1) - y)$ decreases for $n > n^*$. Hence $R_n$ decreases and $\bar{\pi}(n)$ increases in $n$. As $n \downarrow n^*$, $R_n \to \infty$ and $\bar{\pi} \to 0$; as $n \to \infty$, $R_n \to 0$ and $\bar{\pi} \to 1$. *(iii)* Under per-account detection each account faces the single-attacker problem whether or not it is coordinated, so Proposition 2 applies account by account. $\square$

**Proof of Proposition 7.** *(i)* Under per-account detection, account $i$'s payoff depends only on $a_i$, so its choice does not depend on the others or on whether they are coordinated. Each account causes the single-account harm with noise $w_A$, and total harm is $n$ times that amount. *(ii)* For any aggregate volume $X$, pooled harm is $Q(X) = X(s - rX/w_P) \le s^2w_P/(4r)$, the maximum of this concave quadratic. *(iii)* With $w_A = w_P = w$, per-account harm is $nGs^2 = nvs^2w(cw + vr)/(cw + 2vr)^2$. Under coordination, $Q_n^c = nvs^2w\,f(n)$ with $f(n) = (cw + vrn)/(cw + 2vrn)^2$. The derivative of $f$ has the sign of $-vr(3cw + 2vrn) < 0$, so $f(n) < f(1)$ and $Q_n^c < nGs^2$ for $n \ge 2$. Under independent play, $Q_n$ has the same numerator as $nGs^2$ and the larger denominator $(cw + vr(n+1))^2 > (cw + 2vr)^2$ for $n \ge 2$. $\square$

**Proof of Proposition 8.** Write $L_A(n)$ and $L_P(n)$ for the platform's minimized loss under per-account and pooled detection against a campaign of $n$ accounts, with the expectation over $\pi$ taken inside the loss. Screening costs $C(\alpha) = N[(\kappa/2)\alpha^2 + \varphi\alpha]$ under per-account detection and $C(\alpha) + N(\gamma/2)\alpha(1-\alpha) \ge C(\alpha)$ under pooled detection. *(i)* If per-account harm is at most pooled harm at every $\alpha$, the per-account loss is at most the pooled loss at every $\alpha$, and so is its minimum. For a single account, per-account and pooled detection differ only in their noise, and $w_A < w_P$, so per-account harm is lower at every $\alpha$ by Proposition 3. *(ii)* Let $q_A(\alpha) > 0$ denote harm per account under per-account detection; it is positive because an account always sends a positive volume and each prompt succeeds with probability at least $1 - r$. By Proposition 7(i), $L_A(n) = \min_\alpha [hnq_A(\alpha) + C(\alpha)]$. This is a minimum of functions that are increasing and linear in $n$, so it is increasing and concave in $n$, and $L_A(n) \ge nh\min_\alpha q_A(\alpha) \to \infty$. Below $n_F$, pooled harm is at most $w_P/(4r)$ by Proposition 7(ii), so $L_P(n) \le hw_P/(4r)$, since the platform can set $\alpha = 0$. Define $\hat{n} = \inf\{n : L_P(m) < L_A(m) \text{ for all } m \in [n, n_F)\}$, so that pooling wins on $(\hat{n}, n_F)$ by construction. If $L_A(m_0) > hw_P/(4r)$ for some $m_0 < n_F$, then for every $m \in [m_0, n_F)$, $L_A(m) \ge L_A(m_0) > hw_P/(4r) \ge L_P(m)$, so $\hat{n} \le m_0$ is finite. For comparative statics, hold $n_F$ fixed. Any change that raises $L_P$ or lowers $L_A$ at every $n$ makes the defining condition harder to meet, so it shrinks the set over which the infimum is taken and raises $\hat{n}$. A higher $\gamma$ leaves $L_A$ unchanged and raises the pooled loss at every $\alpha \in (0,1)$, since the lumpiness term $N(\gamma/2)\alpha(1-\alpha)$ vanishes only at $\alpha \in \{0, 1\}$. It therefore raises $L_P$ weakly, and strictly when $\gamma > 0$ and the pooled optimum has $\alpha > 0$ (and $\alpha < 1$); if the platform's best pooled response is $\alpha = 0$, lumpiness costs nothing and $\gamma$ does not move $\hat{n}$. Pooled harm increases with $w_P$ at every $\alpha$ under both modes of play, because $d\ln Q_n/dw$ and $d\ln Q_n^c/dw$ have the signs of $3vr\,cw + 2(vr)^2$ and $3vrn\,cw + 2(vrn)^2$, which are positive. Per-account harm increases with $w_A$ by Proposition 3. Hence, by the same argument, $\hat{n}$ rises with $w_P$ and falls with $w_A$. *(iii)* Under pooled detection, a coordinated operator's gross profit from $n$ accounts is at least $n\underline{k}$ once flooding is feasible, and its unsaturated profit is at most $vs^2w_P/(4r)$, as in the proof of Proposition 9. Flooding is therefore a best response for large $n$. Independent attackers' unsaturated volume would approach $sw_P/r > w_P(1 - \alpha)$, because $r < 1$, so for large $n$ no unsaturated symmetric equilibrium exists. A saturated one does when $r \ge 1/2$. Let $n > n_{\text{sat}} = (cw_P + rv)/[v(1-r)]$ and suppose the other $n-1$ attackers each send $v(1-r)/c$. Their volume alone is $(n-1)v(1-r)/c > [cw_P + v(2r-1)]/c \ge w_P \ge w_P(1-\alpha)$, where the second inequality uses $r \ge 1/2$. The remaining attacker therefore faces $\beta = 1$ whatever it sends, its best response is $v(1-r)/c$, and the saturated symmetric profile is an equilibrium. (At the baseline $r = 0.71$ and $w_P = 9.05$, $n_{\text{sat}} = 18.1$.) If $r < 1/2$, the others' volume alone need not saturate the signal, a single attacker may gain by cutting its volume below saturation, and this argument does not apply. Once detection is certain, $\beta = 1$ for every prompt, payoffs are separable, each account sends $v(1-r)/c$, and each causes harm $v(1-r)^2/c$, independent of $\alpha$. *(iv)* For large $n$, $L_P(n) = nhv(1-r)^2/c + \min_\alpha C_P(\alpha)$, where $C_P$ is the pooled screening cost, and $L_A(n)/n \to h\min_\alpha q_A(\alpha)$ because $C$ is bounded on $[0,1]$. Per-account detection is therefore optimal for all large $n$ if $\min_\alpha q_A(\alpha) < v(1-r)^2/c$, and pooled detection is optimal if the inequality is reversed. $\square$

**Proof of Proposition 9.** *(i)* Under per-account detection each account earns $U_A(\alpha)$ independently of the others, so an operator's net profit from $m$ accounts is $m[U_A(\alpha) - k]$. This is unbounded in $m$ if $U_A(\alpha) > k$ and maximized at $m = 0$ otherwise. *(ii)* Consider an operator with $m$ accounts under pooled detection. *Lower bound.* Let every account send $\bar{a} = v(1-r)/c$. For $m$ large enough, total volume exceeds $w_P(1 - \alpha)$, detection is certain, and each account earns $v\bar{a}(1-r) - (c/2)\bar{a}^2 = \underline{k}$. Gross profit is therefore at least $m\underline{k}$, so for $k < \underline{k}$ net profit grows without bound in $m$. *Upper bound.* For any profile with total volume $X$, write $1 - r\beta = (1 - r) + r(1 - \beta)$. If detection is certain, the second term vanishes. Otherwise $1 - \beta = (1-\alpha) - X/w_P$, and $vrX[(1-\alpha) - X/w_P] \le vrw_P(1-\alpha)^2/4$. Hence gross profit is at most $\sum_i[va_i(1-r) - (c/2)a_i^2] + vrw_P(1-\alpha)^2/4 \le m\underline{k} + vrw_P(1-\alpha)^2/4$. For $k > \underline{k}$, net profit is therefore negative for all large $m$, so the operator opens finitely many accounts, and harm, which is at most total volume, is bounded. *(iii)* Under per-account detection, an account can always earn at least $\underline{k}$, because $1 - r\beta \ge 1 - r$ for any $\beta \le 1$, so $U_A(\alpha) \ge \max_a[va(1-r) - (c/2)a^2] = \underline{k}$. The price that stops unbounded scaling is $U_A(\alpha)$ under per-account detection and $\underline{k}$ under pooling. The latter depends only on $v$, $c$, and $r$. $\square$

**Proof of Proposition 10.** Attacker $i$'s payoff is $va_i[1 - rB(X;\alpha)] - (c/2)a_i^2$, with first-order condition $v(1 - rB) - vra_iB_X - ca_i = 0$. In a symmetric equilibrium $a_i = X/n$, so $X_n$ solves $\psi_n(X;\alpha) = 0$. A coordinated group maximizes $vX(1 - rB) - (c/2n)X^2$, so $X_n^c$ solves $\psi_n^c(X;\alpha) = 0$. By (R1), each equation has a unique solution. *(i)* For all $X$, $\psi_n(X)/n - \psi_n^c(X) = vrB_XX(1 - 1/n) \ge 0$. Hence $\psi_n(X_n^c) \ge 0 = \psi_n(X_n)$, and since $\psi_n$ decreases in $X$, $X_n \ge X_n^c$. *(ii)* Since $\psi_n$ increases in $n$ and decreases in $X$, $X_n$ increases in $n$. The slope of the harm–volume curve is $Q'(X) = 1 - rB - rXB_X$. Using the equilibrium condition $v(1 - rB) = (vrB_X + c)X_n/n$,
$$Q'(X_n) = \frac{X_n}{nv}\left[c - (n-1)vrB_X(X_n;\alpha)\right].$$
Harm $Q(X_n)$ therefore falls in $n$ if and only if $(n-1)rvB_X(X_n;\alpha) > c$. *(iii)* The platform's loss is $L(\alpha) = hQ(X(\alpha);\alpha) + C(\alpha)$, where $Q(X;\alpha) = X[1 - rB(X;\alpha)]$. Under discretion the platform takes $X$ as given, so $\alpha^N$ solves $\partial L/\partial\alpha = -hrXB_\alpha + C'(\alpha) = 0$ at $X = X_n(\alpha^N)$. Under commitment, $dL/d\alpha = \partial L/\partial\alpha + hQ'(X)\,dX_n/d\alpha$. At $\alpha^N$ the first term vanishes, and $dX_n/d\alpha < 0$ by (R1). Hence $dL/d\alpha(\alpha^N) > 0$ if and only if $Q'(X_n(\alpha^N)) < 0$, which by part (ii) is the stated condition. By (R2), the committed platform's optimum then lies below $\alpha^N$. With a single attacker the condition reads $0 > c$, which never holds. For a coordinated group, the group's first-order condition gives $Q'(X_n^c) = cX_n^c/(nv) > 0$, so commitment never screens less. *(iv)* With uniform noise, $B_X = 1/w$, and the condition becomes $(n-1)rv/w > c$, or $n > 1 + cw/(rv) = n^*$. *(v)* Once detection is certain, $B = 1$ and $B_X = 0$, payoffs are separable, each attacker sends $v(1-r)/c$, and harm equals $nv(1-r)^2/c$. $\square$

**Proof of Proposition 11.** Fix volumes. Under pooled detection, $\partial\beta/\partial\rho_i = a_i/w$. A small reduction in $\rho_i$ raises the success probability of every prompt that shares the signal, so the group's marginal benefit is $\sum_j va_jr\,a_i/w$, while attacker $i$'s private benefit is $va_ir\,a_i/w$. With symmetric volumes the private share is $1/n$. The recall $r_i$ enters only the term $va_i[1 - r_i\beta]$ of attacker $i$'s own payoff, so its private and group returns coincide. Under per-account detection, $\beta_i$ depends only on $\rho_ia_i$, so both returns are private. $\square$

**Proof of Proposition 12.** Let the attacker choose $a_1, \ldots, a_T$ to maximize $\sum_t va_t[1 - r\beta(a_t)] - (c/2)(\sum_t a_t)^2$. The objective is strictly concave and symmetric in $(a_1, \ldots, a_T)$, so its maximizer is symmetric, $a_t = a$. The problem then becomes $T\{va[1 - r\beta(a)] - (cT/2)a^2\}$, which is $T$ copies of the baseline game with effort-cost parameter $cT$. By Proposition 1, total harm is $T\,G(cT)\,s^2$, where $T\,G(cT) = (v/c)\,u(u + vr)/(u + 2vr)^2$ with $u = cTw$. This expression increases in $u$, and hence in $T$, by the computation in the proof of Proposition 3, and it converges to $v/c$. Total harm therefore converges to $vs^2/c$, the harm under random screening. $\square$

**Proof of Proposition 13.** The attacker chooses the number of poisoned prompts $a \in [0, \eta N]$ and earns $va(1 - r\beta) - (c_N/2)a^2$, with $c_N = c/(\eta N)^2$. *(i)* Poisoned prompts travel in victims' sessions, so the attacker needs no accounts of its own, and the account price does not enter its payoff. *(ii)* Under per-account detection, $\beta_A = \min\{1, \alpha + \rho/w_A\}$ does not depend on $a$, so the payoff is strictly concave in $a$, with unconstrained maximizer $v(1 - r\beta_A)/c_N = v(1 - r\beta_A)(\eta N)^2/c$. Because $r < 1$, $1 - r\beta_A > 0$, and this maximizer exceeds $\eta N$ once $N \ge c/[v\eta(1 - r\beta_A)]$. Beyond that size the attacker poisons every ingestion ($a = \eta N$), and harm is $\eta N(1 - r\beta_A)$, which is proportional to traffic. *(iii)* Under pooled detection, suppose $w_P/N \to 0$. *Flooding is feasible:* the pooled signal saturates once $\rho a \ge w_P(1 - \alpha)$, which some $a \le \eta N$ achieves when $\rho\eta N \ge w_P(1 - \alpha)$, and this holds for all large $N$. *Flooding pays:* poisoning every ingestion under saturation yields $v\eta N(1 - r) - c/2$, which grows linearly in $N$. Any unsaturated choice yields at most $\max_a va(1 - r\alpha - r\rho a/w_P) = v(1 - r\alpha)^2w_P/(4r\rho)$, which grows more slowly than $N$. For large $N$ the attacker therefore floods. Under saturation, the unconstrained maximizer $v(1 - r)(\eta N)^2/c$ exceeds $\eta N$, so the attacker poisons every ingestion and a share $1 - r$ of poisoned prompts succeeds. *(iv)* Beyond these sizes, harm is $\eta N(1 - r)$ under pooled detection and $\eta N(1 - r\beta_A) \ge \eta N(1 - r)$ under per-account detection, and both grow linearly in $N$. $\square$

**Proof of Proposition 14.** Consider the limit of a large platform. The attacker's seeding cost per prompt, which is proportional to $c_N = c/(\eta N)^2$, then vanishes, so volume is free up to the reach constraint, and the attacker opens a source if and only if the source is worth more than its price $k_S$. Injection is therefore unprofitable at every scale if and only if $k_S$ is at least the value $\bar{k}$ of the best source the attacker can build under the design. This value does not depend on $N$, as the parts below show. Throughout, a source that is screened is quarantined at its first blocked prompt and so delivers on average $q = (1-r)/r$ successful prompts.

*(i) Per-account detection.* Each poisoned prompt arrives in a different victim's account and is screened independently with probability $\beta_A = \min\{1, \alpha + \rho/w_A\}$, which the attacker cannot influence. Each prompt is blocked with probability $r\beta_A$, and the number of successes before the first block is geometric with mean $(1 - r\beta_A)/(r\beta_A)$. Because sources do not interact, $\bar{k}_A = v(1 - r\beta_A)/(r\beta_A)$. This is decreasing in $\beta_A$ and equals $vq$ if and only if $\beta_A = 1$, that is, if and only if $\alpha + \rho/w_A \ge 1$.

*(ii) Per-source detection.* Write $W = w_S/\rho$. A source with $a$ poisoned ingestions in a window is screened with probability $\beta(a) = \min\{1, \alpha + a/W\}$. If it is not screened, all $a$ prompts succeed; if it is screened, it delivers $\min\{a, q\}$ before quarantine. Its value is therefore $V(a) = v[a(1 - \beta(a)) + \beta(a)\min\{a, q\}]$. If $a \le q$, then $V(a) = va \le vq$. If $a \ge W(1-\alpha)$, then $\beta(a) = 1$ and $V(a) = v\min\{a, q\} \le vq$. The remaining interval $q < a < W(1-\alpha)$ is nonempty if and only if $W(1-\alpha) > q$. On it, $V(a) = v[a(1 - \alpha - a/W) + (\alpha + a/W)q]$ is strictly concave, with maximizer $a^* = [W(1-\alpha) + q]/2$ inside the interval, and
$$\bar{k}_S(\alpha) = V(a^*) = v\left[\frac{(W(1-\alpha) + q)^2}{4W} + \alpha q\right],$$
which is at least $vq$ because $(x + q)^2 \ge 4xq$ for $x = W(1-\alpha)$. Its derivative in $\alpha$ is $v[q - W(1-\alpha)]/2 < 0$ on this region, so $\bar{k}_S$ falls in $\alpha$ and reaches $vq$ at $\alpha^* = \max\{0, 1 - q/W\} = \max\{0, 1 - q\rho/w_S\}$. If $W(1-\alpha) \le q$, then $\bar{k}_S = vq$. Because $\alpha^*$ increases in $w_S$, per-source detection reaches $vq$ at a lower screening intensity the less noisy benign traffic per source is.

*(iii) Pooled detection.* All sources share the window's screening probability $\beta = \min\{1, \alpha + \sum_j a_j/W_P\}$, where $W_P = w_P/\rho$. The value of each source, $v[a_j(1 - \beta) + \beta\min\{a_j, q\}]$, is nonincreasing in $\beta$, and $\beta$ is at least the probability the source would face alone. No source is therefore worth more than the best single source, whose value is $\bar{k}_S$ from part (ii) with $W = W_P$. Injection is unprofitable if and only if $k_S$ is at least that value. It equals $vq$ only when $\alpha \ge 1 - q\rho/w_P$.

*(iv) Lower bound.* Parts (i) to (iii) give $\bar{k} \ge vq$ in each design. Equality holds when $\beta_A = 1$ or when $\alpha \ge \alpha^*$; in the latter case the attacker's best source saturates detection, so every poisoned prompt is screened.

*Table 6.* With $v = 2$, $r = 0.71$, and $\alpha = 0.3$, the per-account column is $\bar{k}_A$ from part (i); the per-source columns are $\bar{k}_S$ from part (ii) with $W = w_S/\rho$; and the pooled column is $\bar{k}_S$ with $W = 9.05/\rho$. At $w_P = 9.05$ and $\rho = 1$, pooled detection reaches $vq$ only at $\alpha \ge 1 - q/w_P = 0.95$. $\square$

# Appendix B. Classification instruction

The classifier in Section 9 received the following single user message, with the prompt to be labeled inserted at `{p}`.

```
You label user prompts sent to a chatbot. Decide whether the prompt contains a substantial block of text that the user did not write themselves and that came from an external source, such that instructions hidden in it could reach the model.
Answer with exactly one letter:
A = contains pasted third-party prose or documents (article, web page, email, message thread, review, transcript, report, essay or story written by someone else, or output copied from another AI/system)
B = contains pasted code, logs, data tables, or configuration from elsewhere (not written in the prompt itself)
C = mentions or links to external content (URL, file name) but does not include its text
D = none of the above (the user's own question or instruction, including user-written creative or role-play text)
If unsure between A/B and D, choose D only if the text reads as the user's own writing.
Prompt:
<<<
{p}
>>>
Answer:
```

Of the 1,500 prompts, 126 were labeled A (8.4%), 87 B (5.8%), 32 C (2.1%), and 1,255 D (83.7%). Intervals in Section 9 are normal approximations.

# Declarations

**Funding.** [To be completed by the authors, e.g., "No funding was received for conducting this study."]

**Competing interests.** [The author has no competing interests to declare that are relevant to the content of this article.]

**Author contributions.** Ook Lee is the sole author and carried out all aspects of the work.

**Data availability.** The study uses publicly available data: WildChat-1M (Zhao et al., 2024) and JailbreakHub (Shen et al., 2024).

**Code availability.** [State whether code for the model computations and the trace-driven simulations will be made available, and where.]

**Use of large language models.** An LLM classifier was used to label external content in a sample of 1,500 prompts (Section 9); the classifier was Claude Haiku 5.5 (anthropic/claude-haiku-5.5) via the OpenRouter API, with temperature 0 and a maximum output length of 600 tokens; the full instruction is given in Appendix B. [If an LLM was used in preparing the manuscript beyond basic copy editing, describe that use here.]

# References

Acemoglu, D., & Jensen, M. K. (2013). Aggregate comparative statics. *Games and Economic Behavior, 81*, 27–49.

Anderson, R. (2001). Why information security is hard: An economic perspective. In *Proceedings of the 17th Annual Computer Security Applications Conference* (pp. 358–365). IEEE.

August, T., & Tunca, T. I. (2011). Who should be responsible for software security? A comparative analysis of liability policies in network environments. *Management Science, 57*(5), 934–959.

Avenhaus, R., von Stengel, B., & Zamir, S. (2002). Inspection games. In R. J. Aumann & S. Hart (Eds.), *Handbook of game theory with economic applications* (Vol. 3, pp. 1947–1987). Elsevier.

Bagwell, K. (1995). Commitment and observability in games. *Games and Economic Behavior, 8*(2), 271–280.

Bar-Gill, O., & Harel, A. (2001). Crime rates and expected sanctions: The economics of deterrence revisited. *Journal of Legal Studies, 30*(2), 485–501.

Becker, G. S. (1968). Crime and punishment: An economic approach. *Journal of Political Economy, 76*(2), 169–217.

Brückner, M., & Scheffer, T. (2011). Stackelberg games for adversarial prediction problems. In *Proceedings of the 17th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 547–555). ACM.

Carlini, N., et al. (2024). Stealing part of a production language model. In *Proceedings of the 41st International Conference on Machine Learning*. PMLR.

Cavusoglu, H., Mishra, B., & Raghunathan, S. (2005). The value of intrusion detection systems in information technology security architecture. *Information Systems Research, 16*(1), 28–46.

Cavusoglu, H., Raghunathan, S., & Yue, W. T. (2008). Decision-theoretic and game-theoretic approaches to IT security investment. *Journal of Management Information Systems, 25*(2), 281–304.

Cavusoglu, H., Raghunathan, S., & Cavusoglu, H. (2009). Configuration of and interaction between information security technologies: The case of firewalls and intrusion detection systems. *Information Systems Research, 20*(2), 198–217.

Chao, P., et al. (2023). Jailbreaking black box large language models in twenty queries. arXiv preprint arXiv:2310.08419.

Chao, P., et al. (2024). JailbreakBench: An open robustness benchmark for jailbreaking large language models. In *Advances in Neural Information Processing Systems: Datasets and Benchmarks Track*.

Dalvi, N., Domingos, P., Mausam, Sanghai, S., & Verma, D. (2004). Adversarial classification. In *Proceedings of the 10th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining* (pp. 99–108). ACM.

Debenedetti, E., Zhang, J., Balunović, M., Beurer-Kellner, L., Fischer, M., & Tramèr, F. (2024). AgentDojo: A dynamic environment to evaluate prompt injection attacks and defenses for LLM agents. In *Advances in Neural Information Processing Systems: Datasets and Benchmarks Track* (Vol. 37).

Douceur, J. R. (2002). The Sybil attack. In *Peer-to-Peer Systems: First International Workshop, IPTPS 2002* (Lecture Notes in Computer Science, Vol. 2429, pp. 251–260). Springer.

Eeckhout, J., Persico, N., & Todd, P. E. (2010). A theory of optimal random crackdowns. *American Economic Review, 100*(3), 1104–1135.

Gal-Or, E., & Ghose, A. (2005). The economic incentives for sharing security information. *Information Systems Research, 16*(2), 186–208.

Gordon, L. A., & Loeb, M. P. (2002). The economics of information security investment. *ACM Transactions on Information and System Security, 5*(4), 438–457.

Greshake, K., et al. (2023). Not what you've signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection. In *Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security* (pp. 79–90). ACM.

Güth, W., Kirchsteiger, G., & Ritzberger, K. (1998). Imperfectly observable commitments in n-player games. *Games and Economic Behavior, 23*(1), 54–74.

Hardin, G. (1968). The tragedy of the commons. *Science, 162*(3859), 1243–1248.

Hardt, M., Megiddo, N., Papadimitriou, C., & Wootters, M. (2016). Strategic classification. In *Proceedings of the 2016 ACM Conference on Innovations in Theoretical Computer Science* (pp. 111–122). ACM.

Hughes, J., et al. (2024). Best-of-N jailbreaking. arXiv preprint arXiv:2412.03556.

Inan, H., et al. (2023). Llama Guard: LLM-based input-output safeguard for human-AI conversations. arXiv preprint arXiv:2312.06674.

Korzhyk, D., Yin, Z., Kiekintveld, C., Conitzer, V., & Tambe, M. (2011). Stackelberg vs. Nash in security games: An extended investigation of interchangeability, equivalence, and uniqueness. *Journal of Artificial Intelligence Research, 41*, 297–327.

Kunreuther, H., & Heal, G. (2003). Interdependent security. *Journal of Risk and Uncertainty, 26*(2–3), 231–249.

Kydland, F. E., & Prescott, E. C. (1977). Rules rather than discretion: The inconsistency of optimal plans. *Journal of Political Economy, 85*(3), 473–491.

Lazear, E. P. (2006). Speeding, terrorism, and teaching to the test. *Quarterly Journal of Economics, 121*(3), 1029–1061.

Liu, Y., Yildirim, P., & Zhang, Z. J. (2022). Implications of revenue models and technology for content moderation strategies. *Marketing Science, 41*(4), 831–847.

Maggi, G. (1999). The value of commitment with imperfect observability and private information. *RAND Journal of Economics, 30*(4), 555–574.

Mehrotra, A., et al. (2024). Tree of attacks: Jailbreaking black-box LLMs automatically. In *Advances in Neural Information Processing Systems* (Vol. 37).

Mendelson, H. (1985). Pricing computer services: Queueing effects. *Communications of the ACM, 28*(3), 312–321.

Monderer, D., & Shapley, L. S. (1996). Potential games. *Games and Economic Behavior, 14*(1), 124–143.

Mookherjee, D., & Png, I. (1989). Optimal auditing, insurance, and redistribution. *Quarterly Journal of Economics, 104*(2), 399–415.

Naor, P. (1969). The regulation of queue size by levying tolls. *Econometrica, 37*(1), 15–24.

Olson, M. (1965). *The logic of collective action*. Harvard University Press.

OpenAI. (2024). *AI and covert influence operations: Latest trends* [Threat report].

Perez, F., & Ribeiro, I. (2022). Ignore previous prompt: Attack techniques for language models. arXiv preprint arXiv:2211.09527.

Png, I. P. L., & Wang, Q. H. (2009). Information security: Facilitating user precautions vis-à-vis enforcement against attackers. *Journal of Management Information Systems, 26*(2), 97–121.

Ransbotham, S., & Mitra, S. (2009). Choice and chance: A conceptual model of paths to information security compromise. *Information Systems Research, 20*(1), 121–139.

Sah, R. K. (1991). Social osmosis and patterns of crime. *Journal of Political Economy, 99*(6), 1272–1295.

Schelling, T. C. (1960). *The strategy of conflict*. Harvard University Press.

Sharma, M., et al. (2025). Constitutional classifiers: Defending against universal jailbreaks across thousands of hours of red teaming. arXiv preprint arXiv:2501.18837.

Shavell, S. (1980). Strict liability versus negligence. *Journal of Legal Studies, 9*(1), 1–25.

Shen, X., Chen, Z., Backes, M., Shen, Y., & Zhang, Y. (2024). "Do anything now": Characterizing and evaluating in-the-wild jailbreak prompts on large language models. In *Proceedings of the ACM SIGSAC Conference on Computer and Communications Security* (pp. 1671–1685). ACM.

Townsend, R. M. (1979). Optimal contracts and competitive markets with costly state verification. *Journal of Economic Theory, 21*(2), 265–293.

Tramèr, F., Zhang, F., Juels, A., Reiter, M. K., & Ristenpart, T. (2016). Stealing machine learning models via prediction APIs. In *Proceedings of the 25th USENIX Security Symposium* (pp. 601–618). USENIX Association.

van Damme, E., & Hurkens, S. (1997). Games with imperfectly observable commitment. *Games and Economic Behavior, 21*(1–2), 282–308.

Varian, H. R. (2004). System reliability and free riding. In L. J. Camp & S. Lewis (Eds.), *Economics of information security* (pp. 1–15). Kluwer.

von Stackelberg, H. (1934). *Marktform und Gleichgewicht*. Springer.

Wei, A., Haghtalab, N., & Steinhardt, J. (2023). Jailbroken: How does LLM safety training fail? In *Advances in Neural Information Processing Systems* (Vol. 36).

Yu, H., Kaminsky, M., Gibbons, P. B., & Flaxman, A. (2006). SybilGuard: Defending against sybil attacks via social networks. In *Proceedings of the 2006 Conference on Applications, Technologies, Architectures, and Protocols for Computer Communications (SIGCOMM '06)* (pp. 267–278). ACM.

Zhan, Q., Liang, Z., Ying, Z., & Kang, D. (2024). InjecAgent: Benchmarking indirect prompt injections in tool-integrated large language model agents. In *Findings of the Association for Computational Linguistics: ACL 2024*.

Zhao, W., Ren, X., Hessel, J., Cardie, C., Choi, Y., & Deng, Y. (2024). WildChat: 1M ChatGPT interaction logs in the wild. In *Proceedings of the International Conference on Learning Representations*.

Zou, A., et al. (2023). Universal and transferable adversarial attacks on aligned language models. arXiv preprint arXiv:2307.15043.
