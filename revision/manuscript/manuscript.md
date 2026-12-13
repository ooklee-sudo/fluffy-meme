@title When the Platform Moves Underneath: Maintaining Complementary IT Assets Under Endogenous Release Cadence

@authors Anonymous submission for double-blind review

@abstract Firms increasingly build complementary assets, such as fine-tuned models, on foundation-model platforms that they do not control. When the provider retires a base model, the assets built on it must be moved or rebuilt. We study this post-adoption maintenance problem by combining the adopter's real option with the provider's choice of release cadence and compatibility support. At each retirement, a firm can copy its asset to the successor model, which is free but loses some value; transfer it with a costly tool that recovers a share $R$ of its value; or retrain it, an irreversible investment that lasts only until the next retirement. The retraining threshold rises with $R$, with the release rate, and with value volatility. A free copy weakly dominates immediate retraining, and a costly tool pays only for assets of intermediate value and only when its cost is below a bound $Γ$. A provider that captures part of enterprise surplus releases too often if and only if the average customer is harmed at the margin, which places the model in the literature on excessive upgrades. The maintenance channel adds two results to that literature: compatibility tools and release speed are strategic complements for any distribution of asset values, and better tools shift surplus away from firms with high-value assets, which retrain anyway. Under logit duopoly, each provider internalizes one-third of the marginal change in customer surplus, and providers can separate into a fast, compatible platform and a slow, stable one. Measurements on small open model pairs show how a firm can apply the rule.

@relevance Enterprises that fine-tune foundation models on a provider's platform lose those assets when the provider retires the base model, and the common response is to retrain every asset after every retirement. This paper gives managers a maintenance rule built on two quantities they can measure: how much of an asset's value a free copy to the new model recovers, and how much more a paid transfer tool recovers. Copy first and measure. Retrain only the assets whose value exceeds a threshold that rises with the provider's release pace. Pay for a transfer tool only when its cost is below a bound that the paper derives, a condition that can hold only for assets of intermediate value. The paper also shows that a provider's migration tools should be read as a signal of faster releases, and that the firms with the most valuable assets, which retrain regardless, can be made worse off by those tools. For these firms, a long-term-support commitment or a minimum notice period in the contract can be worth more than a better converter. Procurement should therefore negotiate release terms together with tooling, rather than treat the provider's release clock as given.

@keywords Compatibility, foundation models, IT platforms, planned obsolescence, platform governance, real options, software maintenance, technology management.

# Introduction

Research on IT platforms has mostly asked when and whether to adopt. Real options theory has been particularly useful for this question. A platform can be seen as a bundle of options for the firms that build on it [@fichman2004], and the right to delay an irreversible technology investment has value when standards keep moving [@benaroch1999], [@taudes2000]. We know much less about what happens after adoption, when the platform is replaced beneath assets that the adopter has already built and paid for.

Foundation models make this question pressing. Enterprises now fine-tune large language models through a provider's application programming interface (API) and serve the resulting models on the provider's infrastructure. The fine-tuned model is a complementary asset. It embodies the firm's data, task knowledge, and validation effort, but it runs only on the base model it was trained on. When the provider retires that base model, the asset goes with it. OpenAI, for example, shut down its original GPT-3 base models in January 2024 and told customers that fine-tuned versions of those models would have to be re-created on newer ones [@openai2023]. Microsoft states that fine-tuned models on its Azure OpenAI service follow the retirement schedule of their base model [@azure]. The usual engineering response is to retrain every asset after each retirement. This response treats the provider's release clock as a fact of nature and the retraining cost as an unavoidable operating expense. We argue that neither view is right.

Retraining is an irreversible investment with an uncertain payoff, and its useful life ends when the provider releases again. This is the textbook setting for real options [@mcdonald1986], [@dixit1994]. A firm does not have to retrain the moment a new model arrives. It can first copy its existing adapter onto the successor model, which costs nothing but recovers only part of the asset's value, or it can buy a transfer tool that recovers more. Each choice changes the value of waiting, and therefore changes when retraining becomes worthwhile.

The release clock, in turn, is set by someone. Providers release new models to win benchmarks, attract developers, and gain publicity, while much of the cost of each release falls on their enterprise customers. Compatibility tools, such as migration kits and converters, restore part of what a release destroys. For exactly this reason, they also change the provider's incentive to release. A better tool lowers the burden that the next release imposes on customers, which makes the next release easier for the provider to justify. Better compatibility can therefore leave some customers worse off.

We ask three questions. First, taking the release rate as given, when should a firm copy, transfer, or retrain an asset that expires at the next upgrade? Second, when the provider chooses the release rate, and possibly the quality of its compatibility tools, does it release too often, and how do better tools feed back into that choice? Third, when providers compete for enterprise customers and for a general-market prize tied to release speed, how much of the change in customer surplus do they take into account, and can they differentiate on speed and compatibility?

For the firm, the answer is an option rule. The retraining threshold is proportional to $1/(1−R)$ and rises with the release rate and with the volatility of the asset's value. Because a free copy preserves the right to retrain later, it weakly dominates immediate retraining for every asset value. A costly tool is worth buying only for assets in an intermediate band of values, and only when its cost is below a bound $Γ$ that we derive. For the provider, we show that a provider that captures a share of enterprise surplus releases too often if and only if the average customer is harmed by a faster clock at the margin. This result belongs to a long line of work on excessive upgrades and planned obsolescence [@ellison2000], [@choi1994], and we do not claim it as new. What the maintenance channel adds is a feedback between compatibility and speed. Compatibility tools and release speed are strategic complements for any distribution of asset values, so a better tool invites faster release. The faster clock hurts the firms with the most valuable assets, which retrain regardless and gain nothing from the tool. Under competition, each provider in a logit duopoly internalizes exactly one-third of the marginal change in customer surplus, and in a numerical example the providers separate into a fast, compatible platform and a slow, stable one.

Two sets of measurements discipline the model. Release histories of six open-weight model families give a pooled rate of about two main-line versions per year, which we use to calibrate the pace at which frontier models are replaced. Recovery measurements on open model pairs of 160 million to 3 billion parameters show that the size of the upgrade and the task, more than the transfer method, determine $R$. We present these measurements as an illustration of how a firm would apply the rule, not as estimates for production systems.

The paper makes three contributions to research on technology management. First, it extends the real options analysis of technology investment under anticipated innovation [@rajagopalan1999], [@kamrad2013] from the adoption decision to the maintenance of assets after adoption, and it characterizes the resulting policy regions without reference to any particular transfer algorithm. Second, it adds a maintenance channel to the literature on excessive upgrades. Over-release itself is known. What is new is that the compatibility tooling a provider supplies to ease its releases is a strategic complement of release speed, and that it shifts surplus from customers with high-value assets to those with mid-value assets. Third, it shows how much of the change in customer surplus competing providers take into account, and it identifies the speed–compatibility bundle as a dimension on which they can separate. This gives research on how complementors adapt to platform change [@kapoor2017], [@agarwal2026] a provider-side reason why fast and stable platforms coexist. For managers, the paper offers a maintenance policy whose default is a free copy and whose exceptions can be checked with two measured quantities.

The rest of the paper is organized as follows. Section II reviews related work. Section III describes the setting and two stylized facts. Section IV solves the firm's maintenance problem. Sections V and VI turn to a monopoly provider and to competing providers. Section VII reports robustness checks and extensions, Section VIII draws implications for research and practice, and Section IX concludes.

# Related Literature

## Real Options and Technology Investment

McDonald and Siegel [@mcdonald1986] and Dixit and Pindyck [@dixit1994] established that the right to delay an irreversible investment has value. The logic fits technology investment well, because implementation costs are partly sunk while standards keep changing [@dossantos1991], [@grenadier1997], [@benaroch1999], [@taudes2000], [@benaroch2001], [@fichman2004], [@kauffman2005], [@santiago2005]. Closest to our model are studies of adoption when a further innovation is expected. Rajagopalan [@rajagopalan1999] asks when to adopt new equipment when a better generation is anticipated, and Kamrad et al. [@kamrad2013] treat modular upgradeability as insurance against technological change. Tewari [@tewari2026] applies a similar lens to enterprise AI adoption. In this literature, digital options are capabilities that the adopter accumulates [@sambamurthy2003], [@fichman2004]. We shift the question from whether to adopt to how to maintain an asset that has already been built, when the platform under it is replaced at a rate that the asset's owner does not choose. We also make that rate endogenous, so that the life of the adopter's option becomes a choice variable of the provider.

## Excessive Upgrades, Compatibility, and Planned Obsolescence

Whether sellers introduce new versions too often is an old question in industrial organization. Fishman, Gandal, and Shy [@fishman1993] show that planned obsolescence can be the means by which a durable-goods monopolist sustains technological progress, so a short product life is not by itself inefficient. Choi [@choi1994] shows that, in the presence of network externalities, a monopolist's choice of compatibility between product generations can work as planned obsolescence by inducing customers to upgrade. Padmanabhan, Rajiv, and Srinivasan [@padmanabhan1997] offer a rationale for introducing products sequentially as upgrades and new releases. Ellison and Fudenberg [@ellison2000] show that a software seller may introduce upgrades more often than is socially optimal when compatibility across versions affects users.

Our over-release result (Proposition 3) belongs to this family. What differs is where the cost of a release falls and how the customer responds. In the models above, a new version imposes a cost through interoperability with other users or through the obsolescence of a durable good, and the customer responds with a purchase decision. In ours, a new version destroys a complementary asset that the customer built on the platform, and the customer responds by exercising a maintenance option with three actions: copy, transfer, or retrain. This difference produces two results that have no counterpart in the obsolescence literature. First, compatibility tooling and release cadence are strategic complements for any distribution of asset values (Proposition 4a). In Choi [@choi1994] and Ellison and Fudenberg [@ellison2000], incompatibility is the instrument of obsolescence. Here, compatibility tooling is a partial remedy that the provider itself supplies, and supplying it changes the provider's incentive to make its products obsolete. Second, the same improvement redistributes surplus from customers with high-value assets, who retrain regardless and now face a faster clock, to customers with mid-value assets, who use the tool (Proposition 4b). The welfare question is therefore not only whether the provider releases too often, but also who bears the cost of a remedy.

## Platform Governance and Complementor Adaptation

Compatibility choices shape adoption and competition [@katz1985], [@farrell1985]. Platform owners trade openness against control over complements [@parker2018], and platform architecture and governance coevolve with the environment [@tiwana2010], [@yoo2010]. Competing platforms can soften price competition through differentiation [@shaked1982] and compete for both sides of a market [@rochet2003], [@armstrong2006]. Migration kits, converters, and long-term-support commitments are boundary resources in the sense of Ghazawneh and Henfridsson [@ghazawneh2013], that is, resources the owner provides to support third-party development. That literature treats boundary resources mainly as instruments for attracting complementors. We show that they also change the owner's incentive to change the platform, so resource provision and platform evolution cannot be analyzed separately.

A growing body of research studies how complementors respond when the platform changes. Tiwana [@tiwana2015] relates platform architecture and governance to the evolution of complements. Kapoor and Agarwal [@kapoor2017] show that the structure and evolution of the iOS and Android ecosystems shape whether application developers sustain superior performance. Foerderer et al. [@foerderer2018] show that an owner's own action, in their case entry into a complement market, changes complementors' innovation. Agarwal and Ranganathan [@agarwal2026] study how complementors adapt to innovations in the platform's core components, including through multihoming. These studies treat platform change as a shock or as an owner action and examine how complementors respond. We model the complementor's response as an optimal stopping rule and ask how a provider that anticipates the rule sets the rate of change. Our predictions are therefore stated in the variables this literature studies. Complementors with mid-value assets should adapt by transfer, and those with high-value assets by rebuilding. High-value complementors should lean toward stable platforms when providers differentiate. The provision of migration tooling should precede faster change in the core.

## Model Maintenance and Adapter Transfer

Maintenance has long been recognized as a major cost of software assets [@swanson1976]. Studies of when to retrain a machine-learning model attribute the need to data drift and consider two actions, retrain or keep [@mahadevan2023], [@regol2025]. We attribute the need to platform replacement and add transfer as an intermediate action. Methods for moving low-rank adapters [@hu2022] between base models without retraining include distillation, subspace projection, and light remapping [@wang2024], [@farhadzadeh2025a], [@farhadzadeh2025b], [@li2025], [@xia2025], and Hochlehnert et al. [@hochlehnert2026] find that a naive copy is a strong baseline between related models. In our model, every such method is simply a pair $(R, C)$, which lets us study the economics without taking a position on the algorithm. Table I summarizes how the paper relates to these streams.

@table TABLE I | Positioning Relative to Prior Work
| Stream | Cost of a new version falls on | Customer's response | Release rate set by owner | Role of compatibility tools | Competing owners |
|---|---|---|---|---|---|
| Real options in IT [@benaroch1999], [@fichman2004] | Adoption timing | When to adopt | No | Not modeled | No |
| Anticipated innovation [@rajagopalan1999], [@kamrad2013] | Adoption timing | When to adopt; modularity | Exogenous arrival | Not modeled | No |
| Excessive upgrades and obsolescence [@fishman1993], [@choi1994], [@padmanabhan1997], [@ellison2000] | Interoperability or durable value | Purchase or upgrade | Yes | Incompatibility as instrument of obsolescence | Partly |
| Platform evolution and governance [@tiwana2010], [@parker2018] | Complementors, broadly | Not modeled as option exercise | Governance choice | Boundary resources | Partly |
| Complementor adaptation [@tiwana2015], [@kapoor2017], [@foerderer2018], [@agarwal2026] | Complementors' products | Adapt, exit, or multihome (empirical) | Taken as given | Not central | Yes |
| Model retraining [@mahadevan2023], [@regol2025] | Model performance (drift) | Retrain or keep | No provider | Not modeled | No |
| This paper | A complementary asset built on the platform | Copy, transfer, or retrain (option exercise) | Yes | Remedy supplied by provider; complement to cadence | Yes |
@note The table describes the emphasis of each stream. It does not claim that other streams cannot accommodate the elements in the last row.

# Setting and Stylized Facts

## Fine-Tuned Assets on a Provider's Platform

The unit of analysis on the demand side is a firm that operates one task-specific fine-tuned asset on a named base model served by a provider. We call the asset an adapter, as is common in practice, although nothing in the model depends on the fine-tuning method. An *epoch* is the interval between two successive retirements of the base model on which the firm is served. At the start of an epoch, the firm chooses a transfer method, and during the epoch it may retrain. When the base model is retired, the current adapter and any retraining investment can no longer be served, and a new epoch begins on the successor model. The provider earns revenue from enterprise fine-tuning and inference, which Section V captures through a share $θ$ of enterprise surplus. Section VII-G considers open-weight models, where the old base model remains available and expiry becomes the firm's own choice.

A transfer method $j$ is summarized by a recovery rate $R_{j} ∈ [0,1]$ and a cost $C_{j} ≥ 0$. Running the successor model without any adapter is always feasible and corresponds to $R = 0$, so a method whose measured recovery is negative is treated as having $R = 0$. A naive copy of the adapter weights is the method $(R_{C}, 0)$, and retraining costs $C_{N}$ and restores $R = 1$. The value flow $v$ that the adapter yields at the retrained level follows a geometric Brownian motion, $dv = gv dt + σv dW$. After a transfer, the firm loses a flow of $v(1−R)$ until it retrains or the epoch ends. The discount rate is $ρ$, with $ρ + μ > g$, and retirements arrive as a Poisson process with intensity $μ$ when $μ$ is taken as given. Section V makes $μ$ endogenous. Model behavior can also change without a formal release [@chen2024]; in the model, such drift is part of the volatility $σ$.

## Stylized Fact 1: About Two Main-Line Releases per Year, More Regular Than Poisson

Retirement schedules are published by provider and model, but they are not yet available in a consistent form for enough providers to estimate $μ$ directly. We therefore measure the pace at which frontier models are replaced. We recorded the date on which the weights of each new main-line version of six open-weight families first became publicly available, from each family's first release through 28 September 2026. The primary definition counts a new version of the family's main general-purpose text model. A broad definition adds refreshed checkpoints and reasoning variants. The replication package lists every date, and Appendix E describes how selected dates were checked against vendor announcements. Because providers usually keep an older model available for some time after its successor appears, retirements are less frequent than releases, and the calibrated $μ$ should be read as an upper benchmark.

@table TABLE II | Estimated Upgrade Intensity, Primary Definition (Window to 28 September 2026)
| Family | $n$ | $T$ (years) | $\hat{μ}$ | 95% CI | Mean gap (months) | CV of gaps |
|---|---|---|---|---|---|---|
| Llama | 6 | 3.59 | 1.67 | [0.61, 3.64] | 7.2 | 0.61 |
| Gemma | 3 | 2.60 | 1.15 | [0.24, 3.37] | 10.4 | 0.50 |
| Phi | 4 | 3.05 | 1.31 | [0.36, 3.36] | 9.1 | 0.18 |
| Qwen | 8 | 3.15 | 2.54 | [1.10, 5.00] | 4.7 | 0.44 |
| Mistral | 8 | 3.00 | 2.66 | [1.15, 5.25] | 4.5 | 0.70 |
| DeepSeek | 7 | 2.83 | 2.47 | [0.99, 5.10] | 4.9 | 0.31 |
| Pooled | 36 | 18.23 | 1.97 | — | 6.1 | 0.46 |

The pooled rate is 1.97 releases per year, and a likelihood-ratio test does not reject a common primary rate across families ($χ^{2}(5) = 3.43$, $p = 0.63$). The rate was 2.18 before 2025 and 1.82 afterward ($p = 0.62$). Under the broad definition, the pooled rate rises to 3.40, and family rates differ ($p = 0.04$). Gaps between releases are more regular than an exponential distribution would imply, with a mean coefficient of variation of 0.46 (Fig. 1). Platforms can also stop releasing: at the end of the window, Llama had gone 17.8 months without a new open-weight main-line release.

@figure fig1_releases.png | Open-weight release histories, 2023 to September 2026. Filled circles are primary or origin releases; diamonds are counted only under the broad definition.

## Stylized Fact 2: Recovery Falls Sharply With Upgrade Size

We measured recovery on open model pairs that share a tokenizer. For each pair, a rank-8 low-rank adapter [@hu2022] was trained on the source model, retrained on the target model, copied to the target, and transferred with a calibration method. The calibration method matches, layer by layer, the change in hidden activations that the source adapter produces on unlabeled task prompts. A ridge term anchors its solution to the naive copy, so the method reduces to copying as the penalty grows. Its cost consists of forward passes plus per-layer linear algebra. Recovery is $R = (L_{0} − L_{m})/(L_{0} − L_{retrain})$, where $L$ is the held-out negative log-likelihood, $L_{0}$ is the loss of the target model without an adapter, and $L_{m}$ is the loss after method $m$. Each pair was run with three to five seeds, which resample the training and calibration rows and the training order. Appendix C gives the protocol and all results.

The first group of pairs uses Pythia-160M [@biderman2023] checkpoints upgraded to the final checkpoint by continued training, together with two base-to-instruct pairs (SmolLM2-360M [@benallal2025] and Qwen2.5-0.5B [@qwen2024]), on math reasoning (GSM8K [@cobbe2021]). After the two small continued-training upgrades, copy recovered 0.948 and 0.923 of the retraining gain (seed means, with 95% intervals of [0.93, 0.97] and [0.90, 0.94]). After the large Pythia upgrade, copy recovered only 0.404 ([0.31, 0.50]), while the calibration method recovered 0.725 ([0.64, 0.81]) and beat copy in all five seeds. The base-to-instruct pairs fell in between, with copy at 0.73 to 0.75 and a gain of at most 0.04 from the calibration method. Compute-only cost ratios of the calibration method were 0.35 to 0.61 of retraining. These ratios overstate the economic ratio, because they leave out data acquisition and revalidation, which a retraining project also requires. Small upgrades therefore look like a high-$R$ free copy, whereas large upgrades open a gap that a costly method can fill if, and only if, its cost is below $Γ$.

Larger models (Pythia-1.4B, Qwen2.5-1.5B, Qwen2.5-3B, and SmolLM2-1.7B) show the same ordering but a much smaller gap. Copy recovered 0.987 after the small Pythia-1.4B upgrade and 0.786 after the large one, compared with 0.40 for the 160M model. The calibration method improved on copy by at most 0.03 in the Pythia pairs and by 0.01 for Qwen2.5-1.5B, and it did not improve on copy for Qwen2.5-3B. Base-to-instruct pairs varied widely. Copy recovered 0.81 for Qwen2.5-1.5B and 0.65 for Qwen2.5-3B, whereas for SmolLM2-1.7B the copied adapter performed worse than no adapter at all, because the instruct model already scores well without one and the retraining gain is small (0.08 nats).

Two further tasks, dialogue summarization (DialogSum [@chen2021]) and text-to-SQL (sql-create-context [@sqlcc]), confirm that the default of copying holds after small upgrades: copy recovered 91 to 97 percent of the retraining gain on all three tasks. After the large upgrade of the 160M model, copy recovered 0.35 on summarization, 0.40 on math reasoning, and 0.67 on SQL, and the calibration method added a similar 0.28 to 0.32 on each. In the larger models, the picture depends on the task. After the large Pythia-1.4B upgrade, copy recovered 0.99 on SQL and 0.79 on math reasoning, but only 0.12 on summarization, with an interval that spans zero. For base-to-instruct pairs on summarization, copy recovered between −0.06 and 0.63, and the calibration method never improved on it reliably. The room for a costly method thus depends on the size of the upgrade, the task, and the scale of the model. These are the measured inputs $(R, C)$ that Section IV feeds into the firm's problem. The calibration method itself is not a contribution of this paper.

# The Firm's Maintenance Option

Let $k(R) = (1−R)/(ρ + μ − g)$ be the expected present-value multiplier on the flow lost until the next retirement. The underlying asset of the retraining option is $k(R)v$, its strike is $C_{N}$, and it expires at the next retirement. Let $β > 1$ be the positive root of

$$ \frac{1}{2}σ^{2}β(β − 1) + gβ − (ρ + μ) = 0. | 1

**Proposition 1 (Maintenance option).** (a) For a firm operating at recovery $R < 1$, it is optimal to retrain the first time $v$ reaches

$$ v^{*}(R) = \frac{β}{β − 1} \, \frac{C_{N}}{k(R)}. | 2

For $v < v^{*}$, the option value is $F(v) = (kv^{*} − C_{N})(v/v^{*})^{β}$. (b) The threshold $v^{*}(R)$ is increasing in $R$, in $μ$, and in $σ$, and it strictly exceeds the net present value (NPV) threshold $C_{N}/k(R)$.

Better transfer raises the threshold because the asset is partly rescued already and may be rescued again at the next retirement, so waiting is worth more. At $ρ = 0.10$, $g = 0.20$, $σ = 0.40$, and $μ = 2$, one has $β ≈ 4.43$ and $β/(β − 1) ≈ 1.29$, so the threshold is about 29 percent above the NPV rule. Write $W_{j}(v)$ for the expected total cost of transferring with method $j$ and then following the optimal retraining rule. For $v < v^{*}_{j}$, $W_{j}(v) = C_{j} + k_{j}v − F_{j}(v)$; otherwise $W_{j}(v) = C_{j} + C_{N}$.

**Proposition 2 (Copy dominance and the costly-transfer band).** (a) For all $v$, $W_{C}(v) ≤ C_{N}$, with equality only for $v ≥ v^{*}_{C}$. Immediate retraining is therefore optimal only above the copy threshold. (b) A method $A$ with $R_{A} > R_{C}$ has a nonempty set of values $v$ at which it is uniquely optimal only if $C_{A} < Γ(R_{A}, R_{C})$, the largest reduction in expected cost that $A$ can deliver relative to both copy and immediate retraining. When this set exists, it lies strictly between the copy region and the immediate-retraining region.

Table III illustrates the policy regions at the family-specific intensities of Table II. The recovery rates in the table are illustrative values between the small- and large-upgrade measurements, and the cost of the transfer tool is 5 percent of retraining. The transfer-optimal band widens as releases become more frequent, because each retraining investment then lasts a shorter time.

@table TABLE III | Firm Policy Regions at Family-Specific $μ$ ($R_{copy} = 0.57$, $R_{transfer} = 0.78$, $C_{A} = 0.05 C_{N}$)
| Family | $\hat{μ}$ | $v^{*}$ copy | $v^{*}$ transfer | Transfer-optimal band | $Γ$ |
|---|---|---|---|---|---|
| Gemma | 1.15 | 3.50 | 6.90 | 0.25 to 5.66 | 0.38 |
| Phi | 1.31 | 3.91 | 7.72 | 0.29 to 6.37 | 0.39 |
| Llama | 1.67 | 4.84 | 9.55 | 0.37 to 7.95 | 0.40 |
| DeepSeek | 2.47 | 6.87 | 13.55 | 0.56 to 11.49 | 0.42 |
| Qwen | 2.54 | 7.05 | 13.90 | 0.57 to 11.77 | 0.42 |
| Mistral | 2.66 | 7.35 | 14.49 | 0.60 to 12.33 | 0.42 |
@note Values $v$ are in units of the retraining cost $C_{N}$.

When we feed the measured $(R, C)$ pairs into the same formulas, a transfer-optimal region appears only after the large Pythia-160M upgrade. There, the bound is $Γ = 0.45$ at the seed-mean recovery rates, above the compute-only cost ratio of 0.36, and the transfer-optimal band is $v ∈ [2.2, 4.5]$ in units of retraining cost. The ordering is the same in each of the five seeds, with $Γ$ between 0.37 and 0.50. The result is nevertheless sensitive to measurement error. At the least favorable corner of the two 95 percent intervals, $Γ = 0.22$, which is below the cost ratio. For the two small upgrades and the two base-to-instruct pairs, $Γ$ lies between 0 and 0.12, and no costly method has a market. For the larger models, $Γ$ is about 0.07 for Pythia-1.4B after the large upgrade, about 0.04 for Qwen2.5-1.5B, and zero for Qwen2.5-3B and SmolLM2-1.7B. Across all 24 pair–task combinations, a costly method pays in two (the large upgrade of the 160M model on math reasoning and on SQL), and a third case is borderline. These numbers show how a firm would use Proposition 2. They do not show that costly tools rarely pay in production, where models are larger, training is longer, and upgrades may change the vocabulary so that a copy is impossible ($R_{C} = 0$).

# A Monopoly Provider Chooses Cadence and Compatibility

To keep the provider's problem tractable, we use the static limit $σ = g = 0$ of Section IV, in which the retraining threshold collapses to $\hat{v} = C_{N}(ρ + μ)/(1 − R)$. Section VII-D re-optimizes the provider's problem with the dynamic threshold and finds that intensities change by less than 1 percent.

A mass $n$ of firms each operate one adapter. Their values $v$ are constant and distributed with cumulative distribution function $F$. Each upgrade permanently raises every firm's flow by $δ$, and we write $b = δ/ρ^{2}$ for the present value of a unit intensity of such gains. A firm retrains if and only if $v ≥ \hat{v}$. The present value of a cost $w$ incurred at every Poisson upgrade is $(μ/ρ)w$, so the maintenance burden $m(μ, v; R)$ is $μC_{N}/ρ$ for retraining firms and $(1 − R)vμ/[ρ(ρ + μ)]$ for transferring firms. Net surplus is $s(μ, v; R) = bμ − m(μ, v; R)$. The burden of a transferring firm is concave in $μ$ and saturates at $(1 − R)v/ρ$, whereas the burden of a retraining firm is linear and unbounded. A retraining firm is therefore harmed by more frequent releases whenever $b < C_{N}/ρ$.

The provider earns a direct return $ψμ$ from the general market, bears a development cost $cμ^{2}/2$, and captures a share $θ ∈ (0, 1]$ of expected enterprise surplus. A social planner has the same objective with $θ = 1$.

**Proposition 3 (Cadence and over-release).** (a) The provider's intensity $μ_{V}$ solves $ψ − cμ + θn(b − ∂E[m]/∂μ) = 0$. Movement of $\hat{v}$ has no first-order effect on $E[m]$, because the two options have equal burden at $\hat{v}$. When $v ∼ U[0, \bar{v}]$ with some retraining and $κ(ρ + μ) ≤ 1$,

$$ E[m] = \frac{μC_{N}}{ρ}\left(1 − \frac{κ(ρ + μ)}{2}\right), \\ κ = \frac{C_{N}}{(1 − R)\bar{v}}, | 3

and $μ_{V} = (ψ + θX)/(c − θY)$, with $X = n[b − (C_{N}/ρ)(1 − κρ/2)]$ and $Y = nC_{N}κ/ρ$, provided $c > θY$. (b) If the planner's objective is concave, $μ_{V} > μ_{P}$ if and only if $E[s_{μ}(μ_{V}, v)] < 0$, that is, if and only if the average customer is harmed at the margin. Under the uniform specification, this condition is equivalent to $cX + ψY < 0$. Because $κ$ rises with $R$, better transfer shrinks the region of over-release.

**Proposition 4 (Complementarity and distribution).** Suppose that $F$ puts positive mass on both sides of $\hat{v}$, so that some firms transfer and some retrain. (a) *Strategic complementarity:* $dμ_{V}/dR > 0$ for any such $F$. If all firms retrain or all transfer, $R$ has no effect on the provider's problem and $dμ_{V}/dR = 0$. (b) *Distribution:* a small increase in $R$ has a direct effect and a cadence effect. A firm that retrains before and after the change receives no direct effect, and if $b < C_{N}/ρ$ it is made strictly worse off. A transferring firm with $v → 0$ gains from both effects. In the over-release region, the cadence effect is negative on average, so mean surplus can fall even as $R$ improves.

The intuition is simple. Easier transfer lowers the marginal burden of a release. The provider internalizes the share $θ$ of that reduction and therefore releases more often, while the firms that cannot use the tool bear the faster clock. Table IV shows the provider's and the planner's intensities in a uniform example, and Fig. 2 shows the resulting change in surplus across firms when $R$ rises from 0.5 to 0.7.

@table TABLE IV | Monopoly Intensity by Recovery Rate ($ρ = 0.10$, $C_{N} = 1$, $v ∼ U[0, 40]$, $b = 7$, $ψ = 6$, $c = 2$, $θ = 0.5$)
| $R$ | $μ_{V}$ | $μ_{P}$ | Retraining boundary $\hat{v}$ at $μ_{V}$ | Over-release? |
|---|---|---|---|---|
| 0.3 | 2.48 | 1.84 | 3.68 | Yes |
| 0.5 | 2.58 | 2.02 | 5.36 | Yes |
| 0.7 | 2.86 | 2.61 | 9.85 | Yes |
| 0.8 | 3.30 | 4.08 | 16.98 | No |

@figure fig2_distribution.png | Change in firm surplus when $R$ rises from 0.5 to 0.7 under the monopoly best response. The dashed and dotted lines mark the retraining boundary before and after the change. Firms that retrain, with $v$ above about 9.57, lose through the cadence effect.

# Competing Providers and the One-Third Rule

Two providers first choose intensities (and, later, compatibilities) simultaneously and then set enterprise prices. Firms then choose a provider and stay with it. A firm of value $v$ obtains $s(μ_{i}, v; R_{i}) − p_{i} + ηε_{i}$ from provider $i$, where the $ε_{i}$ are independent and identically distributed Gumbel shocks. A general-market prize $H$ is split between the providers by a Tullock contest [@tullock1980] in intensities. Let $a ≥ 0$ denote the planner's marginal valuation of the general-market benefit of intensity.

**Proposition 5 (One-third rule and efficiency).** Let $R$ be exogenous and common to both providers. In a symmetric subgame-perfect equilibrium, (a) prices are $p^{*} = 2η$, independent of $μ$ and $R$; (b) $μ^{*}$ satisfies $H/(4μ^{*}) + (n/3)E[s_{μ}] − cμ^{*} = 0$; and (c) each provider internalizes the marginal change in enterprise surplus with weight exactly one-third, regardless of $η$ and $F$. (d) If the planner's objective is concave, the symmetric equilibrium over-releases if and only if $a + (n/6)E[s_{μ}] − H/(4μ^{*}) < 0$.

Over-release under competition has two sources: rent-seeking in the release race, and under-internalization of enterprise surplus, with a weight of one-third against the planner's weight of one-half per provider. The weight of one-third comes from the way a logit price response splits a quality advantage. One-third of the advantage goes to price, one-third to market share, and the rest stays with customers.

**Proposition 6 (Complementarity under competition).** Under the condition of Proposition 4, $dμ^{*}/dR > 0$ in the symmetric equilibrium. If $b < C_{N}/ρ$, firms that keep retraining lose when $R$ improves. Evaluated at the same $μ$, the rebound $dμ^{*}/dR$ is smaller than the monopoly rebound whenever $θ ≥ 1/3$.

Competition dampens the feedback but does not remove it. Raising $R$ from 0.5 to 0.7 raises $μ^{*}$ only from 0.928 to 0.952, compared with 2.58 to 2.86 under monopoly (Fig. 3).

@figure fig3_complementarity.png | Equilibrium release intensity as a function of $R$ under monopoly and symmetric duopoly ($H = 10$). Complementarity is positive in both cases, but the slope is an order of magnitude flatter under competition.

**Numerical Finding 1 (Differentiation).** Suppose that each provider also chooses $R_{i}$ at cost $Z(R) = zR^{2}/(1 − R)$. The symmetric candidate is an equilibrium when the release race is weak and fails when the race is of intermediate intensity. In the latter case, an asymmetric equilibrium appears, with a frontier provider that is fast and compatible and a stable provider that is slow and sparse. Mid-value transferring firms sort to the frontier provider, while the highest-value retraining firms lean toward the stable provider. When the race is very intense, both providers become fast and compatible.

This is a grid-search finding at one parameterization rather than a theorem, and multiple equilibria exist at some values of $H$. With $z = 0.1$ and $η = 10$, the asymmetric pair at $H = 20$ is approximately $(μ, R) = (2.50, 0.96)$ for the frontier provider and $(1.38, 0.08)$ for the stable provider. Prices are 26.4 and 17.3, and mean customer value is 18.2 on the frontier platform and 22.8 on the stable platform. Fig. 4 shows how firms sort.

@figure fig4_sorting.png | Logit probability of choosing the frontier provider in the asymmetric example ($H = 20$). Mid-value firms lean toward the frontier provider, and high-value firms that retrain lean toward the stable provider.

# Robustness and Extensions

## Regular Arrivals

Stylized Fact 1 shows that releases are more regular than a Poisson process. Replacing the exponential epoch length with a gamma distribution matched to each family's mean gap and coefficient of variation, or with a deterministic gap, changes the loss multiplier $E[∫_{0}^{τ} e^{−(ρ−g)t} dt]$ very little. The ratio to the Poisson value is between 0.96 and 0.99 for the gamma case and between 0.95 and 0.98 for the deterministic case (0.979 and 0.974 for the pooled data), so the average burden barely moves. What regularity changes is timing. With a predictable release, the retraining threshold should rise as the date approaches [@rajagopalan1999], so the time-homogeneous $v^{*}$ should be read as an average over the epoch.

## Threshold Loss

Suppose the adapter creates value only above a quality floor $R_{min}$, so that effective recovery is 0 when $R < R_{min}$ and $R$ otherwise. Then $k$ and $v^{*}$ jump when a method crosses the floor. A large upgrade that drops copy below the floor but leaves a costly method above it widens $Γ$. Linear loss thus understates the value of transfer exactly when the upgrade is large. It does not overturn the weak dominance of copy as long as copy itself stays above the floor.

## Switching Between Providers

Section VI assumes that a firm stays with its first provider. Consider a two-period variant in which providers choose $(μ_{i}, R_{i})$ and prices in period 0, and firms then choose a provider. After the first upgrade, a firm may switch at a cost $ω(R_{from}, R_{to})$, which we interpret as the labor of rebuilding the complementary asset on the rival stack. A transfer technology that works across stacks lowers $ω$. Two first-order effects follow without solving the full game. First, portability intensifies price competition. A lower $ω$ makes period-0 demand more responsive to period-1 quality and price, because the period-1 outside option is closer. In the logit model, this amounts to a fall in the effective $η$ on the continuation component, so symmetric prices fall below $2η$ and customers capture more of any quality gain. Second, portability reduces the private return to compatibility investment. The demand derivative $∂D_{i}/∂R_{i}$ splits into an own-customer maintenance effect (the channel of Section V) and a switching-in effect. The second is business-stealing. In a symmetric equilibrium it is a transfer and does not enter welfare, but it does enter the provider's private return to $R$. As $ω → 0$, differences in $R$ can no longer support a price gap, so the cost $Z'(R)$ becomes harder to recoup, and compatibility investment falls even though its social return, a lower maintenance burden, remains. The one-third weight is therefore an upper bound on under-internalization only inside the no-switching game. We do not claim a closed-form analogue of Proposition 5 under switching.

## The Provider's Problem With the Dynamic Threshold

Replacing $\hat{v}$ with $v^{*}(R; μ)$ inside the static present-value arithmetic and re-optimizing $ψμ − cμ^{2}/2 + θn(bμ − E[m])$ lets the provider respond to a threshold that depends on $μ$. The result is still a proxy, because the firm's option value is not the full infinite-horizon object. Intensities move by less than 1 percent. In the example of Table IV, $μ_{V}$ is 2.472, 2.574, 2.846, and 3.279 under the proxy, against 2.475, 2.579, 2.855, and 3.295 under the static cutoff. The slope $dμ_{V}/dR$ from $R = 0.3$ to $0.7$ is 0.95 under the static cutoff and 0.93 under the proxy, and finite-difference estimates of $∂^{2}E[m]/∂μ∂R$ at $(R, μ) = (0.5, 2)$ are −2.05 and −2.02. Complementarity is therefore not an artifact of dropping volatility.

## Logit Specificity of One-Third

The one-third weight rests on two logit facts: the own-price markup $p = 2η$ at the symmetric point, and the way a quality shock splits, one-third into price and one-third into share. Under Hotelling competition the analogous weight differs, and pure-strategy price equilibria fail when $η$ is small relative to value heterogeneity. The rule should be read as follows: competing providers internalize a constant that is strictly less than one-half, and in the standard discrete-choice model that constant is one-third.

## Parameter Grid and Alternative Value Distributions

The numerical illustrations use one parameter vector and uniformly distributed values. To check that Propositions 3 and 4 do not depend on these choices, we solved the monopoly problem on a grid of $ρ ∈ \{0.05, 0.10, 0.20\}$, $b ∈ \{2, 4, 7, 10, 14\}$, $ψ ∈ \{0, 3, 6, 9\}$, $c ∈ \{1, 2, 4\}$, $θ ∈ \{0.25, 0.5, 0.75\}$, and $R ∈ \{0.1, 0.3, 0.5, 0.7, 0.8\}$, under six value distributions with mean 20: uniform on $[0, 40]$, exponential, gamma with shape 3, lognormal with $s = 0.5$ and $s = 1$, and Pareto with tail index 2.5. The code reproduces Table IV and the static values of Section VII-D exactly.

The grid has 2,700 points per distribution, or 16,200 in all. We count results in two units, because the propositions are stated at different levels. Proposition 3(b) is a statement about a point. Proposition 4(a) is a statement about how the solution moves between adjacent values of $R$, so its unit is an $R$-interval (2,160 per distribution), and an interval can be used only when the hypotheses hold at both of its endpoints. Of the 16,200 points, 6,633 satisfy the hypotheses: both the provider's and the planner's objectives are concave over the whole intensity grid, and both maximizers are interior. Appendix D gives the reason for every exclusion. Three results follow. First, the over-release criterion of Proposition 3(b) agrees with the direct comparison of $μ_{V}$ and $μ_{P}$ at all 6,633 valid points, including 40 ties. Second, of the 5,112 valid intervals, $dμ_{V}/dR$ is positive in 4,759, zero in 353, and negative in none. Every zero interval is degenerate: at both endpoints, either the mass of transferring firms is at most $10^{−6}$ (lognormal with $s = 0.5$, 37 intervals) or $\hat{v}$ lies below the Pareto lower bound so that every firm retrains (316 intervals). This is the case excluded in the statement of Proposition 4. Third, over-release does not depend on one parameter vector. It occurs at 23 to 33 percent of valid points, depending on the distribution, and in the uniform case it arises when $b$ is below roughly $C_{N}/ρ$ (Fig. 5b), the region in which retraining firms are harmed at the margin.

@figure fig5_robustness.png | Robustness of the monopoly results. (a) Equilibrium intensity as a function of $R$ under six value distributions with a common mean (baseline parameters $ρ = 0.10$, $b = 7$, $ψ = 6$, $c = 2$, $θ = 0.5$). (b) Difference between provider and planner intensity for uniform $F$; the black line is the over-release boundary.

## Open Weights: Expiry as a Choice

With open-weight base models, the old weights remain available, so a release does not force expiry. Suppose that at each release a firm may stay on the old base model, forgoing the gain $b$ per unit intensity that the release brings, or move and bear the maintenance burden $m(μ, v; R)$. The firm moves if and only if $bμ > m$, so the burden a release imposes is $\min\{m, bμ\}$, and each firm's surplus is $\max\{bμ − m, 0\} ≥ 0$. Two results follow. First, over-release disappears. A firm that moves has $s_{μ} = b − m_{μ} > 0$, because $m$ is linear (retraining) or concave (transfer) in $μ$ with $m < bμ$, and a firm that stays is unaffected. Hence $E[s_{μ}] ≥ 0$, and by Proposition 3(b) the provider releases weakly less often than the planner. Second, complementarity survives. In the baseline of Table IV, the provider's intensity rises with $R$ for $b ∈ \{4, 7, 10\}$ (for $b = 7$, from 3.14 at $R = 0.3$ to 3.55 at $R = 0.8$) and stays below the planner's (3.29 to 4.35). Over-release therefore requires that staying on an old model be costly, whether through forced retirement, the end of security support, or competitors who serve the newer model. This is why we take the closed-API setting as primary: it is the case in which the release clock is imposed on the firm. We have checked these two results numerically only at the baseline parameters, and we state them as a remark rather than a proposition.

# Implications for Research and Practice

## Implications for Research

*Post-adoption value.* The real options view of IT platforms has concentrated on when to adopt. Our results show that the maintenance decision has an option structure of its own. A free partial transfer rules out blanket retraining, and a costly tool survives only in a bounded intermediate band. Empirical work on the value of IT assets should therefore measure recovery under upgrades, not only the timing of adoption.

*Platform governance.* Release cadence and compatibility support are governance instruments that the provider sets jointly, and the provision of boundary resources [@ghazawneh2013] should be modeled as endogenous to platform evolution rather than as a fixed offer. Treating the two separately misses their complementarity and the distributional consequence that follows.

*Complementor adaptation and platform competition.* The model gives research on complementor adaptation [@kapoor2017], [@agarwal2026] three testable predictions. Announcements of migration or compatibility tooling should be followed by higher release frequency. Customers with the highest-value retrained assets should be the most likely to object to such tooling, or to multihome toward stable platforms. And when providers separate on the speed–compatibility bundle, studies of platform choice should consider heterogeneity at the level of the asset as well as at the level of the customer.

## Implications for Practice

The main prescription is a default that each firm must check against its own measurements: when a free copy recovers most of the value, copy. Five implications follow, and none of them depends on a particular transfer algorithm.

1. **Measure copy first.** Reuse the existing adapter on the new base model as the first step, and measure its recovery on a sample of tasks. By Proposition 2(a), this weakly dominates immediate retraining for every asset value, because the right to retrain later is kept. Compare the copied adapter with the new model run without any adapter. In one of our illustrative pairs, the copy was worse than no adapter, and the right default there is the base model.
2. **Retrain only above the threshold, not at every upgrade.** Retraining is optimal only for assets whose value exceeds $v^{*}$, which is higher than the NPV threshold and rises with the release rate and with volatility (Proposition 1). A portfolio of adapters should be triaged by value relative to retraining cost, with the provider's release rate setting the boundaries.
3. **Buy transfer tools only against a measured $Γ$.** A costly tool can pay only in an intermediate band of values and only when its measured cost satisfies $C_{A} < Γ(R_{A}, R_{C})$. Because $Γ$ depends on the size of the upgrade and on the task, and because in our illustration it changed sign within its confidence interval in the one case where a tool paid, a firm should estimate $Γ$ on its own assets after each major release rather than adopt a policy from published benchmarks.
4. **Treat release cadence as part of procurement.** Provider-supplied migration tools should be expected to come with faster releases (Proposition 4a). Owners of the highest-value assets, who retrain anyway, can be made worse off by those tools. For such owners, a contractual cap on retirement frequency, a minimum notice period, or a long-term-support line can be worth more than a better converter.
5. **Segment and time.** If providers separate into frontier and stable platforms, high-value and regulated adapters belong on the stable line and mid-value adapters on the frontier line. When the next dated retirement is near, retraining of adapters close to $v^{*}$ should be deferred.

# Limitations and Conclusion

The analysis has several limitations. We take value to be linear in $R$. The provider's problem is solved in the static limit, with a dynamic-threshold proxy in Section VII-D. The asymmetric compatibility equilibrium is numerical, and the switching game is characterized only to first order. Upgrade intensity is calibrated from open-weight release dates, which bound the pace of retirements from above; provider retirement schedules are the natural direct measure and should be collected systematically. The recovery measurements are small in scale: models of 160 million to 3 billion parameters, three tasks, three to five seeds, short training, and upgrades within a tokenizer. Upgrades that change the vocabulary, where a copy is not possible, fall outside the measurements; in the model they correspond to $R_{C} = 0$, where Proposition 2 implies that either a costly method or retraining is used. The first empirical priorities are to estimate $(g, σ)$ from service logs, to compile a historical cost accounting of copy versus retraining at every upgrade on a real adapter portfolio, and to test Proposition 4(a) by asking whether the introduction of provider-supplied migration tooling predicts a subsequent change in release frequency.

The practical message of the paper is a default, free copy, and its theoretical claim is not that any particular converter is optimal. The claim is that complementary assets on an evolving platform create a maintenance option; that a free partial transfer already rules out blanket retraining; that a costly converter has a market only in a bounded intermediate band; and that a provider facing that band will use improvements in the converter to release faster. Competing providers internalize a fixed fraction of the resulting change in customer surplus, which is one-third in the logit model. Platforms are not only bundles of options for adopters [@fichman2004]; they are also the agents that choose how fast those options expire.

@references

@appendix Appendix A: Proofs of Propositions 1 to 6

**Proof of Proposition 1.** (a) In the continuation region, the option satisfies the Bellman equation $ρF = gvF' + \frac{1}{2}σ^{2}v^{2}F'' + μ(0 − F)$. The Euler equation is (1). Of its two roots, the negative root is ruled out by $F(0) = 0$. Value matching $F(v^{*}) = kv^{*} − C_{N}$ and smooth pasting $F'(v^{*}) = k$ with $F = Av^{β}$ give $A(v^{*})^{β} = kv^{*} − C_{N}$ and $Aβ(v^{*})^{β−1} = k$, hence (2). The quadratic identity $ρ + μ − g = (β − 1)(g + \frac{1}{2}σ^{2}β)$ gives the equivalent form in terms of $ρ + μ − g$.

(b) Write $v^{*} = h(K)C_{N}/(1 − R)$ with $K = ρ + μ$ and $h(K) = (K − g)β/(β − 1)$. (i) $v^{*}$ is proportional to $1/(1 − R)$ and hence increasing in $R$. (ii) By the implicit function theorem, $β'(K) = 1/Q'(β)$ with $Q'(β) = (g + \frac{1}{2}σ^{2}β) + \frac{1}{2}σ^{2}(β − 1) > 0$. Substituting $K − g = (β − 1)(g + \frac{1}{2}σ^{2}β)$ shows that $h'(K) > 0$, so $v^{*}$ is increasing in $μ$. (iii) At any fixed $β > 1$, $Q$ is increasing in $σ$ and $Q' > 0$ at the root, so $β$ is decreasing in $σ$. Because $β/(β − 1)$ is decreasing in $β$, the threshold increases in $σ$. (iv) $β/(β − 1) > 1$ gives the strict excess over the NPV threshold. ∎

**Proof of Proposition 2.** (a) An option is worth at least its immediate exercise value, so $F_{C}(v) ≥ k_{C}v − C_{N}$, that is, $W_{C}(v) ≤ C_{N}$. Equality holds only for $v ≥ v^{*}_{C}$. (b) Any $v$ at which $A$ is uniquely optimal must satisfy $W_{A}(v) < \min\{W_{C}(v), C_{N}\}$. Because $W_{A}(v) = C_{A} + (k_{A}v − F_{A}(v))$, the highest $C_{A}$ that can satisfy the inequality for some $v$ is

$$ Γ = \sup_{v}\left(\min\{W_{C}(v), C_{N}\} − (k_{A}v − F_{A}(v))\right). | A1

The maximizer cannot lie in $v ≥ v^{*}_{C}$, where both copy and immediate retraining cost $C_{N}$ and $W_{A} ≥ C_{A}$, nor at $v = 0$, where $W_{A} = C_{A} > W_{C} = 0$ whenever $C_{A} > 0$. Hence the $A$-region, when nonempty, is intermediate. ∎

**Proof of Proposition 3.** (a) The provider's first-order condition is $ψ − cμ + θn(b − ∂E[m]/∂μ) = 0$. At $\hat{v}$ the two options have equal burden, so the Leibniz term from moving $\hat{v}$ vanishes. Under the uniform law with $κ(ρ + μ) ≤ 1$,

$$ E[m] = \int_{0}^{\hat{v}} \frac{(1 − R)vμ}{ρ(ρ + μ)} \frac{dv}{\bar{v}} \\ + \int_{\hat{v}}^{\bar{v}} \frac{μC_{N}}{ρ} \frac{dv}{\bar{v}} \\ = \frac{μC_{N}}{ρ}\left(1 − \frac{κ(ρ + μ)}{2}\right). | A2

Then $∂E[m]/∂μ = (C_{N}/ρ)(1 − κρ/2) − μC_{N}κ/ρ$, which produces $X$, $Y$, and the closed form. Concavity requires $c > θY$. (b) Substituting the provider's first-order condition into the planner's derivative gives $\mathcal{W}'(μ_{V}) = (1 − θ)nE[s_{μ}(μ_{V})]$, which is negative if and only if $μ_{P} < μ_{V}$ when $\mathcal{W}$ is concave. For the uniform case, write $μ(θ) = (ψ + θX)/(c − θY)$. Then $dμ/dθ$ has the sign of $cX + ψY$, which does not depend on $θ$. Thus $μ(θ) > μ(1)$ for $θ < 1$ if and only if $cX + ψY < 0$. ∎

**Proof of Proposition 4.** (a) $dμ_{V}/dR = −Π_{μR}/Π_{μμ}$ with $Π_{μμ} < 0$. Differentiating the first-order condition with respect to $R$ gives $Π_{μR} = −θn \, ∂^{2}E[m]/∂μ∂R$. Holding $\hat{v}$ fixed, the first term of this cross-partial is negative, because a higher $R$ lowers the marginal burden of transferring firms. The second term comes from $∂\hat{v}/∂R = C_{N}(ρ + μ)/(1 − R)^{2} > 0$. At $\hat{v}$, a transferring firm's marginal burden $C_{N}/(ρ + μ)$ lies below a retraining firm's $C_{N}/ρ$. Raising $\hat{v}$ therefore replaces a high marginal burden with a lower one, which again lowers $∂E[m]/∂μ$. Both terms vanish if no firm transfers or no firm retrains. Hence $Π_{μR} > 0$ and $dμ_{V}/dR > 0$ when $F$ puts mass on both sides of $\hat{v}$. (b) Differentiate $s(μ_{V}(R), v; R)$ and use part (a). A retraining firm has $∂s/∂R|_{μ} = 0$ and $s_{μ} = b − C_{N}/ρ$, which is negative under the maintained condition. A transferring firm with $v → 0$ has $s_{μ} → b > 0$ and a strictly positive direct effect. Average surplus moves with $E[s_{μ}]dμ_{V}/dR$ plus the average direct effect, and the first term is negative in the over-release region. ∎

**Proof of Proposition 5.** (a)–(c) At the symmetric point every type chooses each provider with probability $φ(v) = 1/2$, so the price first-order condition $p = ηE[φ]/E[φ(1 − φ)]$ gives $p = 2η$. Raising $μ_{1}$ slightly gives $∂E[φ]/∂μ_{1} = E[s_{μ}]/(4η)$ and $∂E[φ(1 − φ)]/∂μ_{1} = 0$. To first order, the price subgame responds as if every firm received the same quality advantage $dδ = E[s_{μ}]dμ_{1}$. In a logit duopoly, a quality advantage $dδ$ yields $d(p_{1} − p_{2}) = (2/3)dδ$, $dp_{1} = dδ/3$, and $dφ_{1} = dδ/(12η)$. Enterprise profit therefore changes by $φ \, dp_{1} + p_{1} dφ_{1} = dδ/3$. The race term contributes $H/(4μ)$ at the symmetric point. (d) At the symmetric point, the planner's marginal welfare per provider is $a + (n/2)E[s_{μ}] − cμ$. Substituting $cμ^{*}$ from part (b) gives $a + (n/6)E[s_{μ}] − H/(4μ^{*})$, which is negative if and only if $μ^{*} > μ_{P}$ when the planner's objective is concave. ∎

**Proof of Proposition 6.** Let $Φ(μ, R)$ be the left-hand side of the duopoly first-order condition. Then $Φ_{R} = −(n/3)∂^{2}E[m]/∂μ∂R > 0$ by the proof of Proposition 4. Apply the implicit function theorem with $Φ_{μ} < 0$. The comparison of slopes follows from $E[s_{μμ}] > 0$ (convexity of $s$ in $μ$ for retraining firms, together with the race term). ∎

Numerical Finding 1 is a grid search, not a proof, and the switching extension in Section VII-C is a first-order characterization, not an equilibrium existence result.

@appendix Appendix B: Endogenous Compatibility

**Proposition B1 (Endogenous compatibility).** If the provider also chooses $R$ at an increasing convex cost $Z(R)$, its objective is supermodular in $(μ, R)$ and has increasing differences in $(μ, ψ)$. The largest and smallest optimizers $(μ^{*}, R^{*})$ are therefore nondecreasing in $ψ$.

*Proof.* $Π(μ, R; ψ) = ψμ − cμ^{2}/2 − Z(R) + θnE[s(μ, v; R)]$ is supermodular in $(μ, R)$ by Proposition 4(a), has increasing differences in $(μ, ψ)$, and has a zero cross-partial in $(R, ψ)$. Topkis's theorem [@milgrom1994] yields monotonicity of the extremal optimizers in $ψ$. Holding $μ$ fixed, $Π_{Rθ} = −n∂E[m]/∂R > 0$. ∎

@appendix Appendix C: Recovery Measurements

All runs use a short training budget (500 training problems, 300 AdamW steps, rank-8 LoRA on every linear layer of the decoder, 128 unlabeled calibration prompts) in float32 on a single GPU. The 200 evaluation rows are fixed; seeds resample the training and calibration rows and the training order. The Pythia-160M pairs use public checkpoints at steps 73,000, 113,000, and 133,000, each upgraded to step 143,000 (labeled +70k, +30k, and +10k). The Pythia-1.4B pairs use the same design. Prompts are "Question: … Answer:" for GSM8K, "Summarize the dialogue. … Summary:" for DialogSum (test split, maximum length 512 tokens), and "Schema: … Question: … SQL:" for sql-create-context, which has no test split; for it, a fixed pool of 2,000 rows is held out for evaluation. A seed is dropped when its retraining gain is less than half the median gain of the same pair, because the recovery ratio is meaningless once the retraining benchmark has failed. This rule dropped one seed (Pythia-160M +30k on SQL) and none in the other cells. Compute-only cost ratios are wall-clock ratios from CPU runs; on a GPU, the fixed overhead of the calibration method dominates and the ratio is not informative. The cost reference for $Γ$ is 0.36, the CPU ratio measured for the 160M to 0.5B models, applied to every task and, for lack of a CPU measurement at that scale, to the larger models. $Γ$ is computed from seed-mean recovery rates clipped to [0, 1) and is set to zero when copy recovers more than 0.95, where it is numerically unstable and copy already recovers essentially everything.

@table TABLE V | Recovery and the Bound $Γ$ for 24 Pair–Task Combinations
| Pair | Task | Seeds | $R_{C}$ [95% CI] | $R_{A}$ [95% CI] | $Γ$ | Tool pays |
|---|---|---|---|---|---|---|
| Pythia-160M +10k | DialogSum | 5 | 0.96 [0.85, 1.06] | 0.93 [0.84, 1.03] | 0.00 | No |
| Pythia-160M +10k | GSM8K | 5 | 0.95 [0.93, 0.97] | 0.94 [0.92, 0.97] | 0.00 | No |
| Pythia-160M +10k | SQL | 5 | 0.97 [0.78, 1.16] | 0.97 [0.78, 1.16] | 0.00 | No |
| Pythia-160M +30k | DialogSum | 5 | 0.91 [0.81, 1.01] | 0.91 [0.80, 1.02] | 0.03 | No |
| Pythia-160M +30k | GSM8K | 5 | 0.92 [0.90, 0.94] | 0.94 [0.92, 0.96] | 0.12 | No |
| Pythia-160M +30k | SQL | 4 | 0.95 [0.76, 1.14] | 0.96 [0.77, 1.15] | 0.24 | No |
| Pythia-160M +70k | DialogSum | 5 | 0.35 [0.22, 0.48] | 0.64 [0.54, 0.73] | 0.36 | Borderline |
| Pythia-160M +70k | GSM8K | 5 | 0.40 [0.31, 0.50] | 0.72 [0.64, 0.81] | 0.45 | Yes |
| Pythia-160M +70k | SQL | 5 | 0.67 [0.54, 0.81] | 0.95 [0.88, 1.03] | 0.82 | Yes |
| SmolLM2-360M instruct | DialogSum | 5 | 0.63 [0.57, 0.68] | 0.60 [0.55, 0.65] | 0.00 | No |
| SmolLM2-360M instruct | GSM8K | 5 | 0.73 [0.70, 0.77] | 0.73 [0.69, 0.77] | 0.00 | No |
| SmolLM2-360M instruct | SQL | 5 | 0.89 [0.82, 0.96] | 0.90 [0.84, 0.96] | 0.04 | No |
| Qwen2.5-0.5B instruct | DialogSum | 5 | −0.06 [−0.39, 0.27] | −0.04 [−0.33, 0.26] | 0.00 | No |
| Qwen2.5-0.5B instruct | GSM8K | 5 | 0.74 [0.57, 0.92] | 0.78 [0.61, 0.95] | 0.10 | No |
| Qwen2.5-0.5B instruct | SQL | 5 | 0.76 [0.65, 0.88] | 0.77 [0.65, 0.88] | 0.01 | No |
| Pythia-1.4B +10k | GSM8K | 5 | 0.99 [0.95, 1.03] | 0.99 [0.95, 1.03] | 0.00 | No |
| Pythia-1.4B +70k | DialogSum | 3 | 0.12 [−0.37, 0.62] | 0.28 [−0.16, 0.72] | 0.12 | No |
| Pythia-1.4B +70k | GSM8K | 5 | 0.79 [0.72, 0.85] | 0.81 [0.75, 0.86] | 0.07 | No |
| Pythia-1.4B +70k | SQL | 3 | 0.99 [0.91, 1.08] | 0.99 [0.90, 1.09] | 0.00 | No |
| Qwen2.5-1.5B instruct | DialogSum | 3 | 0.22 [−0.47, 0.91] | 0.09 [−0.56, 0.75] | 0.00 | No |
| Qwen2.5-1.5B instruct | GSM8K | 5 | 0.81 [0.58, 1.04] | 0.82 [0.59, 1.05] | 0.04 | No |
| Qwen2.5-1.5B instruct | SQL | 3 | 0.92 [0.72, 1.12] | 0.92 [0.71, 1.12] | 0.00 | No |
| SmolLM2-1.7B instruct | GSM8K | 5 | −1.32 [−1.79, −0.85] | −1.45 [−1.99, −0.91] | 0.00 | No |
| Qwen2.5-3B instruct | GSM8K | 4 | 0.65 [0.40, 0.89] | 0.62 [0.36, 0.89] | 0.00 | No |
@note "Tool pays" means that $Γ$ exceeds the cost reference of 0.36. The Pythia-160M +70k case on DialogSum is borderline ($Γ = 0.356$ against a measured ratio of 0.359 for that pair). Recovery above one is sampling noise around full recovery. For SmolLM2-1.7B, the copied adapter has a higher held-out loss (about 0.77) than the target without any adapter (0.677), and the retraining gain is only about 0.08, so the ratio is large and negative; in the model this pair has $R_{C} = R_{A} = 0$.

@appendix Appendix D: Parameter Grid

A point is valid if the provider's and the planner's objectives are concave over the whole intensity grid ($μ ∈ [0, 40]$ in steps of 0.005) and both maximizers are interior. A point is a corner if the provider or the planner prefers $μ = 0$ or the upper end of the grid. An interval $[R_{k}, R_{k+1}]$ is valid if both endpoints are valid. All distributions have mean 20, and $C_{N} = n = 1$. A slope counts as zero if its absolute value is below $10^{−6}$, and a point is a tie if $|μ_{V} − μ_{P}| ≤ 10^{−6}$. In every row of Table VI, Points = Valid + Excluded; in every row of Table VII, Intervals = Valid + Excluded and Valid = Positive + Zero + Negative.

@table TABLE VI | Grid Points and the Over-Release Criterion (Proposition 3(b))
| Distribution | Points | Valid | Excl.: provider nonconcave | Excl.: planner nonconcave | Excl.: corner | Over-release share | Ties | Criterion agrees |
|---|---|---|---|---|---|---|---|---|
| Uniform [0, 40] | 2,700 | 1,463 | 60 | 103 | 1,074 | 0.33 | 6 | 1,463 of 1,463 |
| Exponential | 2,700 | 1,300 | 260 | 282 | 858 | 0.30 | 0 | 1,300 of 1,300 |
| Gamma, shape 3 | 2,700 | 1,221 | 144 | 171 | 1,164 | 0.28 | 0 | 1,221 of 1,221 |
| Lognormal, $s = 0.5$ | 2,700 | 1,095 | 269 | 299 | 1,037 | 0.29 | 7 | 1,095 of 1,095 |
| Lognormal, $s = 1.0$ | 2,700 | 1,098 | 280 | 321 | 1,001 | 0.23 | 0 | 1,098 of 1,098 |
| Pareto, tail index 2.5 | 2,700 | 456 | 1,354 | 543 | 347 | 0.31 | 27 | 456 of 456 |

@table TABLE VII | Grid Intervals and the Sign of $dμ_{V}/dR$ (Proposition 4(a))
| Distribution | Intervals | Excl.: an endpoint invalid | Valid | Positive | Zero | Zero and degenerate | Negative |
|---|---|---|---|---|---|---|---|
| Uniform [0, 40] | 2,160 | 1,003 | 1,157 | 1,157 | 0 | 0 | 0 |
| Exponential | 2,160 | 1,160 | 1,000 | 1,000 | 0 | 0 | 0 |
| Gamma, shape 3 | 2,160 | 1,200 | 960 | 960 | 0 | 0 | 0 |
| Lognormal, $s = 0.5$ | 2,160 | 1,323 | 837 | 800 | 37 | 37 | 0 |
| Lognormal, $s = 1.0$ | 2,160 | 1,323 | 837 | 837 | 0 | 0 | 0 |
| Pareto, tail index 2.5 | 2,160 | 1,839 | 321 | 5 | 316 | 316 | 0 |
@note "Degenerate" means that, at both endpoints, essentially no firm transfers (mass below $\hat{v}$ at most $10^{−6}$) or every firm retrains, the case excluded by the hypothesis of Proposition 4. The Pareto distribution has few valid points because its heavy tail makes the objectives nonconcave over much of the grid; its zero intervals are those in which $\hat{v}$ lies below the Pareto lower bound of 12.

@appendix Appendix E: Release Dates and Replication Materials

The release-date window ends on 28 September 2026. The primary definition counts a new version of the family's main general-purpose text model. LLaMA 1 research-license weights are counted as the origin release; instruct-only twins and additional sizes are excluded from the primary count; and QwQ, DeepSeek-R1, and refreshed checkpoints are counted only under the broad definition. Selected dates were checked against vendor announcements, including Llama 3.3 (6 December 2024), Gemma 4 (2 April 2026), and DeepSeek-V4.1-Flash (10 September 2026); the remaining dates are listed with their sources in the replication package.

The replication package reproduces Tables II to VII and the figures that come from the model. It contains the scripts for the model, the numerical analysis, and the parameter grid; the multi-seed driver and aggregation scripts for the model-pair experiments; the family-level release counts; and the saved numerical output, including per-seed result files. It does not contain model weights or training logs, which can be regenerated from public checkpoints with the supplied scripts. No proprietary or subscription data are used.
