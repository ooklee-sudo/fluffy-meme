---
title: "Price commitment, rejection costs, and capacity in AI inference markets: Implications for switching and routing policy"
---

# Abstract {.unnumbered}

Open-weight large language models are served by many independent hosts that post per-token prices and are reached through routers that send a request to another host when the first is full. Policy toward cloud and AI markets has focused on switching costs. We ask how switching, the frequency of repricing, and routers' treatment of capacity errors shape prices and investment when capacity takes time to install and cannot be shed for free. We model two hosts that post prices and adjust discrete serving capacity with a lag and sunk costs while demand moves among three regimes, and we compute Markov perfect equilibria with logit payoff shocks. When installed capacity falls short of demand, the reservation price strictly dominates lower prices, so frictionless switching does not discipline prices during scarcity. Equilibrium capacity under price competition is never below the efficient level. When hosts commit to prices between revisions, prices and profit rise at customers' expense. Capacity exceeds the efficient level only when a host is penalized for requests that it turns away and a rival then serves, as when routers demote hosts for every capacity error; commitment lowers the penalty at which this overbuilding starts. When only requests that no host serves are penalized, capacity is efficient and commitment is a pure transfer. Routers' rules for capacity errors are therefore a lever on investment, not only on service quality. We discuss implications for switching remedies, repricing rules, and router governance.

**Keywords:** artificial intelligence; cloud computing; switching costs; capacity investment; price competition; Edgeworth cycles; digital platforms

# 1. Introduction

Most discussion of competition in artificial intelligence (AI) concerns the frontier: who trains the most capable models, and whether the cloud providers that finance them can tie developers to their infrastructure (Competition and Markets Authority [CMA], 2025; Federal Trade Commission [FTC], 2025). A second market has grown underneath it. Once a model's weights are published, anyone with graphics processing units (GPUs) can serve it, and models such as Llama 3.3 70B and the DeepSeek families are now offered by dozens of independent hosts through near-identical application programming interfaces (APIs). Developers reach these hosts directly or through routers that list each host's per-token price and, when the chosen host rejects a request for lack of capacity, forward it to another (OpenRouter, 2026a). The product is the same across hosts, the price is posted, and switching is automated. On its face this is close to the textbook conditions for price competition to work.

Two features complicate that picture. First, capacity is lumpy and slow. A host serves a model on replicas, each a fixed bundle of GPUs, and adding one means securing hardware, deploying, and testing, while releasing one early forfeits part of a reservation contract. Second, posted prices are revised far less often than demand moves. In a community-maintained record of hosts' API list prices, the recorded price of a given model at a given host changes in only 1.7% of host-months, and four in five host-model series observed for at least six months show no recorded change at all (Section 2.2). The record is noisy, but it is consistent with prices that stay fixed for long stretches. Prices that stay in force between revisions are, in effect, commitments.

These features bear directly on current policy. The European Union (EU) Data Act removes switching charges between data processing services from 12 January 2027 (Regulation (EU) 2023/2854, Art. 29), the CMA (2025) found that technical and commercial barriers to switching weaken competition in cloud services, and the FTC (2025) examined how cloud providers' investments in AI developers may raise switching costs. All three treat switching as the main lever. Whether easier switching lowers prices, however, depends on whether rival capacity exists to switch to, and that capacity is itself an equilibrium choice that responds to how prices are set.

We study this interaction in a dynamic game between two hosts. In each period a host posts a price from a finite grid and chooses whether to add a replica, retire one, or hold. Requests go to the cheaper host until its capacity binds and then spill to the rival, which is the router's fallback. A host that turns away requests its price attracted incurs a rejection cost, which we interpret as the loss of routing priority that routers impose on hosts that return capacity errors. Capacity arrives with a one-period lag and changing it costs a sunk amount. We compute stationary Markov perfect equilibria (MPE) with extreme-value payoff shocks, first with simultaneous pricing in every period and then with prices committed between alternating revisions, as in Maskin and Tirole (1988).

The paper makes three contributions to the policy debate.

First, frictionless switching does not discipline prices when aggregate capacity is short of demand. When the two hosts together cannot serve the market, the reservation price strictly dominates every lower price, because undercutting wins no extra volume (Proposition 2). The logic is that of Kreps and Scheinkman (1983), but its policy reading is specific: portability rules help customers only in states in which rival capacity is idle.

Second, price competition does not lead hosts to underinvest. Because demand is inelastic up to the reservation price, the capacity that maximizes joint profit is also the capacity that maximizes total surplus, and equilibrium capacity under price competition is at least that large in every setting we solve. Competition transfers surplus to customers without starving the market of capacity, and when it overshoots, the cost is modest (about 4% of total surplus in the base case).

Third, and most important for policy design, how often hosts reprice and how routers treat capacity errors interact. Committing to prices between revisions raises prices and industry profit at the expense of customers. What it does to capacity depends on who bears the cost of a rejected request (Section 6.4). If only requests that no host serves are penalized, capacity is efficient under both pricing protocols at every penalty level, and commitment transfers about 2 units of surplus per period from customers to hosts. If instead a host is penalized for every request it turns away, even when a rival serves it, hosts overbuild once the penalty is large enough, and commitment lowers the threshold at which this happens; at the base penalty, committed pricing carries about one replica more than simultaneous pricing and loses about 11% of total surplus relative to the efficient level. Routers' demotion rules, which are private governance choices made for reliability, therefore determine whether slow repricing comes with wasteful capacity or only with higher prices.

We are explicit about what the paper does not do. Parameters are illustrative, not estimated; the comparison with data is qualitative; results that depend on the coarseness of the price grid are reported as such and are not used for policy conclusions; and the analytical results on committed pricing hold in a two-price benchmark whose conditions are not met in the numerical settings, so they illustrate a mechanism rather than establish the numerical findings (Section 5.3).

The paper proceeds as follows. Section 2 describes the market, and Section 3 relates the paper to the literature and the policy debate. Section 4 presents the model and Section 5 the analytical results. Section 6 reports the numerical results. Section 7 discusses policy implications, Section 8 limitations, and Section 9 concludes.

# 2. The market for open-weight model inference

## 2.1. Providers, customers, transactions, and capacity

We study serverless API inference for open-weight language models. Table 1 maps each element of the model to this market.

**Table 1.** The model and the market for open-weight model inference.

| Model element | Market counterpart |
|---|---|
| Providers | Independent hosts serving the same open-weight model through an API (specialist inference providers and, for some models, cloud platforms) |
| Customers | Developers and firms sending inference requests, directly or through a router |
| Transaction | One request served at the posted per-token price of the host that serves it |
| Homogeneous service | Identical model weights; differences in quantization, latency, and context length are abstracted from (Section 8) |
| Posted price | Per-million-token list price, published by the host and by routers |
| Capacity unit (node) | One model replica, a fixed bundle of GPUs with a throughput of κ requests per period |
| Provisioning lag | Securing GPUs, deploying, and load-testing a new replica |
| Contraction cost | Forfeited share of a GPU reservation released before its term |
| Overflow routing | Router fallback to another host when the first returns a rate-limit or capacity error |
| Rejection cost ψ | Loss of routing priority after capacity errors; service credits owed to contracted customers |
| Duopoly | The two hosts that carry most traffic for a given model family (Section 8) |

We do not model GPU rental markets, in which the traded unit is hardware time rather than a served request, or hyperscalers' capital expenditure, which serves many products at once. Open-weight inference is the segment of AI infrastructure in which the assumptions of a homogeneous good and costless overflow are most defensible, because the weights are identical across hosts and routing between them is automated.

## 2.2. Prices and repricing

We constructed a monthly panel of list prices from the public version history of the LiteLLM price file, a community-maintained record of per-token prices used by developers to track costs across providers (BerriAI, 2026). For each month from September 2023 to November 2026 we take the last recorded version of the file and, for each host and model family, the lowest listed price among the host's variants of that model, expressed as a blended price per million tokens with three input tokens for every output token. Gateways that resell other hosts' capacity are excluded. Table 2 summarizes four widely served families.

**Table 2.** Host prices for four open-weight model families (US dollars per million tokens, blended 3:1 input:output).

| Model family | First month with ≥ 5 hosts | Hosts | Median price [IQR] | November 2026: hosts | Median price [IQR] |
|---|---|---|---|---|---|
| Llama 3.1 70B | Aug 2024 | 5 | 0.99 [0.64–1.00] | 12 | 0.70 [0.35–0.74] |
| Llama 3.3 70B | Jan 2025 | 5 | 0.72 [0.71–0.88] | 26 | 0.71 [0.20–0.75] |
| DeepSeek V3 | Jul 2025 | 7 | 0.90 [0.39–1.62] | 16 | 0.54 [0.42–0.94] |
| DeepSeek R1 | Jul 2025 | 7 | 0.96 [0.63–3.18] | 18 | 1.10 [0.91–2.36] |

*Note.* IQR: interquartile range across hosts. Source: monthly snapshots of the LiteLLM price file (BerriAI, 2026); code: `panel.py`. The record is maintained by contributors and may lag providers' own price changes.

Three patterns stand out. First, the number of hosts serving a family grows quickly after release; across six families the panel contains 37 distinct hosts. Second, prices are revised rarely: across 1,603 host-family-months in which a host lists the same family in consecutive months, the recorded price changes in 1.7%, and 84 of the 104 host-family series observed for at least six months show no recorded change at all. Third, prices remain dispersed: in November 2026 the interquartile range spans a factor of more than three for Llama 3.3 70B. Because contributors may miss or delay some changes, the true frequency of revisions may be somewhat higher, and the figures should be read as descriptive.

The first two patterns motivate the model: many hosts serve the same weights, and posted prices stay in force for long periods, so they act as commitments. The third, persistent dispersion, is something a homogeneous-good model cannot explain; we return to it in Section 8.

## 2.3. Routing and capacity errors

When a host is saturated it returns a rate-limit error (HTTP status 429), and a router retries the request at another host. The documentation of OpenRouter, a widely used router, makes both halves of this explicit. Among the inputs that determine each host's share of traffic it lists "how often the provider rejects requests with a 429 because it is out of capacity", and it states that "a burst of 429s or a jump in latency briefly lowers a provider's share", that "a provider whose errors or 429s are far worse than the model's other providers gets no traffic until it recovers", and that "if a request fails, the retry is picked the same way from the providers that are left" (OpenRouter, 2026a, 2026b). The rejection is costly to the host that rejects even when another host eventually serves the request, because the router, not the customer, imposes the cost. This is the reason the model charges the rejection cost on directed demand that the host could not serve, whether or not the rival serves it. This is exactly the rule that OpenRouter documents: a host's share falls with its 429 rate whether or not the retry succeeds elsewhere. Section 6.4 reports an alternative in which only requests that no host serves are penalized.

# 3. Related literature and policy debates

*Switching costs and cloud competition policy.* Recent interventions in cloud markets target switching frictions. The CMA (2025) found that egress fees and licensing practices weaken competition between the leading cloud providers; the EU Data Act prohibits switching charges between data processing services from 12 January 2027 (Regulation (EU) 2023/2854, Art. 29); and the FTC (2025) staff report examined AI partnerships and investments. Research in this journal has examined the same issues from several angles. Ünver (2019) shows how vendor lock-in in cloud can arise from coupling and layering strategies and argues for a comprehensive EU approach to interoperability rather than narrow foreclosure-based interventions. Ozu et al. (2020) document the oligopolistic structure of cloud markets and estimate its welfare effects. Florez Ramos and Blind (2020) show how portability rules change platforms' incentives to innovate when competitors are a click away. For AI specifically, Mueller (2025) argues that AI is best understood, and governed, as a distributed-computing ecosystem of data, compute, networks, and software, and Osorio and Gojo Cruz (2025) propose a competition-law framework for the free flow of data, compute, and models. Closest to our question, Doyle (2026) studies the dynamic pricing of a congestible, capacity-constrained input under stochastic demand and shows that concentrated markets underuse it. Our model sits at the frictionless end of the switching spectrum and asks what frictionless switching can and cannot achieve when capacity is endogenous and prices are committed.

*Pricing and capacity of computing services.* An established literature in information systems and operations treats computing as a service facility whose users bear delay costs (Dewan & Mendelson, 1990; Mendelson, 1985), extends the analysis to competing providers (Allon & Federgruen, 2007; Cachon & Harker, 2002), and designs markets for computing resources (Bapna et al., 2008). These papers are mostly static or consider one decision-maker. We add dynamic capacity investment under adjustment frictions among strategic rivals.

*Capacity-constrained price competition.* Capacity limits can destroy pure-strategy price equilibria (Levitan & Shubik, 1972; Osborne & Pitchik, 1986), and when capacity precedes prices the outcome can be Cournot (Kreps & Scheinkman, 1983), depending on the rationing rule (Davidson & Deneckere, 1986). Our stage game uses efficient rationing, which corresponds to router fallback, and Propositions 2 and 3 restate this logic for our setting. We present them as preliminaries, not as contributions.

*Dynamic oligopoly with lumpy capacity.* Ericson and Pakes (1995) and Pakes and McGuire (1994) provide the framework for computing MPE with investment, Besanko and Doraszelski (2004) apply it to capacity and show how size asymmetries arise endogenously, and Doraszelski and Satterthwaite (2010) show how extreme-value shocks ensure existence. Besanko et al. (2010a) are closest to our model. They study a duopoly in which firms compete in prices for differentiated products subject to soft capacity constraints, under which production cost rises steeply beyond capacity and firms must serve all demand, and they invest and disinvest in lumpy capacity. They show that low product differentiation, low sunkness, and high depreciation promote preemption races, that equilibria are often multiple, and that short-run excess capacity often coexists with long-run capacity coordination. Besanko et al. (2010b) document multiple equilibria in related models. Our model differs from theirs in three respects, each taken from the institutions of inference markets: the product is homogeneous, capacity is a hard constraint with automated overflow to the rival, and the host that turns a request away may bear a cost imposed by the router. These features let us ask a question their framework does not address, namely how the timing of price commitments and the router's treatment of rejections interact in shaping investment. Maskin and Tirole (1988) show that committed prices under alternating moves can sustain supra-competitive prices and Edgeworth cycles at fixed capacities; we add capacity choice to that protocol.

# 4. Model

## 4.1. State, demand, and timing

Two hosts, *i* ∈ {*A*, *B*}, operate in discrete time. Host *i* runs *m~i~* ∈ {0, 1, …, *M* − 1} replicas, each serving κ requests per period, so its capacity is *K~i~* = κ*m~i~*. Aggregate demand is λ ∈ {10, 25, 45} requests per period (low, medium, high), and the regime follows a Markov chain with transition matrix *P*~λ~. The payoff-relevant state is

*S* = (*m~A~*, *m~B~*, λ). (1)

In each period both hosts observe *S* and simultaneously choose *a~i~* = (*p~i~*, *k~i~*), where *p~i~* is a posted price from a finite grid 𝒫 whose largest value, *p̄*, is customers' reservation price, and *k~i~* ∈ {0, 1, 2} means hold, add a replica, or retire one. Capacity evolves as

*m~i~*′ = max{0, min{*M* − 1, *m~i~* + **1**[*k~i~* = 1] − **1**[*k~i~* = 2]}}, (2)

so a replica added in period *t* serves requests from *t* + 1. Adding a replica costs *FC~i~* and retiring one costs 0.3*FC~i~*, paid in the period of the decision.

## 4.2. Allocation and payoffs

Customers are homogeneous and inelastic up to the reservation price. Directed demand is *d~i~* = λ if *p~i~* < *p~j~*, λ/2 if *p~i~* = *p~j~*, and 0 otherwise. Each host serves directed demand up to its capacity, and requests it rejects are routed to the rival:

*q~i~* = min{*K~i~*, *d~i~* + max(0, *d~j~* − *K~j~*)}. (3)

Period profit is

Π~*i*~ = (*p~i~* − *c*)*q~i~* − ψ max(0, *d~i~* − *K~i~*) − *P~k~m~i~* − *AC~i~*(*k~i~*), (4)

where *c* is the marginal serving cost, ψ is the rejection cost per directed request the host could not serve, *P~k~* is the holding cost of a replica, and *AC~i~* is the adjustment cost. Section 2.3 explains why ψ is charged whether or not the rival serves the request. Because ψ shapes incentives directly, we treat it as a parameter of interest and report results as functions of ψ (Section 6.4).

## 4.3. Equilibrium

Each host receives an additive payoff shock ε~*i*~(*a*) for each action, drawn independently from a type I extreme-value distribution with scale ρ. A stationary MPE consists of strategies σ~*i*~(*a* | *S*) and value functions *V~i~*(*S*) such that, with discount factor β,

*v~i~*(*a* | *S*) = Σ~*a~j~*~ σ~*j*~(*a~j~* | *S*) [Π~*i*~(*S*, *a*, *a~j~*) + β Σ~λ′~ *P*~λ~(λ′ | λ) *V~i~*(*m~i~*′, *m~j~*′, λ′)], (5)

σ~*i*~(*a* | *S*) = exp(*v~i~*(*a* | *S*)/ρ) / Σ~*a*′~ exp(*v~i~*(*a*′ | *S*)/ρ), *V~i~*(*S*) = ρ[γ + ln Σ~*a*~ exp(*v~i~*(*a* | *S*)/ρ)], (6)

where γ is Euler's constant. The logit form guarantees existence in states in which the pricing stage has no pure-strategy equilibrium, and as ρ shrinks behavior approaches best responses.

## 4.4. Benchmark and parameters

We compare equilibria with one benchmark. A single decision-maker chooses both hosts' prices and capacity actions, without payoff shocks, to maximize joint profit. Because demand is inelastic up to *p̄*, the joint-profit outcome charges *p̄* and extracts all surplus, so joint profit equals total surplus minus rejection costs. We also solve the problem of a planner that maximizes total surplus, valuing a served request at *p̄* − *c* and routing internally. In the base scenario both choose the same capacity, 45.0 request-units on average, with total surplus of 23.79 per period under joint-profit maximization and 24.41 under the planner (the difference is the rejection cost the joint-profit solution incurs). We therefore refer to this capacity as the efficient capacity. The same holds in every scenario of Table 7 that we can solve: joint-profit maximization and the planner choose a mean capacity of 45.0 in all 17 scenarios that do not change the demand process, and they differ only by the rejection cost the joint-profit solution incurs (Appendix B; code `planner_all.py`). We do not use a market-share benchmark, in which demand is split in proportion to capacity, because such a rule generates overinvestment by construction.

**Table 3.** Parameters of the base scenario.

| Parameter | Symbol | Value |
|---|---|---|
| Requests served per replica per period | κ | 15 |
| Demand regimes (low, medium, high) | λ | 10, 25, 45 |
| Regime transition matrix (rows: from low, medium, high) | *P*~λ~ | (0.7, 0.2, 0.1), (0.2, 0.6, 0.2), (0.1, 0.3, 0.6) |
| Price grid / reservation price | 𝒫 / *p̄* | {0.4, 0.8, 1.2, 1.5} / 1.5 |
| Marginal serving cost | *c* | 0.3 |
| Replica holding cost per period | *P~k~* | 2 |
| Expansion cost (A, B); contraction share | *FC~A~*, *FC~B~* | 12, 15; 0.3 |
| Rejection cost per directed-but-unserved request | ψ | 0.3 |
| Discount factor | β | 0.95 |
| Scale of payoff shocks | ρ | 1 |
| Replicas per host | *M* − 1 | 4 (so 0 to 4) |

*Note.* The model has 75 states (5 × 5 replica pairs × 3 demand regimes). Each host has 12 actions (4 prices × 3 capacity actions). Parameters are illustrative; Section 6 varies each of them.

# 5. Analytical results

## 5.1. Separation of pricing and capacity

**Proposition 1** (Separation). Every logit MPE has the product form σ~*i*~(*p*, *k* | *S*) = σ~*i*~^P^(*p* | *S*) σ~*i*~^K^(*k* | *S*). The pricing component is a logit quantal-response equilibrium of the static game with payoffs Π~*i*~(*S*, *p~i~*, *p~j~*) in each state, and the capacity component is a logit MPE of a dynamic game in which host *i* has flow payoff −*AC~i~*(*k~i~*) plus the pricing component's inclusive value.

Proposition 1 follows from two maintained properties of the model: prices do not affect the transition of the state, and the capacity action affects current profit only through its own adjustment cost. We use it as a computational device, not as a substantive finding. It reduces a 12 × 12 game in each state to a 4 × 4 pricing game, solved once, and a 3 × 3 capacity game, solved inside value iteration. The proof is in Appendix A.

## 5.2. The pricing stage at scarcity and abundance

**Proposition 2** (Scarcity). Suppose *K~A~* + *K~B~* ≤ λ and *K~i~* > 0. Then the reservation price *p̄* strictly dominates every lower price for host *i* in the stage game. Consequently, *p̄* is host *i*'s modal price in the logit equilibrium, and its probability tends to one as ρ → 0.

**Proposition 3** (Abundance). Suppose *K~A~* ≥ λ and *K~B~* ≥ λ, and let *p*~min~ > *c* be the lowest grid price. The pure-strategy Nash equilibria of the stage game are exactly the symmetric pairs (*p*, *p*) in which either *p* = *p*~min~ or the next lower grid price *p*^−^ satisfies *p*^−^ − *c* ≤ (*p* − *c*)/2. Any pure-strategy equilibrium price above *p*~min~ therefore has a margin of at most twice the local step of the grid.

Proposition 2 restates the logic of Kreps and Scheinkman (1983) for our setting: when the market cannot be served by both hosts together, undercutting wins no extra volume, so the high price costs nothing. Proposition 3 is the Bertrand paradox on a discrete grid. Together they say that, in the simultaneous-move stage game, margins above the grid bound arise only in states in which total capacity falls short of demand. The policy content of Proposition 2 is developed in Section 7.1.

## 5.3. Committed prices: a two-price benchmark

To isolate the mechanism behind committed pricing, we strip the model down to two prices *L* < *H* with margins *m~L~* = *L* − *c* and *m~H~* = *H* − *c*, constant demand *D*, zero rejection cost, and fixed capacities. Let *l* = *m~L~D*/2 and *h* = *m~H~D*/2 be each host's per-period profit when both post *L* and when both post *H*, and let *r* = *h*/*l* = *m~H~*/*m~L~* with 1 < *r* < 2, so that undercutting is statically profitable. Hosts alternate: in each period one host, the mover, sets a price that stays in force until its next move two periods later. Two Markov strategies matter: always-*L*, and matching, which plays the rival's committed price.

**Proposition 4** (Commitment). Let both hosts have ample capacity (*K~i~* ≥ *D*) and 1 < *r* < 2. (a) Always-*L* is an MPE for every β. (b) Matching is an MPE if and only if 2 − *r* ≤ β ≤ 1/*r*, and each host then earns *h* per period. (c) Always-*H* and the profile that plays *H* against *L* and *L* against *H* are not equilibria, so no symmetric pure profile generates a price cycle.

The lower bound in part (b) is the familiar patience condition. The upper bound is specific to Markov strategies: a very patient host facing a rival at *L* prefers to restore *H*, because the matching rival follows one move later, so matching is not credible. Part (b) shows that committed prices can sustain the high price without explicit threats, but only on a narrow range: the condition is equivalent to *r* ∈ [2 − β, 1/β], an interval of width (1 − β)²/β.

Now let each host choose once whether to be *scarce*, with capacity *D*/2, or *ample*, with capacity *D* at an extra holding cost φ > 0 per period. Table 4 gives the per-period payoffs.

**Table 4.** Per-period payoffs from capacity choices in the two-price benchmark (first entry: row host).

| Capacities | Simultaneous pricing | Alternating (committed) pricing |
|---|---|---|
| (scarce, scarce) | *h*, *h* | *h*, *h* |
| (ample, scarce) | *h* − φ, *l* | *h* − φ, *l* (profile E1) |
| (ample, ample) | *l* − φ, *l* − φ | *h* − φ, *h* − φ (matching) |

*Note.* 1 < *r* < 2. In the mixed pair, profile E1 has the scarce host always post *L* and the ample host post *H* against *L* and *L* against *H*. The alternating-pricing column requires max(2 − *r*, *r* − 1) ≤ β ≤ min(1/*r*, (2 − *r*)/(*r* − 1)).

**Proposition 5** (Capacity as a strategic complement). Suppose 1 < *r* ≤ (1 + √5)/2 and max(2 − *r*, *r* − 1) ≤ β ≤ min(1/*r*, (2 − *r*)/(*r* − 1)). (a) With simultaneous pricing, scarce capacity is strictly dominant, and (scarce, scarce) is the unique equilibrium of the capacity game. (b) With alternating pricing, with matching played in (ample, ample) and E1 in the mixed pairs, (scarce, scarce) is an equilibrium, (ample, ample) is an equilibrium if and only if φ ≤ *h* − *l*, and the mixed pairs are not equilibria. (c) If φ > *h* − *l*, (ample, ample) is not an equilibrium outcome under any pricing continuation whose outcome settles on constant prices.

Under simultaneous pricing an ample host gains nothing against an ample rival, so hosts stay scarce. Under committed pricing the margin preserved by matching is worth defending, so one host's expansion makes the other's more attractive. Proposition 5 shows that a high-capacity equilibrium can exist under committed pricing; it does not show that it is selected, and it relies on the pricing subgames being played on the stated profiles.

**What the benchmark does and does not establish.** The conditions of Propositions 4(b) and 5 are restrictive, and we check whether they hold in the numerical settings of Section 6. Table 5 reports, for each grid and parameter combination, the number of pairs of grid prices that satisfy them.

**Table 5.** Pairs of grid prices (*L*, *H*) with 1 < *r* < 2 that satisfy the conditions of Propositions 4(b) and 5.

| Price grid | *c* | β = 0.90 | β = 0.95 | β = 0.98 |
|---|---|---|---|---|
| 4 points (base) | 0.3 | 0 / 0 | 0 / 0 | 0 / 0 |
| 8 points | 0.3 | 0 / 0 | 0 / 0 | 0 / 0 |
| 16 points | 0.3 | 1 / 1 | 0 / 0 | 0 / 0 |
| 8 points, floor 0.465 | 0.3 | 0 / 0 | 0 / 0 | 0 / 0 |
| 8 points | 0.1, 0.2, 0.4 | 0 / 0 | 0 / 0 | 0 / 0 |

*Note.* Entries are the number of pairs satisfying Proposition 4(b) / Proposition 5. The grids span 0.4 to 1.5 in equal steps unless stated. The single pair on the 16-point grid is (0.987, 1.060). The conditions require *r* ∈ [2 − β, 1/β], whose width is 0.011 at β = 0.90, 0.0026 at β = 0.95, and 0.0004 at β = 0.98.

The conditions fail in every numerical setting except one, which we do not solve. Propositions 4 and 5 therefore do not establish the numerical results of Section 6. They isolate a channel, namely that committed prices preserve a margin that makes additional capacity worth defending, which we then examine numerically. In the numerical model, as Section 6.4 shows, this channel operates only when hosts are penalized for rejected requests that a rival serves.

# 6. Numerical results

## 6.1. Computation

We solve the model by nested fixed point (Appendix B). The pricing game in each of the 75 states is solved as a logit quantal-response equilibrium, and the capacity game is solved inside value iteration with damping. A reference implementation that solves the full 12 × 12 game directly reproduces the decoupled solution to five decimals in the base scenario. Because equilibria may be multiple, we solve each scenario from one uniform and [[RUN-1: N ≥ 50]] random starting points and report each distinct outcome with the share of starting points that reach it. Statistics are ergodic averages under each equilibrium. [[RUN-1: the earlier version used three random starts per scenario; replace all ranges in Tables 6–7 with results from ≥ 50 starts and report basin shares.]]

## 6.2. Simultaneous pricing: what is robust

Table 6 summarizes the base scenario. Prices follow Propositions 2 and 3: the expected price sits at the reservation price whenever total capacity is short of current demand and falls to about 0.8 once both hosts can serve the current regime alone.

**Table 6.** Stationary averages in the base scenario.

| | Equilibrium 1 (capacity-heavy) | Equilibrium 2 (capacity-scarce) | Joint-profit / efficient benchmark |
|---|---|---|---|
| Average transaction price | 1.13 | 1.25 | 1.50 |
| Industry profit per period | 12.91 | 17.15 | 23.79 |
| Consumer surplus per period | 9.48 | 6.25 | 0.00 |
| Total surplus per period | 22.38 | 23.40 | 23.79 (planner: 24.41) |
| Mean installed capacity | 59.8 | 45.0 | 45.0 |
| Mean replicas (A / B) | 2.0 / 2.0 | 2.0 / 1.0 | 2.0 / 1.0 |

*Note.* Consumer surplus is (*p̄* − *p*)*q* summed over hosts. The planner values a served request at *p̄* − *c* and routes internally, so it incurs no rejection cost. [[RUN-1: add the share of starting points reaching each equilibrium.]]0 with the same total, because host A's expansion cost is lower.

Across the scenarios of Table 7, three results hold without exception.

*Scarcity pricing.* The condition of Proposition 2 holds in every state we checked in every scenario, and the reservation price is the modal price in all of them.

*No underinvestment.* Equilibrium capacity under price competition is at least the efficient capacity in all 20 scenarios. Price competition transfers surplus to customers (consumer surplus of 6.25 to 9.48 per period in the base case, against zero at the benchmark) without leaving the market short of capacity.

*Profit dissipation.* Industry profit under price competition is between 44% and 87% of the joint-profit level.

**Table 7.** Equilibrium outcomes across scenarios, simultaneous pricing.

| Scenario | Distinct outcomes | Avg. price | Mean capacity | Efficient capacity | Consumer surplus | Profit, % of joint |
|---|---|---|---|---|---|---|
| Base | 2 | 1.13–1.25 | 45.0–59.8 | 45.0 | 6.25–9.48 | 54–72 |
| β = 0.98 | 2 | 1.12–1.25 | 45.0–59.9 | 45.0 | 6.25–9.51 | 54–72 |
| β = 0.9 | 2 | 1.15–1.25 | 45.0–57.2 | 45.0 | 6.25–8.91 | 57–72 |
| Demand: growth-skewed | 2 | 1.31–1.38 | 45.0–60.0 | 45.0 | 3.99–6.42 | 78–87 |
| Demand: i.i.d. | 2 | 1.18–1.29 | 45.0–60.0 | 45.0 | 5.72–8.62 | 61–76 |
| Demand: persistent | 1 | 1.39 | 39.2 | 34.4 | 2.84 | 86 |
| *FC* equal (13.5, 13.5) | 2 | 1.13–1.25 | 45.0–59.9 | 45.0 | 6.25–9.50 | 54–72 |
| *FC* × 0.5 | 3 | 1.17–1.25 | 45.5–53.9 | 45.0 | 6.39–8.25 | 60–71 |
| *FC* × 2 | 2^a^ | 1.17–1.25 | 45.0–54.4 | 45.0 | 6.25–8.29 | 61–72 |
| Price grid: 8 points | 1 | 1.22 | 45.0 | 45.0 | 7.14 | 68 |
| Price grid: 16 points | 1 | 1.20 | 45.0 | 45.0 | 7.53 | 66 |
| Price grid: 8 points, floor 0.465 | 1 | 1.22 | 45.0 | 45.0 | 7.16 | 68 |
| *c* = 0.1 | 1 | 1.20 | 45.0 | 45.0 | 7.57–7.59 | 72 |
| *c* = 0.2 | 2 | 1.08–1.22 | 45.0–59.9 | 45.0 | 7.03–10.65 | 54–72 |
| *c* = 0.4 | 1 | 1.30 | 45.0 | 45.0 | 5.08 | 74 |
| ρ = 0.5 | 2^a^ | 1.14–1.25 | 45.0–60.0 | 45.0 | 6.42–9.20 | 56–71 |
| ρ = 2 | 2 | 1.21–1.23 | 47.3–49.6 | 45.0 | 6.74–7.47 | 64–68 |
| ρ = 4 | 1 | 1.10 | 55.6 | 45.0 | 10.00 | 44 |
| ψ = 0 | 1 | 1.26 | 45.0 | 45.0 | 6.21 | 75 |
| ψ = 0.6 | 1 | 1.13 | 60.0 | 45.0 | 9.46 | 56 |

*Note.* Ranges are over the equilibria found. Demand scenarios change the stationary mean of λ (base 25.3; persistent 26.5; i.i.d. 26.7; growth-skewed 33.2), so their levels are not comparable with the base. ^a^ At least one run did not meet the convergence tolerance (*FC* × 2: 1 of 4 runs; ρ = 0.5: 2 of 4 runs). The efficient capacity column reports the planner's capacity, computed without payoff shocks; for the demand scenarios, whose transition matrices are not restated here, it reports the joint-profit capacity, which coincides with the planner's in every other scenario..

## 6.3. Simultaneous pricing: what is not robust

Two features of the base scenario do not survive changes in the setting, and we do not draw policy conclusions from them.

First, the capacity-heavy equilibrium is an artifact of the coarse price grid. It disappears when the grid is refined to eight or sixteen points, when the price floor is set to the observed ratio of 0.31 of the ceiling, when marginal cost is very low or high, and when the rejection cost is zero. The grid result is what Proposition 3 leads one to expect: with ample capacity on both sides, the margin that makes an extra replica worthwhile is a product of coarse price steps. Equilibrium multiplicity, and with it the ranking of equilibria by consumer and total surplus, therefore rests on discretization. On the finer grids, price competition yields exactly the efficient capacity. [[RUN-1: with ≥ 50 starts, confirm that the 8- and 16-point grids have a single outcome; if multiplicity reappears, report it with basin shares.]]

Second, the expected price falls weakly as the rival adds capacity in 14 of 20 scenarios but not in the other six (finer grids, large payoff shocks, and a high rejection cost), so we treat it as a regularity of the base case rather than a result.

## 6.4. Committed pricing and the role of the rejection cost

We now let hosts alternate and commit to a price until their next move. The mover's state includes the rival's committed price, and its choice-specific value is

*v~q~*(*p*, *k* | *S*, *p~r~*) = Π~*q*~(*m*, *p*, *p~r~*) − *AC~q~*(*k*) + β Σ~λ′~ *P*~λ~(λ′ | λ) *V~q~*^*r*^(*m*′, λ′, *p*), (7)

where *V~i~*^*s*^ is host *i*'s value when host *s* is about to move. The operator is not a contraction, and value iteration converges only for moderate payoff noise, so we report ρ = 2 with an eight-point grid and compare with simultaneous pricing at the same ρ and grid (Appendix B).

*Prices at fixed capacities.* Holding capacities fixed, committed pricing yields a higher average price than simultaneous pricing at every capacity pair we solve (Table 8). The difference is small when capacity is scarce (1.41 against 1.35 with one replica each at ρ = 1) and largest when it is ample (0.95 against 0.54 with three replicas each at ρ = 0.1). Customers are better off under simultaneous pricing at every capacity pair, and hosts are better off under committed pricing.

**Table 8.** Committed (alternating) versus simultaneous pricing at fixed capacities.

| Replicas (*m~A~*, *m~B~*) | ρ | Avg. price: committed | Avg. price: simult. | Profit: committed | Profit: simult. | Cons. surplus: committed | Cons. surplus: simult. |
|---|---|---|---|---|---|---|---|
| (1, 1) | 1.0 | 1.41 | 1.35 | 18.02 | 16.77 | 1.87 | 3.16 |
| (2, 2) | 1.0 | 1.27 | 0.92 | 16.23 | 6.90 | 5.83 | 14.73 |
| (3, 3) | 1.0 | 0.95 | 0.53 | 4.56 | −6.05 | 13.86 | 24.46 |
| (1, 3) | 1.0 | 1.29 | 1.13 | 15.33 | 11.42 | 5.36 | 9.29 |
| (1, 1) | 0.1 | 1.41 | 1.32 | 17.91 | 16.43 | 1.97 | 3.77 |
| (3, 3) | 0.1 | 0.95 | 0.54 | 4.36 | −6.01 | 14.05 | 24.42 |
| (1, 3) | 0.1 | 1.30 | 1.12 | 15.34 | 10.95 | 5.18 | 9.75 |

*Note.* Averages are over the ergodic distribution of the demand regime and prices. Profit is net of holding costs (2 per replica). The case (2, 2) did not converge below ρ ≈ 0.32 and is shown at ρ = 1 only. Committed pricing is solved by Newton continuation in ρ from ρ = 4 in steps of 0.1 (0.05 below ρ = 1); simultaneous pricing by damped best-response iteration, with Newton continuation along the principal branch in the demand regimes where iteration does not converge (the asymmetric pair (1, 3)). Code: `fixed_cap.py`. Equilibrium price paths at ρ = 0.1 show undercutting cycles in some cases; they depend on the demand process and are reported in Appendix C.

*Capacity.* When hosts also choose capacity, committed pricing yields more capacity than every simultaneous-pricing equilibrium in 11 of the 13 converged scenarios (Table 9). The two exceptions are informative. With growth-skewed demand the committed outcome (60.0) equals the highest simultaneous outcome. With ψ = 0 the two protocols give the same capacity (44.9–45.0 in both), while committed pricing still raises industry profit (18.9 against 16.8). The rejection cost is therefore necessary for the capacity effect in our settings, while the price effect does not depend on it.

**Table 9.** Joint capacity and pricing: committed versus simultaneous pricing (ρ = 2, eight-point grid unless varied).

| Scenario | Capacity: committed | Capacity: simult. | Profit: committed | Profit: simult. | Cons. surplus: committed | Cons. surplus: simult. |
|---|---|---|---|---|---|---|
| Base | 58.0 | 45.0–45.7 | 14.0 | 15.6–16.1 | 7.8 | 7.1–7.4 |
| ψ = 0 | 44.9–45.0 | 44.9–45.0 | 18.9 | 16.8 | 5.5 | 7.6 |
| ψ = 0.6 | 59.8–59.9 | 45.1–59.2 | 13.7 | 8.9–15.2 | 7.9 | 7.0–12.6 |
| ρ = 3 | 55.9 | 53.7 | 13.4 | 10.4 | 8.2 | 11.0 |
| *c* = 0.4 | 57.3 | 45.0–45.8 | 12.2 | 13.6–14.1 | 7.2 | 6.5–6.9 |
| *FC* × 0.5 | 56.3 | 49.7–50.0 | 14.4 | 12.4–12.5 | 7.3 | 9.4–9.6 |
| *FC* × 2 | 58.5 | 45.0 | 14.0 | 16.1 | 8.0 | 7.1 |
| Demand: persistent | 41.9 | 36.9–41.6 | 20.9 | 15.8–19.9 | 3.4 | 4.8–7.6 |
| Demand: i.i.d. | 60.0 | 45.0–48.6 | 15.7 | 16.1–18.2 | 7.5 | 6.5–8.1 |
| Demand: growth-skewed | 60.0 | 45.1–60.0 | 25.4 | 17.4–27.4 | 5.6 | 4.6–12.7 |
| Price grid: 16 points | 58.7 | 45.0–47.5 | 14.2 | 13.8–15.5 | 7.4 | 7.5–8.7 |
| β = 0.9 | 56.0 | 45.0–45.5 | 14.4 | 15.7–16.0 | 7.4 | 7.1–7.4 |
| β = 0.98 | 59.0 | 45.0–45.8 | 13.8 | 15.5–16.1 | 8.0 | 7.1–7.5 |

*Note.* Ranges are over starting points. Four scenarios in which the committed-pricing runs did not converge (ρ = 1.7, *c* = 0.1, *c* = 0.2, four-point grid) are omitted; Appendix B reports them. Ranges are over three starting points per protocol (zero values and two random draws), solved with the code described in Appendix B.

The capacity effect survives the refinement of the grid (58.7 against 45.0–47.5 with sixteen points), unlike the capacity-heavy equilibrium of simultaneous pricing. It is therefore not a discretization artifact, but it depends on ψ.

*Timing of capacity decisions.* The alternating protocol changes two things at once: prices are committed, and each host adjusts capacity only every second period. To separate them we solve two further designs with simultaneous pricing every period, in which capacity is adjusted in alternation (C1) or by both hosts every second period (C1s). Without commitment, staggering or synchronizing capacity decisions leaves mean capacity within 0.4 request-units of the efficient level in four of five scenarios; at ρ = 3, where several equilibria coexist, it ranges from 46.0 to 53.9, against 53.7 under the baseline. Adding price commitment to staggered capacity raises capacity to between 55.9 and 58.5 in all five scenarios, 10.9 to 13.5 request-units above the staggered design without commitment except at ρ = 3, where the difference is 2.0 (Appendix B, Table B.1). The capacity effect comes from price commitment, not from the pace of investment.

*How the capacity effect depends on the rejection cost.* Table 10 reports mean capacity under simultaneous pricing (C0) and committed pricing (C2) for seven values of ψ and two specifications of the rejection cost: the baseline of Eq. (4), charged on every directed request a host cannot serve, and an unserved-only variant, ψ max(0, *d~i~* − *K~i~* − max(0, *K~j~* − *d~j~*)), charged only on requests that neither host serves. Each cell solves the model at ρ = 2 on the eight- and sixteen-point grids, from five starting points for C0 and three for C2.

**Table 10.** Mean installed capacity by rejection cost ψ, penalty specification, and pricing protocol (eight-point / sixteen-point grid).

| ψ | Baseline: simultaneous | Baseline: committed | Unserved-only: simultaneous | Unserved-only: committed |
|---|---|---|---|---|
| 0 | 44.9–45.0 / 44.9–45.0 | 45.0 / 45.0 | 44.9–45.0 / 44.9–45.0 | 45.0 / 45.0 |
| 0.05 | 44.9–45.0 / 44.9–45.0 | 45.0 / 45.0 | 44.9–45.0 / 44.9–45.0 | 45.0 / 45.0 |
| 0.1 | 45.0 / 45.0 | n.c. / n.c. | 44.9–45.0 / 44.9–45.0 | 45.0 / 45.0 |
| 0.2 | 45.0–45.1 / 45.0–45.3 | 56.5 / n.c. | 45.0 / 45.0 | 45.0 / 45.0 |
| 0.3 (base) | 45.0–45.7 / 45.0–47.5 | 58.0 / 58.7 | 45.0 / 45.0 | 45.0 / 45.0 |
| 0.45 | 45.3–54.3 / 58.2–60.9 | 59.4 / 59.2–59.7 | 45.0 / 45.0 | 45.0 / 45.0 |
| 0.6 | 59.2 / 59.6 | 59.8 / 59.8–59.9 | 45.0 / 45.0 | 45.0 / 45.0 |

*Note.* ρ = 2. Ranges are over converged starting points (five for simultaneous, three for committed pricing). n.c.: no starting point converged within 30,000 iterations; for ψ = 0.05 under the baseline, one of three committed runs converged on each grid. Capacity is in request-units (15 per replica); the efficient capacity is 45.0. Results at ψ = 0.3 reproduce Table 9. Code: `run_psi.py`; results: `results_psi.json`.

Three findings stand out.

First, when only requests that no host serves are penalized, capacity equals the efficient level under both protocols, at every value of ψ and on both grids. Commitment still matters for prices. It raises the average price from about 1.2 to 1.3 and industry profit from 16.8 to 18.9 per period (eight-point grid; 16.2 to 18.9 on the sixteen-point grid), and it lowers consumer surplus from 7.6 to 5.5 (8.2 to 5.5). Total surplus is 24.4 under both protocols, equal to the planner's. In this case commitment is a pure transfer from customers to hosts.

Second, under the baseline specification capacity rises above the efficient level once ψ is large enough, and commitment lowers the threshold at which this happens. Under simultaneous pricing capacity stays within 2.5 request-units of the efficient level up to ψ = 0.3 and rises to between 54 and 61 at ψ ≥ 0.45. Under committed pricing it rises to 56.5 already at ψ = 0.2 on the eight-point grid. Commitment therefore raises capacity in a window of intermediate rejection costs, which contains the base value; at high rejection costs both protocols overbuild, and at low ones neither does. Between ψ = 0.05 and ψ = 0.2 committed-pricing runs often fail to converge, which is consistent with a transition between a low-capacity and a high-capacity equilibrium.

Third, the extra capacity is wasteful. At ψ = 0.3 on the eight-point grid, total surplus is 21.8 under committed pricing against 23.0–23.2 under simultaneous pricing and 24.4 at the efficient level, and industry profit is also lower under committed pricing (14.0 against 15.6–16.1). Hosts build replicas that protect their own margin but that, taken together, serve no additional demand.

The mechanism is as follows. When a host undercuts a committed rival price, its price attracts all requests for as long as both prices stay in force. Under the baseline specification, if its capacity cannot carry them it pays the rejection cost on the excess even though the rival serves it, so an additional replica protects the margin earned from undercutting. Under simultaneous pricing the same undercut is answered at once, so there is less margin to protect, and only a higher rejection cost makes the extra replica worthwhile. Under the unserved-only specification the rival absorbs the excess at no cost to the undercutter, the extra replica has no protective value, and capacity stays efficient whatever the pricing protocol.

# 7. Policy implications

The model is stylized, and its implications are conditional. We separate those the computed results support (Sections 7.1–7.3) from those they only suggest (Section 7.4).

## 7.1. Switching and portability help most when capacity is ample

Switching remedies such as the removal of switching charges under the EU Data Act and the measures considered by the CMA (2025) lower the cost of moving demand between providers. Our model sits at the frictionless end: rejected requests move to the rival at no cost. Even so, when aggregate capacity is short of demand, the reservation price strictly dominates lower prices (Proposition 2), and frictionless switching does nothing to lower prices, because there is no idle capacity to switch to. When capacity is ample, switching is what drives prices toward the grid bound of Proposition 3. Portability therefore helps customers in states of abundance and does little in states of scarcity. This is a statement about the frictionless benchmark, not an evaluation of a specific rule, which would require a model with switching costs. For authorities, the implication is that switching remedies and measures that affect aggregate capacity relative to peak demand, such as access to GPUs and power, are complements rather than substitutes.

## 7.2. Price competition does not starve the market of capacity

A concern sometimes raised about intense price competition in infrastructure markets is that it erodes the margins that finance investment. In our model this does not happen. Equilibrium capacity under price competition is at least the efficient level in every scenario, and on finer price grids it equals it. Policies that intensify price competition among hosts, for example by lowering the cost for developers of listing several hosts, are therefore unlikely to reduce capacity below the efficient level in this market, although they lower hosts' profit substantially (to 44%–87% of the joint-profit level).

## 7.3. Repricing frequency and routing rules interact

Committed prices raise prices and industry profit at the expense of customers. What they do to capacity depends on who bears the cost of a rejected request (Section 6.4). Two policy-relevant levers follow.

*Repricing frequency and price transparency.* Rules or platform features that let hosts reprice more often, or that make price changes visible faster, shorten the period over which prices are committed. In the model this benefits customers in every specification: when only requests that no host serves are penalized, faster repricing returns about 2 units of surplus per period to customers (consumer surplus rises from 5.5 to 7.6 on the eight-point grid) at no cost in capacity or total surplus. When hosts are penalized for every rejection, faster repricing also removes the excess capacity that commitment induces at intermediate rejection costs and raises total surplus (from 21.8 to 23.0–23.2 at the base rejection cost).

*Router governance.* Routers' rules for demoting hosts that return capacity errors are private governance choices made for reliability, and in the model they determine the rejection cost. The decisive design choice is not how severe the penalty is but whether it applies to requests that the fallback ultimately serves. A router that demotes a host for every capacity error, even when another host serves the request at once, as OpenRouter's documented rule does (Section 2.3), induces hosts to overbuild; committed prices make this happen at a lower penalty, and at the base parameters the overbuilding costs about 11% of total surplus. A router that penalizes only failures that reach the customer leaves capacity at the efficient level. Because routers increasingly intermediate access to AI inference, their ranking and fallback rules deserve the attention that competition authorities have given to ranking rules on other digital platforms. The model does not say what the penalty should be; it says that penalizing rejections that the network absorbs is a lever on investment, and a costly one.

## 7.4. Suggestive, not tested: capacity disclosure

With a coarse price grid, the model has multiple equilibria under simultaneous pricing, and public information on rivals' capacity and utilization could act as a coordination device. Because this multiplicity disappears on finer grids (Section 6.3), we do not draw conclusions about mandatory capacity disclosure from it. We note only that disclosure rules considered for transparency reasons could, in markets where multiplicity is present, facilitate coordination on scarce capacity.

# 8. Limitations and extensions

Several limitations deserve emphasis. Demand is inelastic up to a reservation price and service is homogeneous, which is why the model cannot explain the persistent price dispersion across hosts serving the same model; differentiation by latency, reliability, quantization, and data residency is the most important extension. We study two hosts with symmetric information and no entry, although entry has been important in this market and many model families have more than two active hosts. Public data do not settle whether two hosts carry most of the traffic for a model. Routers publish each host's price, latency, throughput, and recent uptime but not its traffic share (OpenRouter, 2026c); on 30 November 2026 OpenRouter listed seven hosts for Llama 3.3 70B, against 26 hosts in the LiteLLM record (Table 2). The duopoly is therefore a modeling simplification, not a measured feature of the market. Marginal cost is constant, whereas the cost per token has fallen quickly with new hardware and smaller models; capacity does not depreciate. The rejection cost is a reduced form for routers' demotion rules, and a model in which routing priority is a state variable would let its size be derived rather than assumed. The analytical results on committed pricing hold in a two-price benchmark whose conditions are not met in the numerical settings, and the committed-pricing extension, including the analysis of the rejection cost in Table 10, is solved only at moderate payoff noise (ρ = 2) and from a small number of starting points. Equilibria are found by iteration from a finite number of starting points, so we cannot rule out other equilibria or confirm uniqueness. Parameters are illustrative, and the price data discipline only the ratio between the lowest and highest grid price.

The extensions we consider most valuable are an estimated version using panel data on host prices, capacity, and utilization (Aguirregabiria & Mira, 2007; Bajari et al., 2007), to which Proposition 1 applies by allowing the pricing stage to be taken to data separately; a model with differentiated hosts and switching costs that could evaluate specific portability rules; and a model of router governance in which ψ is chosen by the router.

# 9. Conclusion

We have studied price competition and capacity investment among hosts serving open-weight AI models, where capacity arrives with a lag and at a sunk cost and routers move requests between hosts. Three conclusions are robust in the settings we solve. Frictionless switching does not discipline prices when aggregate capacity is short of demand. Price competition does not lead to underinvestment relative to the efficient level. Committing to prices between revisions transfers surplus from customers to hosts, and it leads to wasteful capacity only when hosts are penalized for rejected requests that a rival serves. For policy, switching remedies are most effective in combination with measures that affect aggregate capacity, faster repricing benefits customers in every case we study, and routers' rules on capacity errors are a lever on investment that has so far received little attention. These conclusions come from a stylized model, and the comparison with data is qualitative.

# Data availability {.unnumbered}

The code, parameter files, and result files that reproduce all tables and figures are available at [[REPOSITORY: deposit an anonymized copy for review (e.g., an anonymous OSF or Zenodo link), and the permanent DOI after acceptance]]. The price panel is constructed from the public git history of the LiteLLM price file (BerriAI, 2026).

# Declaration of generative AI and AI-assisted technologies in the manuscript preparation process {.unnumbered}

During the preparation of this work the author used Claude (Anthropic) to restructure the manuscript for this journal, re-implement the numerical solvers from the model description, run the sensitivity analyses reported in Table 10, Table B.2, and the efficient-capacity column of Table 7, compile the descriptive statistics in Table 2, and edit the language. After using this tool, the author reviewed and edited the content as needed and takes full responsibility for the content of the published article. [[AUTHOR: confirm or edit this statement so that it describes your actual use.]]

# References {.unnumbered}

Aguirregabiria, V., & Mira, P. (2007). Sequential estimation of dynamic discrete games. *Econometrica, 75*(1), 1–53. https://doi.org/10.1111/j.1468-0262.2007.00731.x

Allon, G., & Federgruen, A. (2007). Competition in service industries. *Operations Research, 55*(1), 37–55. https://doi.org/10.1287/opre.1060.0329

Bajari, P., Benkard, C. L., & Levin, J. (2007). Estimating dynamic models of imperfect competition. *Econometrica, 75*(5), 1331–1370. https://doi.org/10.1111/j.1468-0262.2007.00796.x

Bapna, R., Das, S., Garfinkel, R., & Stallaert, J. (2008). A market design for grid computing. *INFORMS Journal on Computing, 20*(1), 100–111. https://doi.org/10.1287/ijoc.1070.0225

[dataset] BerriAI. (2026). *LiteLLM model prices and context window file* [Git history, file model_prices_and_context_window.json]. GitHub. Retrieved from https://github.com/BerriAI/litellm. Accessed November 30, 2026.

Besanko, D., & Doraszelski, U. (2004). Capacity dynamics and endogenous asymmetries in firm size. *RAND Journal of Economics, 35*(1), 23–49. https://doi.org/10.2307/1593728

Besanko, D., Doraszelski, U., Lu, L. X., & Satterthwaite, M. (2010a). Lumpy capacity investment and disinvestment dynamics. *Operations Research, 58*(4, Pt. 2), 1178–1193. https://doi.org/10.1287/opre.1100.0823

Besanko, D., Doraszelski, U., Kryukov, Y., & Satterthwaite, M. (2010b). Learning-by-doing, organizational forgetting, and industry dynamics. *Econometrica, 78*(2), 453–508. https://doi.org/10.3982/ECTA6994

Cachon, G. P., & Harker, P. T. (2002). Competition and outsourcing with scale economies. *Management Science, 48*(10), 1314–1333. https://doi.org/10.1287/mnsc.48.10.1314.271

Competition and Markets Authority. (2025). *Cloud infrastructure services: Final decision report* (31 July 2025). Retrieved from https://www.gov.uk/cma-cases/cloud-services-market-investigation. Accessed November 30, 2026.

Davidson, C., & Deneckere, R. (1986). Long-run competition in capacity, short-run competition in price, and the Cournot model. *RAND Journal of Economics, 17*(3), 404–415. https://doi.org/10.2307/2555720

Dewan, S., & Mendelson, H. (1990). User delay costs and internal pricing for a service facility. *Management Science, 36*(12), 1502–1517. https://doi.org/10.1287/mnsc.36.12.1502

Doraszelski, U., & Satterthwaite, M. (2010). Computable Markov-perfect industry dynamics. *RAND Journal of Economics, 41*(2), 215–243. https://doi.org/10.1111/j.1756-2171.2010.00099.x

Doyle, C. (2026). Dynamic spectrum pricing: Congestion, market structure and coordination. *Telecommunications Policy, 50*(8), Article 103275. https://doi.org/10.1016/j.telpol.2026.103275

Ericson, R., & Pakes, A. (1995). Markov-perfect industry dynamics: A framework for empirical work. *Review of Economic Studies, 62*(1), 53–82. https://doi.org/10.2307/2297841

European Parliament and Council. (2023). Regulation (EU) 2023/2854 of 13 December 2023 on harmonised rules on fair access to and use of data and amending Regulation (EU) 2017/2394 and Directive (EU) 2020/1828 (Data Act). *Official Journal of the European Union*, L, 2023/2854, 22 December 2023. http://data.europa.eu/eli/reg/2023/2854/oj

Federal Trade Commission. (2025). *FTC staff report on AI partnerships & investments 6(b) study* (January 2025). Retrieved from https://www.ftc.gov/reports/ftc-staff-report-ai-partnerships-investments-6b-study. Accessed November 30, 2026.

Florez Ramos, E., & Blind, K. (2020). Data portability effects on data-driven innovation of online platforms: Analyzing Spotify. *Telecommunications Policy, 44*(9), Article 102026. https://doi.org/10.1016/j.telpol.2020.102026

Kreps, D. M., & Scheinkman, J. A. (1983). Quantity precommitment and Bertrand competition yield Cournot outcomes. *Bell Journal of Economics, 14*(2), 326–337. https://doi.org/10.2307/3003636

Levitan, R., & Shubik, M. (1972). Price duopoly and capacity constraints. *International Economic Review, 13*(1), 111–122. https://doi.org/10.2307/2525908

Maskin, E., & Tirole, J. (1988). A theory of dynamic oligopoly, II: Price competition, kinked demand curves, and Edgeworth cycles. *Econometrica, 56*(3), 571–599. https://doi.org/10.2307/1911701

McKelvey, R. D., & Palfrey, T. R. (1995). Quantal response equilibria for normal form games. *Games and Economic Behavior, 10*(1), 6–38. https://doi.org/10.1006/game.1995.1023

Mendelson, H. (1985). Pricing computer services: Queueing effects. *Communications of the ACM, 28*(3), 312–321. https://doi.org/10.1145/3166.3171

Mueller, M. L. (2025). It's just distributed computing: Rethinking AI governance. *Telecommunications Policy, 49*(3), Article 102917. https://doi.org/10.1016/j.telpol.2025.102917

OpenRouter. (2026a). *Provider routing* [Documentation]. Retrieved from https://openrouter.ai/docs/guides/routing/provider-selection. Accessed November 30, 2026.

OpenRouter. (2026b). *How OpenRouter routes traffic between providers* [Documentation]. Retrieved from https://openrouter.ai/docs/guides/providers/traffic-routing. Accessed November 30, 2026.

OpenRouter. (2026c). *Model endpoints API* [Documentation]. Retrieved from https://openrouter.ai/docs. Accessed November 30, 2026.

Osborne, M. J., & Pitchik, C. (1986). Price competition in a capacity-constrained duopoly. *Journal of Economic Theory, 38*(2), 238–260. https://doi.org/10.1016/0022-0531(86)90117-1

Osorio, C. P., & Gojo Cruz, J. I. (2025). Promoting free flows via competition law: An AI industry blueprint for Southeast Asia. *Telecommunications Policy, 49*(5), Article 102953. https://doi.org/10.1016/j.telpol.2025.102953

Ozu, A., Kasuga, N., & Morikawa, H. (2020). Cloud computing and its impact on the Japanese macroeconomy–its oligopolistic market characteristics and social welfare. *Telecommunications Policy, 44*(1), Article 101852. https://doi.org/10.1016/j.telpol.2019.101852

Pakes, A., & McGuire, P. (1994). Computing Markov-perfect Nash equilibria: Numerical implications of a dynamic differentiated product model. *RAND Journal of Economics, 25*(4), 555–589. https://doi.org/10.2307/2555975

Rust, J. (1987). Optimal replacement of GMC bus engines: An empirical model of Harold Zurcher. *Econometrica, 55*(5), 999–1033. https://doi.org/10.2307/1911259

Ünver, M. B. (2019). What cloud interoperability connotates for EU policy making: Recurrence of old problems or new ones looming on the horizon? *Telecommunications Policy, 43*(2), 154–170. https://doi.org/10.1016/j.telpol.2018.09.007

# Appendix A. Proofs {.unnumbered}

*Proof of Proposition 1.* Fix a state *S* and the rival's strategy σ~*j*~. The rival's price affects Π~*i*~ only through the stage profit (Eq. 4), and the rival's capacity action affects the continuation state only through the transition (Eq. 2). The expected payoff in Eq. (5) of action (*p*, *k*) is therefore

*v~i~*(*p*, *k* | *S*) = *f~i~*(*p* | *S*) + *g~i~*(*k* | *S*), (A.1)

where *f~i~*(*p* | *S*) = Σ~*p~j~*~ σ~*j*~^P^(*p~j~* | *S*) Π~*i*~^0^(*S*, *p*, *p~j~*) and *g~i~*(*k* | *S*) = −*AC~i~*(*k*) + β Σ~*k~j~*~ σ~*j*~^K^(*k~j~* | *S*) Σ~λ′~ *P*~λ~(λ′ | λ) *V~i~*(*m~i~*′(*k*), *m~j~*′(*k~j~*), λ′). Here Π^0^ is the stage profit excluding adjustment costs, and σ~*j*~^P^ and σ~*j*~^K^ are the marginals of σ~*j*~; only the marginals enter, whatever the correlation between *p~j~* and *k~j~*. The logit form of Eq. (6) with an additively separable index gives

σ~*i*~(*p*, *k* | *S*) = [exp(*f~i~*(*p*)/ρ) / Σ~*p*′~ exp(*f~i~*(*p*′)/ρ)] × [exp(*g~i~*(*k*)/ρ) / Σ~*k*′~ exp(*g~i~*(*k*′)/ρ)], (A.2)

which is a product of marginals. Applying this to both hosts, the marginals of σ~*j*~ in *f~i~* and *g~i~* are the logit marginals, so σ^P^ is a logit quantal-response equilibrium of the stage game and σ^K^ is a logit equilibrium of the capacity game with continuation values *V~i~*. Finally, ln Σ~*p*,*k*~ exp((*f* + *g*)/ρ) = ln Σ~*p*~ exp(*f*/ρ) + ln Σ~*k*~ exp(*g*/ρ), so

*V~i~*(*S*) = ργ + ρ ln Σ~*p*~ exp(*f~i~*/ρ) + ρ ln Σ~*k*~ exp(*g~i~*/ρ); (A.3)

the first logsum is a function of the state alone and enters the capacity game only through *V*. □

*Proof of Proposition 2.* Let *K~A~* + *K~B~* ≤ λ and *K~i~* > 0, and fix *p~j~*. We first show that *q~i~* = *K~i~* for every *p~i~*. If *p~i~* < *p~j~*, then *d~i~* = λ ≥ *K~i~*, so *q~i~* = *K~i~*. If *p~i~* > *p~j~*, then *d~i~* = 0 and *d~j~* = λ, so *q~i~* = min{*K~i~*, max(0, λ − *K~j~*)} = *K~i~*, because λ − *K~j~* ≥ *K~i~*. If *p~i~* = *p~j~*, then *d~i~* = *d~j~* = λ/2; if *K~j~* ≤ λ/2 then *q~i~* = min{*K~i~*, λ − *K~j~*} = *K~i~*, and if *K~j~* > λ/2 then *K~i~* ≤ λ − *K~j~* < λ/2 and *q~i~* = min{*K~i~*, λ/2} = *K~i~*. Quantity is therefore *K~i~* regardless of prices. Directed demand *d~i~* is weakly decreasing in *p~i~*, so the rejection cost is weakly smaller at a higher price (under either specification of Section 6.4). Hence Π~*i*~(*p̄*, *p~j~*) − Π~*i*~(*p*, *p~j~*) ≥ (*p̄* − *p*)*K~i~* > 0 for every *p* < *p̄* and every *p~j~*. Since *f~i~*(*p*) is an expectation of stage profits, *f~i~*(*p̄*) − *f~i~*(*p*) ≥ (*p̄* − *p*)*K~i~* > 0, so by Proposition 1 σ~*i*~^P^(*p̄*) > σ~*i*~^P^(*p*), and the ratio σ~*i*~^P^(*p̄*)/σ~*i*~^P^(*p*) ≥ exp((*p̄* − *p*)*K~i~*/ρ), which diverges as ρ → 0. □

*Proof of Proposition 3.* Let *K~A~*, *K~B~* ≥ λ and consider a pure profile (*p~i~*, *p~j~*). Suppose *p~i~* < *p~j~*. Then *d~i~* = λ ≤ *K~i~*, so host *i* serves everyone, *q~j~* = min{*K~j~*, 0 + max(0, λ − *K~i~*)} = 0, and host *j* earns zero. By matching *p~i~*, host *j* earns (*p~i~* − *c*)λ/2 > 0, since *p~i~* ≥ *p*~min~ > *c* and λ/2 ≤ *K~j~*, so no asymmetric profile is an equilibrium. At a symmetric profile (*p*, *p*) each host earns (*p* − *c*)λ/2, raising the price yields zero, and the best downward deviation is to the next lower grid price *p*^−^, which yields (*p*^−^ − *c*)λ because then *d~i~* = λ ≤ *K~i~* and no rejection cost is incurred. The deviation is unprofitable if and only if *p*^−^ − *c* ≤ (*p* − *c*)/2, and if *p* = *p*~min~ there is no lower price. For the bound, write *p*^−^ = *p* − *s*, where *s* is the local grid step. The condition becomes *p* − *c* − *s* ≤ (*p* − *c*)/2, that is, *p* − *c* ≤ 2*s*. □

*Remark.* Proposition 3 describes pure-strategy equilibria. We do not claim that the stage game has no mixed-strategy equilibria in these states, and in the logit equilibrium with ρ > 0 the price distribution is spread over the grid. By McKelvey and Palfrey (1995), limit points of logit equilibria as ρ → 0 are Nash equilibria of the stage game.

*Proof of Proposition 4.* Write *V* for a host's value and use the one-shot deviation principle, which applies because the game is a discounted Markov game with a finite state space. A host earns 2*l* if it undercuts a rival at *H* (it serves all demand at *L*), *l* when both post *L*, *h* when both post *H*, and zero when it is the dearer host. Let the mover face a rival at price *p~r~*.

(a) Always-*L*. After the first move both hosts are at *L* and each earns *l*, so the value at any state with the rival at *L* is *l*/(1 − β). A deviation to *H* against a rival at *L* yields zero in the move period, and zero again in the next period because the rival keeps *L*, after which the mover returns to *L*: its value is β²*l*/(1 − β) < *l*/(1 − β). Against a rival at *H* (a transient state), complying yields 2*l* + β*l*/(1 − β); deviating to *H* yields *h* + 0 + β²*l*/(1 − β), and the difference is 2*l* + β*l* − *h* > 0 because *h* < 2*l*.

(b) Matching. Prices stay at (*H*, *H*) forever and the value is *h*/(1 − β). Against a rival at *H*, deviating to *L* gives 2*l* now and then (*L*, *L*) forever, since the rival matches: 2*l* + β*l*/(1 − β). Complying is weakly better if and only if *h* ≥ *l*(2 − β), that is, β ≥ 2 − *r*. Against a rival at *L* (off the path), complying gives *l*/(1 − β), whereas raising the price to *H* gives zero now and then, because the rival matches, (*H*, *H*) forever: β*h*/(1 − β). Complying is weakly better if and only if *l* ≥ β*h*, that is, β ≤ 1/*r*. The two conditions together are equivalent to *r* ∈ [2 − β, 1/β], an interval of width 1/β − 2 + β = (1 − β)²/β.

(c) Always-*H*: deviating to *L* against a rival at *H* gives 2*l* in the move period and again in the next period, because the rival keeps *H*, after which the mover returns to *H*: 2*l*(1 + β) + β²*h*/(1 − β), against *h*/(1 − β); the difference is (2*l* − *h*)(1 + β) > 0. Anti-matching (*H* against *L*, *L* against *H*): from a rival at *L* the mover posts *H*, the rival (facing *H*) posts *L*, and the mover (facing *L*) posts *H* again, so the mover earns zero forever; deviating to *L* earns at least *l* in the move period, a strict gain. □

*Proof of Proposition 5.* Payoffs. For (scarce, scarce), total capacity equals *D*, so each host sells *D*/2 whatever the prices (the argument of Proposition 2) and *H* is dominant under either protocol; each earns *h*. Consider (ample, scarce), with *A* scarce and *B* ample, and the flows (*A*, *B*): at (*L*, *L*), (*l*, *l*); at (*L*, *H*), (*l*, *h*), since *A* sells its capacity *D*/2 and the residual *D*/2 goes to *B* at *H*; at (*H*, *L*), (0, 2*l*); at (*H*, *H*), (*h*, *h*). In the simultaneous game, *A* is indifferent when *B* plays *H* with probability *l*/*h*, and *B* is indifferent when *A* plays *H* with probability *r* − 1 < 1; the equilibrium is mixed, *A* earns *l* and *B* earns *h*. Profile E1 (*A* always *L*; *B* plays *H* against *L* and *L* against *H*) puts the outcome at (*L*, *H*) forever, with flows (*l*, *h*).

The deviation checks are as follows. For *A*, against *B* at *H*, deviating to *H* gives *h* + β²*l*/(1 − β) (because *B* then undercuts, so *A* earns zero in the next period) against *l*/(1 − β), which is worse for the deviator if and only if *l*(1 + β) ≥ *h*, that is, β ≥ *r* − 1; against *B* at *L*, deviating to *H* gives β²*l*/(1 − β) < *l*/(1 − β). For *B*, against *A* at *L*, deviating to *L* gives *l* + β(*l* + β*h*/(1 − β)) < *h*/(1 − β), since *l* < *h*; against *A* at *H* (off the path), complying (undercutting) gives 2*l* + β*l* + β²*h*/(1 − β) and deviating to *H* gives *h*/(1 − β); complying is weakly better if and only if *l*(2 + β) ≥ *h*(1 + β), that is, β ≤ (2 − *r*)/(*r* − 1). So E1 is an equilibrium if and only if *r* − 1 ≤ β ≤ (2 − *r*)/(*r* − 1).

(a) With simultaneous pricing, the payoff matrix of Table 4 gives scarce capacity a higher payoff against either rival action (*h* > *h* − φ and *l* > *l* − φ), so scarce capacity is strictly dominant. (b) For the alternating-pricing column, the return to choosing ample over scarce capacity is −φ against a scarce rival and *h* − *l* − φ against an ample rival. Hence (scarce, scarce) is an equilibrium, (ample, ample) is an equilibrium if and only if φ ≤ *h* − *l*, and in a mixed pair the ample host would switch to scarce (gaining φ), so mixed pairs are not equilibria. (c) At any pricing outcome with constant prices, total per-period profit is at most 2*h* (it equals 2*h* at (*H*, *H*) and at most 2*l* < 2*h* elsewhere), so one host earns at most *h* − φ net of holding cost in (ample, ample). Deviating to scarce capacity and posting *L* guarantees *l* each period against any rival price (a scarce host at *L* sells *D*/2 whether it ties or undercuts), and the pricing outcome after the deviation has constant prices in the subgames we consider, so the deviation is profitable whenever *h* − φ < *l*.

Nonemptiness of the interval for β. The four inequalities that must hold are 2 − *r* ≤ 1/*r*, which is (*r* − 1)² ≥ 0; 2 − *r* ≤ (2 − *r*)/(*r* − 1), which is *r* ≤ 2; *r* − 1 ≤ 1/*r*; and *r* − 1 ≤ (2 − *r*)/(*r* − 1). The last two are both equivalent to *r*² − *r* − 1 ≤ 0, that is, *r* ≤ (1 + √5)/2. □

*Remark (cycles with asymmetric capacities).* With one scarce host *A* and one ample host *B*, the profile in which *A* matches the rival's price and *B* plays the opposite price traces the four-move cycle (*H*, *L*), (*L*, *L*), (*L*, *H*), (*H*, *H*) (prices of *A* and *B*), with flows (0, 2*l*), (*l*, *l*), (*l*, *h*), (*h*, *h*). Writing *V~k~* = *f~k~* + β*V*~*k*+1~ around the cycle and checking the four one-shot deviations gives four inequalities in (*r*, β). We solved them numerically, and they agree with an enumeration of all pure profiles at every point of a grid of 197 values of β and five values of *r*. The cycle is an equilibrium for small β and not on the interval of Proposition 5.

# Appendix B. Computation {.unnumbered}

*B.1. Simultaneous pricing.* (i) For each of the 75 states, the 4 × 4 logit pricing game is solved by damped best-response iteration (damping 0.1, tolerance 10^−12^). (ii) Value functions start at zero with uniform capacity strategies, or at the random draws described in B.3. In each outer iteration the 3 × 3 capacity game in every state is formed from the current continuation values and solved by damped iteration (damping 0.3, tolerance 10^−10^), starting from the previous iteration's capacity strategies. The value functions are then updated with step 0.3, adding the inclusive value of the pricing stage, as in Eq. (A.3). (iii) Iteration stops when the largest change in any value is below 10^−4^. Ergodic averages are computed from the stationary distribution of the Markov chain induced by the final strategies. Warm-starting the capacity game from the previous iteration's strategies is necessary for convergence: restarting it from uniform strategies in every iteration makes the value iteration oscillate between equilibria of the stage capacity game.

*B.2. Verification.* In the base scenario, the solver gives an average transaction price of 1.12607, industry profit of 12.9059, consumer surplus of 9.47719, and mean capacity of 59.77984 from the uniform start. A solver that solves the full 12 × 12 game in each state without using Proposition 1 gives the same values to five decimals.

*B.3. Starting points.* Start 0 uses uniform capacity strategies and zero values. Random starts draw each state's capacity strategies from a Dirichlet(1, 1, 1) distribution and initial values uniformly from [0, 150]; the draws are seeded and reproducible. Tables 7 and B.2 use 51 starts per scenario (start 0 and 50 random starts); Table 10 uses five starts for simultaneous and three for committed pricing (zero values and two draws of initial values from [0, 150]).

*B.4. Committed (alternating-move) pricing.* The value functions *V~i~*^*s*^(*m~A~*, *m~B~*, λ, *p~r~*), for host *i* when host *s* is about to move, are four arrays with 600 entries each on the eight-point grid (2,400 unknowns). The mover's logit choice over its 24 joint actions (price and capacity) is computed from Eq. (7); the non-mover's value is the expectation of its flow profit and continuation value under the mover's choice probabilities. The system is solved by damped value iteration (step 0.5, tolerance 10^−9^, at most 30,000 iterations) at ρ = 2. For ρ ≤ 1 value iteration does not converge, which is why Section 6.4 reports moderate payoff noise. In the base scenario at ρ = 2 the solver gives mean capacity 57.97, average price 1.191, industry profit 13.99, and consumer surplus 7.82.

*B.5. Benchmarks.* The joint-profit and planner benchmarks are solved by value iteration on the deterministic problem (no payoff shocks), maximizing over price pairs state by state, since prices do not affect transitions. Ergodic averages start from zero replicas and medium demand.

*B.6. Conditions of Propositions 4 and 5.* For each price grid, marginal cost, and discount factor in Table 5, all pairs of grid prices (*L*, *H*) with *L* > *c* are enumerated, *r* = (*H* − *c*)/(*L* − *c*) is computed, and the conditions of Propositions 4(b) and 5 are checked directly (code `check_prop_conditions.py`).

*B.7. Demand scenarios.* [[AUTHOR: state the transition matrices of the persistent, i.i.d., and growth-skewed demand scenarios used in Tables 7 and 9; they are not recoverable from the earlier text.]]

*B.8. Timing experiment.* Designs C1 and C1s use the simultaneous pricing stage of the baseline and a two-phase capacity game: in C1 host A may change capacity in phase 0 and host B in phase 1; in C1s both may change capacity in phase 0 and neither in phase 1. The non-adjusting host's value is its expected continuation under the adjusting host's logit choice. Table B.1 reports mean capacity under the four designs.

**Table B.1.** Mean installed capacity under four timing designs.

| Scenario | C0: simultaneous prices, capacity every period | C1: simultaneous prices, capacity staggered | C1s: simultaneous prices, capacity every second period | C2: committed prices, capacity staggered |
|---|---|---|---|---|
| Base (ρ = 2) | 45.0–45.7 | 45.0 | 45.0–45.3 | 58.0 |
| ρ = 3 | 53.7 | 46.1–53.9 | 46.0–53.9 | 55.9 |
| *c* = 0.4 | 45.0–45.8 | 45.1 | 45.0–45.3 | 57.3 |
| *FC* × 2 | 45.0 | 45.0 | 45.0 | 58.5 |
| β = 0.9 | 45.0–45.5 | 45.1 | 45.0–45.3 | 56.0 |

*Note.* Eight-point price grid, ρ = 2 unless varied. Capacity is in request-units (15 per replica). Ranges are over three starting points per design. The i.i.d. demand scenario is omitted until its transition matrix is stated (B.7). Code: `timing.py` (C1, C1s) and `timing_c0c2.py` (C0, C2).

# Appendix C. Price paths under committed pricing {.unnumbered}

Fig. C.1 shows equilibrium price paths under committed pricing at fixed capacities and ρ = 0.1, with the demand regime held fixed and each mover playing its most likely price. With one replica each and medium demand, both hosts post the reservation price in every period, as in Proposition 2. With three replicas each and medium demand, the path is an undercutting cycle: the hosts undercut each other one grid step at a time from 1.50 to 0.87, one host then undercuts to the floor price of 0.40, and the rival restores the price to 1.50. With three replicas each and high demand, both hosts stay at the floor price. These cycles are not a robust property of the model: with demand held constant at the medium level, the equilibrium is a price war at the floor price, and with demand constant at the high level a four-move cycle appears instead. We report them to illustrate the mechanism, not to establish it.

[[AUTHOR: supply the price-path figure as a separate file, Figure_C1.]]
