---
title: "Price commitment, rejection costs, and capacity in AI inference markets: Implications for switching and routing policy"
---

# Abstract {.unnumbered}

Once the weights of a large language model are released, many independent hosts can serve it. They post per-token prices, and developers increasingly reach them through routers that resend a request to another host when the first one is full. Competition policy toward cloud and AI markets has concentrated on switching costs. We ask what switching can achieve when capacity takes time to build and is costly to shed, and how repricing frequency and routers' handling of capacity errors affect prices and investment. We compute Markov perfect equilibria of a duopoly in which hosts set prices and adjust lumpy capacity with a lag and sunk costs. When installed capacity falls short of demand, posting the reservation price is a dominant strategy, so even frictionless switching does not restrain prices. Price competition does not leave the market short of capacity. When hosts keep prices fixed between revisions, prices and profits rise at customers' expense. In the base case, capacity rises above the efficient level only when a host is penalized for requests it turns away even though a rival serves them, as under routers that demote hosts for every capacity error, and commitment lowers the penalty at which this overbuilding begins; whether it occurs depends on how large replicas are relative to demand. If only requests that no host serves are penalized, committed pricing keeps capacity close to the efficient level in every setting we examine. Routers' rules for capacity errors can therefore shape investment, not just reliability.

**Keywords:** artificial intelligence; cloud computing; switching costs; capacity investment; price competition; Edgeworth cycles; digital platforms

# 1. Introduction

Debates about competition in artificial intelligence (AI) have centred on the frontier: which firms can train the most capable models, and whether the cloud providers that fund them can lock developers into their infrastructure (Competition and Markets Authority [CMA], 2025; Federal Trade Commission [FTC], 2025). Beneath the frontier, a second market has grown with much less attention. When a model's weights are published, anyone with graphics processing units (GPUs) can serve it, and models such as Llama 3.3 70B and the DeepSeek family are now offered by dozens of independent hosts through almost identical application programming interfaces (APIs). Developers call these hosts directly or go through routers, which list each host's per-token price and, if the chosen host rejects a request for lack of capacity, pass it on to another (OpenRouter, 2026a). The product is the same everywhere, prices are posted, and switching happens automatically. At first sight, this is close to the textbook case in which price competition should work well.

Two features of the market complicate that picture. The first is that capacity is lumpy and slow to adjust. A host serves a model on replicas, each a fixed bundle of GPUs. Adding a replica means securing hardware, deploying the model, and testing it; releasing one early usually means forfeiting part of a reservation contract. The second is that posted prices change far less often than demand. In a community-maintained record of hosts' list prices, the price of a given model at a given host changes in only 1.7% of host-months, and four out of five host-model series observed for at least six months show no recorded change at all (Section 2.2). The record is imperfect, but it points to prices that stay put for long periods. A price that remains in force until the next revision is, in effect, a commitment.

Both features matter for current policy. The European Union (EU) Data Act bans switching charges between data processing services from 12 January 2027 (Regulation (EU) 2023/2854, Art. 29). The CMA (2025) concluded that technical and commercial barriers to switching weaken competition in cloud services, and the FTC (2025) examined whether cloud providers' investments in AI developers raise switching costs. In all three cases, switching is treated as the main lever. Yet easier switching can only lower prices if there is spare capacity to switch to, and that capacity is itself chosen by firms in response to how prices are set.

We study this interaction in a dynamic game between two hosts. Each period, a host posts a price from a finite grid and decides whether to add a replica, retire one, or do nothing. Requests go to the cheaper host until its capacity runs out and then spill over to the rival, which is how router fallback works. A host that turns away requests its price has attracted bears a rejection cost, which we interpret as the routing priority it loses when it returns capacity errors. New capacity arrives with a one-period lag, and changing capacity incurs a sunk cost. We compute stationary Markov perfect equilibria (MPE) with extreme-value payoff shocks, first with simultaneous pricing in every period and then with prices that are committed between alternating revisions, as in Maskin and Tirole (1988).

The paper contributes to the policy debate in three ways.

First, it shows that frictionless switching does not restrain prices when aggregate capacity is short of demand. If the two hosts together cannot serve the market, posting the reservation price dominates every lower price, because undercutting brings in no extra volume (Proposition 2). The logic goes back to Kreps and Scheinkman (1983), but its policy implication is specific to this setting: portability rules help customers only when rival capacity is sitting idle.

Second, price competition does not lead hosts to underinvest. Because demand is inelastic up to the reservation price, the capacity that maximizes joint profit is also the capacity that maximizes total surplus, and in none of the scenarios we solve does equilibrium capacity fall below it. Competition hands surplus to customers without starving the market of capacity. Where it produces too much capacity instead, the loss is modest: about 4% of total surplus in the base case.

Third, and most relevant for policy design, the frequency of repricing interacts with the way routers treat capacity errors. Holding prices fixed between revisions raises prices and industry profit at customers' expense. What it does to capacity depends on who bears the cost of a rejected request (Section 6.4). In the base case, if only requests that no host ends up serving are penalized, capacity is efficient under both pricing protocols whatever the size of the penalty, and commitment simply moves about 2 units of surplus per period from customers to hosts. If a host is instead penalized for every request it turns away, including those a rival then serves, hosts overbuild once the penalty is large enough, and commitment lowers the penalty at which this starts. At the base penalty, committed pricing adds roughly one replica relative to simultaneous pricing and costs about 11% of total surplus. We should stress that this overbuilding is not general. When we vary capacity per replica and the scale of demand, it appears in only two of the eight settings in which all runs converge, whereas committed pricing under the failure-based rule keeps capacity within half a replica of the efficient level in every one of them (Appendix B, Table B.2). Routers' demotion rules, which are private governance choices made with reliability in mind, can therefore determine whether infrequent repricing comes with wasteful capacity or only with higher prices. Fig. 1 in Section 5.3 sketches the mechanism.

We should be clear from the outset about what the paper does not do. The parameters are illustrative rather than estimated, and the comparison with data is qualitative. Where a result depends on how coarse the price grid is, we say so and do not base policy conclusions on it. And the analytical results on committed pricing come from a two-price benchmark whose conditions do not hold in the numerical settings, so they illustrate a mechanism rather than establish the numerical findings (Section 5.3 and Appendix C).

The rest of the paper is organized as follows. Section 2 describes the market and Section 3 places the paper in the literature and the policy debate. Section 4 sets out the model, and Section 5 presents the analytical results and the intuition for the main mechanism. Section 6 reports the numerical results, Section 7 sets out their policy implications by addressee, Section 8 discusses limitations, and Section 9 concludes. Proofs, computational details, and the two-price benchmark for committed pricing are in the appendices.

# 2. The market for open-weight model inference

## 2.1. Providers, customers, transactions, and capacity

The market we have in mind is serverless API inference for open-weight language models. Table 1 shows how each element of the model corresponds to this market.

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

We leave aside GPU rental markets, where what is traded is hardware time rather than served requests, and the capital expenditure of hyperscalers, which supports many products at once. Inference for open-weight models is the part of AI infrastructure where the assumptions of a homogeneous good and costless overflow are easiest to defend: the weights are the same across hosts, and routing between them is automated.

## 2.2. Prices and repricing

To describe prices, we built a monthly panel from the public version history of the LiteLLM price file, a community-maintained list of per-token prices that developers use to track costs across providers (BerriAI, 2026). For each month from September 2023 to November 2026, we take the last version of the file and record, for each host and model family, the lowest price among the host's variants of that model. Prices are expressed per million tokens, blending three input tokens for every output token. Gateways that resell other hosts' capacity are excluded. Table 2 summarizes four widely served families.

**Table 2.** Host prices for four open-weight model families (US dollars per million tokens, blended 3:1 input:output).

| Model family | First month with ≥ 5 hosts | Hosts | Median price [IQR] | November 2026: hosts | Median price [IQR] |
|---|---|---|---|---|---|
| Llama 3.1 70B | Aug 2024 | 5 | 0.99 [0.64–1.00] | 12 | 0.70 [0.35–0.74] |
| Llama 3.3 70B | Jan 2025 | 5 | 0.72 [0.71–0.88] | 26 | 0.71 [0.20–0.75] |
| DeepSeek V3 | Jul 2025 | 7 | 0.90 [0.39–1.62] | 16 | 0.54 [0.42–0.94] |
| DeepSeek R1 | Jul 2025 | 7 | 0.96 [0.63–3.18] | 18 | 1.10 [0.91–2.36] |

*Note.* IQR: interquartile range across hosts. Source: monthly snapshots of the LiteLLM price file (BerriAI, 2026); code: `panel.py`. The record is maintained by contributors and may lag providers' own price changes.

Three patterns are worth noting. The number of hosts serving a family grows quickly after release; across six families, the panel contains 37 distinct hosts. Prices are rarely revised: of the 1,603 host-family-months in which a host lists the same family in consecutive months, the recorded price changes in only 1.7%, and 84 of the 104 host-family series observed for at least six months show no recorded change at all. And prices remain dispersed; in November 2026, the interquartile range for Llama 3.3 70B spans more than a factor of three. Contributors may miss or record some changes late, so the true frequency of revisions may be somewhat higher, and the figures should be read as descriptive.

The first two patterns motivate the model. Many hosts serve the same weights, and posted prices stay in force long enough to act as commitments. The third pattern, persistent dispersion, cannot be explained by a model with a homogeneous good; we return to it in Section 8.

## 2.3. Routing and capacity errors

A saturated host returns a rate-limit error (HTTP status 429), and the router then retries the request at another host. The documentation of OpenRouter, a widely used router, describes both steps. Among the inputs that determine each host's share of traffic, it lists "how often the provider rejects requests with a 429 because it is out of capacity". It adds that "a burst of 429s or a jump in latency briefly lowers a provider's share", that "a provider whose errors or 429s are far worse than the model's other providers gets no traffic until it recovers", and that "if a request fails, the retry is picked the same way from the providers that are left" (OpenRouter, 2026a, 2026b). Under this rule, a host's share falls with its 429 rate whether or not the retry succeeds elsewhere. A rejection is therefore costly to the host that issues it even when another host ends up serving the request, because it is the router, not the customer, that imposes the cost. For this reason the model charges the rejection cost on all directed demand that a host cannot serve, regardless of whether the rival serves it. Section 6.4 compares this with an alternative rule under which only requests that no host serves are penalized.

# 3. Related literature and policy debates

*Switching costs and cloud competition policy.* Recent interventions in cloud markets have targeted switching frictions. The CMA (2025) found that egress fees and licensing practices weaken competition among the leading cloud providers; the EU Data Act prohibits switching charges between data processing services from 12 January 2027 (Regulation (EU) 2023/2854, Art. 29); and the FTC (2025) staff report examined AI partnerships and investments. Research in this journal has approached these questions from several directions. Ünver (2019) shows how vendor lock-in in cloud services can result from coupling and layering strategies and argues for a comprehensive EU approach to interoperability rather than narrow, foreclosure-based interventions. Ozu et al. (2020) document the oligopolistic structure of cloud markets and estimate its welfare effects, and Florez Ramos and Blind (2020) show how portability rules change platforms' incentives to innovate when competitors are only a click away. Turning to AI, Mueller (2025) argues that AI is best understood, and governed, as a distributed-computing ecosystem of data, compute, networks, and software, while Osorio and Gojo Cruz (2025) propose a competition-law framework for the free flow of data, compute, and models. The closest paper to ours is Doyle (2026), who studies the dynamic pricing of a congestible, capacity-constrained input under stochastic demand and finds that concentrated markets underuse it. We place our model at the frictionless end of the switching spectrum and ask what frictionless switching can and cannot achieve when capacity is chosen by firms and prices are committed.

*Pricing and capacity of computing services.* A long line of work in information systems and operations treats computing as a service facility whose users bear delay costs (Dewan & Mendelson, 1990; Mendelson, 1985). Later papers extend the analysis to competing providers (Allon & Federgruen, 2007; Cachon & Harker, 2002) and design markets for computing resources (Bapna et al., 2008). Most of this work is static or considers a single decision-maker; we add dynamic capacity investment with adjustment frictions among strategic rivals.

*Capacity-constrained price competition.* Capacity limits can rule out pure-strategy price equilibria (Levitan & Shubik, 1972; Osborne & Pitchik, 1986), and when capacity is chosen before prices, the outcome can be Cournot (Kreps & Scheinkman, 1983), although this depends on the rationing rule (Davidson & Deneckere, 1986). Our stage game uses efficient rationing, which is what router fallback amounts to, and Propositions 2 and 3 restate this logic for our setting. We treat them as building blocks rather than contributions.

*Dynamic oligopoly with lumpy capacity.* Ericson and Pakes (1995) and Pakes and McGuire (1994) provide the framework for computing MPE with investment. Besanko and Doraszelski (2004) apply it to capacity and show how asymmetries in firm size can arise endogenously, and Doraszelski and Satterthwaite (2010) show how extreme-value shocks guarantee existence. The closest model to ours is that of Besanko et al. (2010a). In their duopoly, firms set prices for differentiated products under soft capacity constraints, with production costs that rise steeply beyond capacity and an obligation to serve all demand, and they invest and disinvest in lumpy units of capacity. They show that low product differentiation, low sunkness, and high depreciation favour preemption races, that equilibria are often multiple, and that excess capacity in the short run often goes together with capacity coordination in the long run. Besanko et al. (2010b) document multiple equilibria in related models. Our model departs from theirs in three ways, each drawn from how inference markets work: the product is homogeneous, capacity is a hard constraint with automatic overflow to the rival, and a host that turns a request away may bear a cost imposed by the router. These features allow us to ask a question that their framework does not address, namely how the timing of price commitments and the router's treatment of rejections jointly shape investment. Maskin and Tirole (1988) show that committed prices under alternating moves can sustain prices above the competitive level, as well as Edgeworth cycles, when capacities are fixed; we add the choice of capacity to their protocol.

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

We compare equilibrium outcomes with a single benchmark, in which one decision-maker chooses both hosts' prices and capacity actions, without payoff shocks, to maximize joint profit. Since demand is inelastic up to *p̄*, this decision-maker charges *p̄* and captures the entire surplus, so joint profit equals total surplus less rejection costs. We also solve the problem of a planner who maximizes total surplus, valuing a served request at *p̄* − *c* and allocating requests between hosts directly. In the base scenario, both choose the same capacity, 45.0 request-units on average; total surplus is 23.79 per period under joint-profit maximization and 24.41 under the planner, the difference being the rejection cost incurred by the joint-profit solution. We therefore call this level the efficient capacity. The same is true in every scenario of Table 5: in all 17 scenarios, joint-profit maximization and the planner choose a mean capacity of 45.0, and their surplus differs only by the rejection cost incurred under joint-profit maximization (Appendix B; code `planner_all.py`). We do not use a market-share benchmark, in which demand is divided in proportion to capacity, because such a rule produces overinvestment by construction.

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

Proposition 1 follows from two maintained features of the model: prices do not affect how the state evolves, and the capacity action affects current profit only through its own adjustment cost. We use the result as a computational device rather than as a substantive finding. It replaces a 12 × 12 game in each state with a 4 × 4 pricing game, which is solved once, and a 3 × 3 capacity game, which is solved inside the value iteration. The proof is in Appendix A.

## 5.2. The pricing stage at scarcity and abundance

**Proposition 2** (Scarcity). Suppose *K~A~* + *K~B~* ≤ λ and *K~i~* > 0. Then the reservation price *p̄* strictly dominates every lower price for host *i* in the stage game. Consequently, *p̄* is host *i*'s modal price in the logit equilibrium, and its probability tends to one as ρ → 0.

**Proposition 3** (Abundance). Suppose *K~A~* ≥ λ and *K~B~* ≥ λ, and let *p*~min~ > *c* be the lowest grid price. The pure-strategy Nash equilibria of the stage game are exactly the symmetric pairs (*p*, *p*) in which either *p* = *p*~min~ or the next lower grid price *p*^−^ satisfies *p*^−^ − *c* ≤ (*p* − *c*)/2. Any pure-strategy equilibrium price above *p*~min~ therefore has a margin of at most twice the local step of the grid.

Proposition 2 restates the argument of Kreps and Scheinkman (1983) in our setting: when the two hosts together cannot serve the market, undercutting gains no volume, so charging the high price costs nothing. Proposition 3 is the Bertrand paradox on a discrete grid. Taken together, they imply that in the simultaneous-move stage game, margins above the grid bound can arise only when total capacity is short of demand. Section 7.1 develops the policy implications of Proposition 2.

## 5.3. Why committed prices can raise capacity

The intuition for the role of commitment is straightforward. Under simultaneous pricing, an undercut lasts a single period, because the rival can respond at once; a host therefore gains little from holding spare capacity to serve the extra demand a lower price attracts. Committed prices change this calculation. A price posted by the mover stays in force until its next turn, so a host that undercuts a committed rival attracts all directed demand for the whole period, and the rival cannot respond until it moves. If the undercutting host lacks the capacity to serve this demand, the excess spills over to the rival. Whether that matters to the undercutter depends on who pays for the rejection. If the router penalizes every rejection, the undercutter pays for the overflow even though the rival serves it, and an extra replica becomes a way of protecting the margin from undercutting. Since each host reasons in the same way, one host's expansion makes expansion more attractive for the other, and capacity becomes a strategic complement. If only requests that no host serves are penalized, by contrast, the rival absorbs the overflow at no cost to the undercutter, and an extra replica protects nothing. Fig. 1 summarizes the argument.

![**Fig. 1.** Who pays for a rejected request, and how this drives investment under committed prices. Numbers refer to the base scenario at ρ = 2 on the eight-point grid (Tables 7 and 8).](Figure_1.png){width=100%}

Appendix C formalizes the first part of this argument in a two-price benchmark with fixed demand and no rejection cost. In that benchmark, committed prices can sustain the high price (Proposition C.1), and a high-capacity equilibrium can exist under committed pricing but not under simultaneous pricing (Proposition C.2). The conditions for these results are narrow, however, and they are not met in the numerical settings (Table C.2), so the benchmark illustrates the channel without establishing the numerical results. As Section 6.4 shows, in the full model the channel is active only when hosts are penalized for rejected requests that a rival serves.

# 6. Numerical results

## 6.1. Computation

We solve the model as a nested fixed point. Appendix B describes the algorithm, how we verified it, and how starting points are drawn. Because the model may have several equilibria, each scenario is solved from 21 starting points, the uniform start and 20 random draws, and we report every distinct outcome together with the number of starting points that lead to it. All statistics are ergodic averages under the equilibrium concerned.

## 6.2. Simultaneous pricing: what is robust

Table 4 summarizes the base scenario. Prices behave as Propositions 2 and 3 predict: the expected price equals the reservation price whenever total capacity is below current demand, and it falls to about 0.8 once each host can serve the current regime on its own.

**Table 4.** Stationary averages in the base scenario.

| | Equilibrium 1 (capacity-heavy) | Equilibrium 2 (capacity-scarce) | Joint-profit / efficient benchmark |
|---|---|---|---|
| Average transaction price | 1.13 | 1.25 | 1.50 |
| Industry profit per period | 12.91 | 17.15 | 23.79 |
| Consumer surplus per period | 9.48 | 6.25 | 0.00 |
| Total surplus per period | 22.38 | 23.40 | 23.79 (planner: 24.41) |
| Mean installed capacity | 59.8 | 45.0 | 45.0 |
| Mean replicas (A / B) | 2.0 / 2.0 | 2.0 / 1.0 | 2.0 / 1.0 |

*Note.* Consumer surplus is (*p̄* − *p*)*q* summed over hosts. The planner values a served request at *p̄* − *c* and allocates requests directly, so it incurs no rejection cost. Host A holds more replicas than host B in the benchmark because its expansion cost is lower. Of the 21 starting points, 16 lead to the capacity-heavy equilibrium and 5 to the capacity-scarce one.

Three results hold in every scenario in Table 5.

*Scarcity pricing.* The condition of Proposition 2 holds in every state we checked, in every scenario, and the reservation price is the modal price in all of them.

*No underinvestment.* Equilibrium capacity under price competition never falls below the efficient level. Price competition passes surplus to customers (6.25 to 9.48 per period in the base case, against zero under the benchmark) without leaving the market short of capacity.

*Profit dissipation.* Industry profit under price competition ranges from 44% to 75% of the joint-profit level.

**Table 5.** Equilibrium outcomes across scenarios, simultaneous pricing.

| Scenario | Outcomes (starts reaching each) | Avg. price | Mean capacity | Efficient capacity | Consumer surplus | Profit, % of joint |
|---|---|---|---|---|---|---|
| Base | 2 (5, 16) | 1.13–1.25 | 45.0–59.8 | 45.0 | 6.25–9.48 | 54–72 |
| β = 0.98 | 2 (5, 16) | 1.12–1.25 | 45.0–59.9 | 45.0 | 6.25–9.51 | 54–72 |
| β = 0.9 | 2 (6, 15) | 1.15–1.25 | 45.0–57.2 | 45.0 | 6.25–8.91 | 57–72 |
| *FC* equal (13.5, 13.5) | 2 (7, 14) | 1.13–1.25 | 45.0–59.9 | 45.0 | 6.25–9.50 | 54–72 |
| *FC* × 0.5 | 3 (1, 2, 12)^a^ | 1.17–1.25 | 45.5–53.9 | 45.0 | 6.39–8.25 | 60–71 |
| *FC* × 2 | 2 (5, 11)^a^ | 1.22–1.25 | 45.0–49.0 | 45.0 | 6.25–7.11 | 67–72 |
| Price grid: 8 points | 1 (21) | 1.22 | 45.0 | 45.0 | 7.14 | 68 |
| Price grid: 16 points | 1 (21) | 1.20 | 45.0 | 45.0 | 7.53 | 66 |
| Price grid: 8 points, floor 0.465 | 1 (21) | 1.22 | 45.0 | 45.0 | 7.16 | 68 |
| *c* = 0.1 | 1 (21) | 1.20 | 45.0 | 45.0 | 7.59 | 72 |
| *c* = 0.2 | 2 (5, 16) | 1.08–1.22 | 45.0–59.9 | 45.0 | 7.03–10.65 | 54–72 |
| *c* = 0.4 | 1 (21) | 1.30 | 45.0 | 45.0 | 5.08 | 74 |
| ρ = 0.5 | 1 (17)^a^ | 1.14 | 60.0 | 45.0 | 9.20 | 56 |
| ρ = 2 | 4 (4, 2, 5, 10) | 1.21–1.26 | 45.0–49.6 | 45.0 | 6.03–7.47 | 64–73 |
| ρ = 4 | 1 (21) | 1.10 | 55.6 | 45.0 | 10.00 | 44 |
| ψ = 0 | 1 (20)^a^ | 1.26 | 45.0 | 45.0 | 6.21 | 75 |
| ψ = 0.6 | 2 (3, 16)^a^ | 1.13–1.25 | 45.0–60.0 | 45.0 | 6.27–9.46 | 56–70 |

*Note.* Each scenario is solved from 21 starting points. Distinct outcomes are equilibria whose mean capacity differs by at least one request-unit; the numbers in parentheses are the starting points that reach each, in order of increasing capacity. Ranges are over the distinct outcomes. ^a^ Some runs did not converge within 12,000 iterations or five minutes (*FC* × 0.5: 6; *FC* × 2: 5; ρ = 0.5: 4; ψ = 0: 1; ψ = 0.6: 2). The efficient capacity is the planner's, computed without payoff shocks. Code: `run_starts.py`; results: `results_starts.json`.

## 6.3. Simultaneous pricing: what is not robust

One feature of the base scenario does not survive changes to the setting, and we draw no policy conclusions from it. This is the capacity-heavy equilibrium, which turns out to be an artefact of the coarse price grid. It disappears when the grid is refined to eight or sixteen points, when the price floor is set at the observed ratio of 0.31 of the ceiling, when marginal cost is very low or very high, and when the rejection cost is zero. The effect of the grid is what Proposition 3 would lead one to expect: when both hosts have ample capacity, the margin that makes an extra replica worthwhile exists only because the price steps are coarse. The multiplicity of equilibria, and with it any ranking of equilibria by consumer or total surplus, is therefore a product of discretization. On the finer grids, all 21 starting points lead to exactly the efficient capacity. This does not mean that the capacity-heavy equilibrium is rare on the coarse grid. It is reached from most starting points in the base scenario and is the only outcome we find at ρ = 0.5, which is precisely why we do not rest any conclusion on its absence.

## 6.4. Committed pricing and the role of the rejection cost

We now let the hosts move in turn. In each period one host, the mover, chooses its price and capacity, and its price remains in force until its next move two periods later; the state that the mover observes therefore includes the rival's committed price (Appendix B.4 gives the value functions). Because value iteration converges only when payoff noise is moderate, we report results for ρ = 2 on an eight-point grid and compare them with simultaneous pricing at the same ρ and on the same grid.

*Prices at fixed capacities.* With capacities held fixed, committed pricing yields a higher average price than simultaneous pricing for every capacity pair we solve (Table 6). The gap is small when capacity is scarce (1.41 against 1.35 with one replica each at ρ = 1) and largest when it is ample (0.95 against 0.54 with three replicas each at ρ = 0.1). For every capacity pair, customers do better under simultaneous pricing and hosts do better under committed pricing.

**Table 6.** Committed (alternating) versus simultaneous pricing at fixed capacities.

| Replicas (*m~A~*, *m~B~*) | ρ | Avg. price: committed | Avg. price: simult. | Profit: committed | Profit: simult. | Cons. surplus: committed | Cons. surplus: simult. |
|---|---|---|---|---|---|---|---|
| (1, 1) | 1.0 | 1.41 | 1.35 | 18.02 | 16.77 | 1.87 | 3.16 |
| (2, 2) | 1.0 | 1.27 | 0.92 | 16.23 | 6.90 | 5.83 | 14.73 |
| (3, 3) | 1.0 | 0.95 | 0.53 | 4.56 | −6.05 | 13.86 | 24.46 |
| (1, 3) | 1.0 | 1.29 | 1.13 | 15.33 | 11.42 | 5.36 | 9.29 |
| (1, 1) | 0.1 | 1.41 | 1.32 | 17.91 | 16.43 | 1.97 | 3.77 |
| (3, 3) | 0.1 | 0.95 | 0.54 | 4.36 | −6.01 | 14.05 | 24.42 |
| (1, 3) | 0.1 | 1.30 | 1.12 | 15.34 | 10.95 | 5.18 | 9.75 |

*Note.* Averages are over the ergodic distribution of the demand regime and prices. Profit is net of holding costs (2 per replica). The case (2, 2) did not converge below ρ ≈ 0.32 and is shown at ρ = 1 only. Appendix B.5 describes the solution method. At ρ = 0.1, equilibrium price paths show undercutting cycles in some cases; these depend on the demand process and are not a robust feature of the model.

*Capacity.* Once hosts also choose capacity, committed pricing produces more capacity than any simultaneous-pricing equilibrium in 9 of the 10 scenarios in which the committed-pricing runs converge (Table 7). The exception is ψ = 0. There the two protocols yield the same capacity (45.0 against 44.9–45.0), even though committed pricing still raises industry profit (18.9 against 16.8). At ψ = 0.6 both protocols overbuild and differ only slightly (59.8 against 59.2). In our settings, then, the capacity effect requires a rejection cost, whereas the price effect does not.

**Table 7.** Joint capacity and pricing: committed versus simultaneous pricing (ρ = 2, eight-point grid unless varied).

| Scenario | Capacity: committed | Capacity: simult. | Profit: committed | Profit: simult. | Cons. surplus: committed | Cons. surplus: simult. |
|---|---|---|---|---|---|---|
| Base | 58.0 | 45.0–45.7 | 14.0 | 15.6–16.1 | 7.8 | 7.1–7.4 |
| ψ = 0 | 45.0 | 44.9–45.0 | 18.9 | 16.8 | 5.5 | 7.6 |
| ψ = 0.6 | 59.8 | 59.2 | 13.7 | 8.9 | 7.9 | 12.6 |
| ρ = 3 | 55.9 | 53.7 | 13.4 | 10.4 | 8.2 | 11.0 |
| *c* = 0.4 | 57.3 | 45.0–45.8 | 12.2 | 13.6–14.1 | 7.2 | 6.5–6.9 |
| *FC* × 0.5 | 56.3 | 49.7–50.0 | 14.4 | 12.4–12.5 | 7.3 | 9.4–9.6 |
| *FC* × 2 | 58.5 | 45.0 | 14.0 | 16.1 | 8.0 | 7.1 |
| Price grid: 16 points | 58.7 | 45.0–47.5 | 14.2 | 13.8–15.5 | 7.4 | 7.5–8.7 |
| β = 0.9 | 56.0 | 45.0–45.5 | 14.4 | 15.7–16.0 | 7.4 | 7.1–7.4 |
| β = 0.98 | 59.0 | 45.0–45.8 | 13.8 | 15.5–16.1 | 8.0 | 7.1–7.5 |

*Note.* Ranges are over three starting points per protocol. Four scenarios in which no committed-pricing run converged within 30,000 iterations (ρ = 1.7, *c* = 0.1, *c* = 0.2, four-point grid) are omitted. At ψ = 0.6, one of the three simultaneous-pricing runs did not converge. Code: `table9.py`; results: `results_table9.json`.

Unlike the capacity-heavy equilibrium under simultaneous pricing, the capacity effect of commitment survives a finer grid (58.7 against 45.0–47.5 with sixteen points). It is not an artefact of discretization, although it does depend on ψ.

*Timing of capacity decisions.* The alternating protocol changes two things at once: prices are committed, and each host can adjust its capacity only every second period. To disentangle the two, we solve two further designs with simultaneous pricing in every period, in which capacity is adjusted either in alternation (C1) or by both hosts every second period (C1s). Without commitment, staggering or synchronizing capacity decisions keeps mean capacity within 0.4 request-units of the efficient level in four of the five scenarios. The exception is ρ = 3, where several equilibria coexist and capacity ranges from 46.0 to 53.9, compared with 53.7 in the baseline. Adding price commitment to staggered capacity decisions raises capacity to between 55.9 and 58.5 in all five scenarios, which is 10.9 to 13.5 request-units more than in the staggered design without commitment (2.0 more at ρ = 3; Appendix B, Table B.1). The capacity effect, in other words, comes from price commitment and not from the slower pace of investment.

*How the capacity effect depends on the rejection cost.* Table 8 reports mean capacity under simultaneous (C0) and committed (C2) pricing for seven values of ψ and two specifications of the rejection cost. The first is the baseline of Eq. (4), which charges the cost on every directed request that a host cannot serve. The second, which we call the unserved-only rule, charges ψ max(0, *d~i~* − *K~i~* − max(0, *K~j~* − *d~j~*)), so that only requests neither host serves are penalized. Each cell is solved at ρ = 2 on both the eight- and the sixteen-point grid, from five starting points for C0 and three for C2.

**Table 8.** Mean installed capacity by rejection cost ψ, penalty specification, and pricing protocol (eight-point / sixteen-point grid).

| ψ | Baseline: simultaneous | Baseline: committed | Unserved-only: simultaneous | Unserved-only: committed |
|---|---|---|---|---|
| 0 | 44.9–45.0 / 44.9–45.0 | 45.0 / 45.0 | 44.9–45.0 / 44.9–45.0 | 45.0 / 45.0 |
| 0.05 | 44.9–45.0 / 44.9–45.0 | 45.0 / 45.0 | 44.9–45.0 / 44.9–45.0 | 45.0 / 45.0 |
| 0.1 | 45.0 / 45.0 | n.c. / n.c. | 44.9–45.0 / 44.9–45.0 | 45.0 / 45.0 |
| 0.2 | 45.0–45.1 / 45.0–45.3 | 56.5 / n.c. | 45.0 / 45.0 | 45.0 / 45.0 |
| 0.3 (base) | 45.0–45.7 / 45.0–47.5 | 58.0 / 58.7 | 45.0 / 45.0 | 45.0 / 45.0 |
| 0.45 | 45.3–54.3 / 58.2–60.9 | 59.4 / 59.2–59.7 | 45.0 / 45.0 | 45.0 / 45.0 |
| 0.6 | 59.2 / 59.6 | 59.8 / 59.8–59.9 | 45.0 / 45.0 | 45.0 / 45.0 |

*Note.* ρ = 2. Ranges are over converged starting points (five for simultaneous, three for committed pricing). n.c.: no starting point converged within 30,000 iterations; for ψ = 0.05 under the baseline, one of three committed runs converged on each grid. Capacity is in request-units (15 per replica); the efficient capacity is 45.0. Results at ψ = 0.3 reproduce Table 7. Code: `run_psi.py`; results: `results_psi.json`.

Three conclusions emerge from Table 8.

First, when only requests that no host serves are penalized, capacity is at the efficient level under both protocols, for every value of ψ and on both grids. Commitment still affects prices: it raises the average price from about 1.2 to 1.3 and industry profit from 16.8 to 18.9 per period on the eight-point grid (from 16.2 to 18.9 on the sixteen-point grid), and it lowers consumer surplus from 7.6 to 5.5 (from 8.2 to 5.5). Total surplus is 24.4 under both protocols, the same as the planner's. In this case commitment is a pure transfer from customers to hosts.

Second, under the baseline rule capacity rises above the efficient level once ψ is large enough, and commitment lowers the threshold at which this happens. With simultaneous pricing, capacity remains within 2.5 request-units of the efficient level up to ψ = 0.3 and jumps to between 54 and 61 for ψ ≥ 0.45. With committed pricing, it already reaches 56.5 at ψ = 0.2 on the eight-point grid. Commitment therefore raises capacity over a range of intermediate rejection costs that includes the base value; at high rejection costs both protocols overbuild, and at low ones neither does. For ψ between 0.05 and 0.2, committed-pricing runs often fail to converge, which is consistent with a switch between a low-capacity and a high-capacity equilibrium in that range.

Third, the extra capacity is wasteful. At ψ = 0.3 on the eight-point grid, total surplus is 21.8 under committed pricing, against 23.0–23.2 under simultaneous pricing and 24.4 at the efficient level, and industry profit is lower under commitment as well (14.0 against 15.6–16.1). Each host builds replicas to protect its own margin, but taken together the replicas serve no additional demand.

These results follow the logic set out in Section 5.3. A host that undercuts a committed rival price attracts all requests for as long as both prices remain in force. Under the baseline rule, if its capacity cannot handle them, it pays the rejection cost on the excess even though the rival serves it, so an extra replica protects the margin it earns from undercutting. Under simultaneous pricing the rival responds to the same undercut immediately, there is less margin to protect, and only a higher rejection cost makes the extra replica worthwhile. Under the unserved-only rule the rival absorbs the excess at no cost to the host that undercut, and in the base case an extra replica has no protective value under either protocol.

*Robustness to capacity per replica and the scale of demand.* Table B.2 repeats the comparison at ψ = 0.3 for κ ∈ {12, 15, 18} requests per replica and for demand scaled by 0.8, 1.0, and 1.2, nine settings in all, and its results qualify the base case. Committed pricing under the unserved-only rule keeps capacity within 5 request-units, less than half a replica, of the efficient level in all eight settings in which its runs converge. Committed pricing under the baseline rule exceeds the efficient level by more than half a replica in two settings (the base case, and κ = 12 with demand scaled by 0.8) and stays close to it in the other six. Simultaneous pricing also overbuilds in two settings, by as much as 14.5 request-units, and does so under both rejection rules. The overbuilding that commitment induces under the baseline rule is thus a possibility rather than a general property. It arises only when a single extra replica is large enough to protect a margin and yet small enough to be worth holding, and it disappears when replicas are large relative to demand. The statement that survives in every setting we examine is a weaker one: committed pricing combined with the unserved-only rule does not lead to material excess capacity.

# 7. Policy implications

Because the model is stylized, its implications are conditional, and we try to be explicit about how far each one goes. We group them below by the party that would act on them, and for each we indicate the strength of support using three labels. An implication is *robust* if it follows from an analytical result or holds in every scenario we solve, *conditional* if it holds only under a stated rejection rule or range of parameters, and *suggestive* if it is consistent with the model but has not been tested in it. Table 9 summarizes.

**Table 9.** Policy implications by addressee and strength of support.

| Addressee | Recommendation | Support | Basis |
|---|---|---|---|
| Competition authorities | Combine switching remedies with measures that expand aggregate capacity relative to peak demand | Robust | Proposition 2; all scenarios (Table 5) |
| Competition authorities | Do not soften price competition between hosts to protect investment | Robust | Capacity never below the efficient level (Table 5) |
| Competition authorities | Include routers' ranking and fallback rules in the scrutiny of digital intermediaries | Conditional | Table 8, baseline rule |
| Competition authorities | Be cautious about mandatory disclosure of capacity and utilization | Suggestive | Multiplicity on coarse grids only (Section 6.3) |
| Routers and platforms | Penalize capacity errors only when the request ultimately fails, not when fallback serves it | Conditional | Table 8; Table B.2: near-efficient capacity under committed pricing in all settings, overbuilding under the per-error rule in two of eight |
| Routers and platforms | Make price changes easy to post and quick to display | Robust | Customers gain at every capacity pair (Table 6) and under both rules (Table 8) |
| Hosts | Treat spare capacity under per-error demotion as a defensive investment that can lower industry profit | Conditional | Table 8; Table 7, base scenario; Table B.2 |

*Note.* Robust: follows from an analytical result or holds in every scenario solved. Conditional: holds under the stated rejection rule or parameter range. Suggestive: consistent with the model but not tested in it. All magnitudes come from illustrative parameters.

## 7.1. Competition authorities

*Pair switching remedies with measures on aggregate capacity.* Switching remedies, such as the removal of switching charges under the EU Data Act and the measures considered by the CMA (2025), make it cheaper to move demand between providers. Our model represents the frictionless extreme, in which rejected requests move to the rival at no cost. Even so, when aggregate capacity falls short of demand, the reservation price dominates every lower price (Proposition 2), and switching does nothing to bring prices down, because there is no idle capacity to switch to. It is only when capacity is ample that switching pushes prices towards the grid bound of Proposition 3. Authorities should therefore not expect portability rules to lower prices for AI inference when capacity is scarce, and they should treat measures that expand aggregate capacity relative to peak demand, such as access to GPUs, power, and data-centre sites, as complements to switching remedies rather than substitutes for them. *Support: robust.* The result is analytical and holds in every state and scenario we solve. It concerns the frictionless benchmark, however, and evaluating a specific rule would require a model with switching costs.

*Do not soften price competition to protect investment.* A familiar concern about intense price competition in infrastructure markets is that it erodes the margins needed to finance investment. This does not happen in our model. Equilibrium capacity under price competition never falls below the efficient level, and on the finer price grids it equals it, even though industry profit falls well below the joint-profit level. On investment grounds, then, authorities have no reason to accept arrangements that soften price competition between hosts. *Support: robust* across the scenarios in Table 5, although the parameters are illustrative and the model does not allow for entry.

*Bring routers' rules into the scrutiny of digital intermediaries.* Routers increasingly sit between developers and hosts, and they set their ranking and fallback rules privately, with reliability in mind. In the model these rules determine the rejection cost and hence whether committed prices lead to wasteful capacity (Section 6.4). Authorities that already review ranking practices on other digital platforms should look at routers' rules in the same way, asking in particular whether hosts are penalized for capacity errors that fallback absorbs. *Support: conditional.* The effect appears under the baseline rule at intermediate rejection costs and, across alternative values of capacity per replica and demand, in two of eight settings (Table B.2). The model does not say how large the penalty should be, and it treats the router as a rule rather than as a strategic player.

*Be cautious about mandatory capacity disclosure.* On a coarse price grid the model has multiple equilibria under simultaneous pricing, and public information about rivals' capacity and utilization could act as a coordination device, possibly on scarce capacity. Because this multiplicity disappears on finer grids (Section 6.3), we offer the point only as a caution. *Support: suggestive.*

## 7.2. Routers and platforms

*Penalize failures, not absorbed rejections.* What matters most in the design of a router's rules is not how severe the penalty for capacity errors is but whether it applies to requests that fallback ends up serving. A router that demotes a host for every capacity error, even when another host serves the request at once, as OpenRouter's documented rule does (Section 2.3), can lead hosts to overbuild; committed prices make this happen at a lower penalty, and at the base parameters the overbuilding costs about 11% of total surplus. A router that penalizes only failures that reach the customer, for instance by measuring errors after fallback rather than host by host, keeps capacity at the efficient level in the base case under both pricing protocols and every penalty we consider. Routers that care about reliability can still reward hosts with low error rates; the point is to avoid penalizing rejections that the network absorbs anyway. *Support: conditional.* In the base case the result holds for every value of ψ and on both grids (Table 8). Across alternative values of capacity per replica and demand (Table B.2), the failure-based rule keeps capacity close to the efficient level under committed pricing in every setting, but the overbuilding it would prevent arises in only two of the eight. The size of the gain from changing the rule is therefore uncertain, whereas the rule itself carries no capacity cost in any setting we examine. All results are solved at moderate payoff noise, and the 11% figure depends on illustrative parameters.

*Make repricing easy and visible.* Features that let hosts change prices more often, or that display price changes sooner, shorten the period over which prices are committed. In the model, customers gain from this at every capacity pair (Table 6) and, in the base case, under both rejection rules (Table 8). Under the unserved-only rule, more frequent repricing returns about 2 units of surplus per period to customers (consumer surplus rises from 5.5 to 7.6 on the eight-point grid) with no loss of capacity or total surplus. Under the baseline rule, it also removes the excess capacity induced by commitment and raises total surplus from 21.8 to 23.0–23.2. *Support: robust* in the sense that the direction holds in every case we solve with fixed capacities and in the base case with endogenous capacity; the magnitudes are illustrative.

## 7.3. Hosts

*Recognize spare capacity under per-error demotion as a defensive investment.* When routers demote hosts for every capacity error, each host has an incentive to hold spare capacity to protect its margin when it undercuts a committed rival. In the base scenario this adds about one replica but lowers industry profit (14.0 against 15.6–16.1 under simultaneous pricing; Table 7), because the additional replicas serve no additional demand. Hosts as a group therefore have an interest in rejection rules that penalize only failures reaching the customer, and individual hosts in capacity plans that take into account how the router treats overflow. *Support: conditional* on the baseline rule, on intermediate rejection costs, and on replicas being small enough relative to demand for one extra replica to be worth holding (Table B.2).

# 8. Limitations and extensions

The analysis has several limitations. Demand is inelastic up to a reservation price and the service is homogeneous, so the model cannot account for the persistent dispersion of prices among hosts serving the same model; allowing for differentiation by latency, reliability, quantization, and data residency is the most important extension. We study two hosts with symmetric information and no entry, even though entry has been important in this market and many model families are served by more than two hosts. Public data cannot tell us whether two hosts carry most of the traffic for a given model, because routers publish each host's price, latency, throughput, and recent uptime but not its share of traffic (OpenRouter, 2026c). On 30 November 2026, OpenRouter listed seven hosts for Llama 3.3 70B, whereas the LiteLLM record lists 26 (Table 2). The duopoly is therefore a modelling simplification rather than a measured feature of the market. Marginal cost is held constant, although the cost per token has fallen quickly with new hardware and smaller models, and capacity does not depreciate. The rejection cost is a reduced form for routers' demotion rules; a model in which routing priority is a state variable would allow its size to be derived rather than assumed. The analytical results on committed pricing hold in a two-price benchmark whose conditions are not met in the numerical settings, and the version of the model with committed pricing, including the analysis of the rejection cost in Table 8 and the robustness checks in Table B.2, is solved only at moderate payoff noise (ρ = 2) and from a small number of starting points. More generally, because equilibria are found by iteration from a finite set of starting points, we can neither rule out other equilibria nor confirm uniqueness. Finally, the parameters are illustrative, and the price data pin down only the ratio between the lowest and the highest grid price.

Three extensions seem to us particularly valuable. The first is an estimated version of the model using panel data on host prices, capacity, and utilization (Aguirregabiria & Mira, 2007; Bajari et al., 2007); Proposition 1 would be useful here, because it allows the pricing stage to be taken to the data separately. The second is a model with differentiated hosts and switching costs, which could be used to evaluate specific portability rules. The third is a model of router governance in which the router itself chooses ψ.

# 9. Conclusion

This paper has studied price competition and capacity investment among hosts that serve open-weight AI models, in a market where capacity arrives with a lag and at a sunk cost and routers move requests between hosts. Three conclusions hold across the settings we solve. Frictionless switching does not restrain prices when aggregate capacity is short of demand. Price competition does not lead to underinvestment relative to the efficient level. And committing to prices between revisions shifts surplus from customers to hosts; in the base case it also leads to wasteful capacity, but only when hosts are penalized for rejected requests that a rival serves, and whether it does so depends on how large replicas are relative to demand. For policy, the results suggest that switching remedies work best alongside measures that affect aggregate capacity, that more frequent repricing benefits customers, and that routers' rules on capacity errors can influence investment in ways that have so far received little attention. These conclusions rest on a stylized model, and our comparison with the data is qualitative.

# Data availability {.unnumbered}

The code, parameter files, and result files that reproduce all tables and figures are available at [[REPOSITORY: deposit an anonymized copy for review (e.g., an anonymous OSF or Zenodo link), and the permanent DOI after acceptance]]. The price panel is constructed from the public git history of the LiteLLM price file (BerriAI, 2026).

# Declaration of generative AI and AI-assisted technologies in the manuscript preparation process {.unnumbered}

During the preparation of this work the author used Claude (Anthropic) to restructure the manuscript for this journal, re-implement the numerical solvers from the model description, re-run the numerical analyses reported in Tables 4–8, B.1, and B.2, compile the descriptive statistics in Table 2, and edit the language. After using this tool, the author reviewed and edited the content as needed and takes full responsibility for the content of the published article. [[AUTHOR: confirm or edit this statement so that it describes your actual use.]]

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

*Proof of Proposition C.1.* Write *V* for a host's value and use the one-shot deviation principle, which applies because the game is a discounted Markov game with a finite state space. A host earns 2*l* if it undercuts a rival at *H* (it serves all demand at *L*), *l* when both post *L*, *h* when both post *H*, and zero when it is the dearer host. Let the mover face a rival at price *p~r~*.

(a) Always-*L*. After the first move both hosts are at *L* and each earns *l*, so the value at any state with the rival at *L* is *l*/(1 − β). A deviation to *H* against a rival at *L* yields zero in the move period, and zero again in the next period because the rival keeps *L*, after which the mover returns to *L*: its value is β²*l*/(1 − β) < *l*/(1 − β). Against a rival at *H* (a transient state), complying yields 2*l* + β*l*/(1 − β); deviating to *H* yields *h* + 0 + β²*l*/(1 − β), and the difference is 2*l* + β*l* − *h* > 0 because *h* < 2*l*.

(b) Matching. Prices stay at (*H*, *H*) forever and the value is *h*/(1 − β). Against a rival at *H*, deviating to *L* gives 2*l* now and then (*L*, *L*) forever, since the rival matches: 2*l* + β*l*/(1 − β). Complying is weakly better if and only if *h* ≥ *l*(2 − β), that is, β ≥ 2 − *r*. Against a rival at *L* (off the path), complying gives *l*/(1 − β), whereas raising the price to *H* gives zero now and then, because the rival matches, (*H*, *H*) forever: β*h*/(1 − β). Complying is weakly better if and only if *l* ≥ β*h*, that is, β ≤ 1/*r*. The two conditions together are equivalent to *r* ∈ [2 − β, 1/β], an interval of width 1/β − 2 + β = (1 − β)²/β.

(c) Always-*H*: deviating to *L* against a rival at *H* gives 2*l* in the move period and again in the next period, because the rival keeps *H*, after which the mover returns to *H*: 2*l*(1 + β) + β²*h*/(1 − β), against *h*/(1 − β); the difference is (2*l* − *h*)(1 + β) > 0. Anti-matching (*H* against *L*, *L* against *H*): from a rival at *L* the mover posts *H*, the rival (facing *H*) posts *L*, and the mover (facing *L*) posts *H* again, so the mover earns zero forever; deviating to *L* earns at least *l* in the move period, a strict gain. □

*Proof of Proposition C.2.* Payoffs. For (scarce, scarce), total capacity equals *D*, so each host sells *D*/2 whatever the prices (the argument of Proposition 2) and *H* is dominant under either protocol; each earns *h*. Consider (ample, scarce), with *A* scarce and *B* ample, and the flows (*A*, *B*): at (*L*, *L*), (*l*, *l*); at (*L*, *H*), (*l*, *h*), since *A* sells its capacity *D*/2 and the residual *D*/2 goes to *B* at *H*; at (*H*, *L*), (0, 2*l*); at (*H*, *H*), (*h*, *h*). In the simultaneous game, *A* is indifferent when *B* plays *H* with probability *l*/*h*, and *B* is indifferent when *A* plays *H* with probability *r* − 1 < 1; the equilibrium is mixed, *A* earns *l* and *B* earns *h*. Profile E1 (*A* always *L*; *B* plays *H* against *L* and *L* against *H*) puts the outcome at (*L*, *H*) forever, with flows (*l*, *h*).

The deviation checks are as follows. For *A*, against *B* at *H*, deviating to *H* gives *h* + β²*l*/(1 − β) (because *B* then undercuts, so *A* earns zero in the next period) against *l*/(1 − β), which is worse for the deviator if and only if *l*(1 + β) ≥ *h*, that is, β ≥ *r* − 1; against *B* at *L*, deviating to *H* gives β²*l*/(1 − β) < *l*/(1 − β). For *B*, against *A* at *L*, deviating to *L* gives *l* + β(*l* + β*h*/(1 − β)) < *h*/(1 − β), since *l* < *h*; against *A* at *H* (off the path), complying (undercutting) gives 2*l* + β*l* + β²*h*/(1 − β) and deviating to *H* gives *h*/(1 − β); complying is weakly better if and only if *l*(2 + β) ≥ *h*(1 + β), that is, β ≤ (2 − *r*)/(*r* − 1). So E1 is an equilibrium if and only if *r* − 1 ≤ β ≤ (2 − *r*)/(*r* − 1).

(a) With simultaneous pricing, the payoff matrix of Table C.1 gives scarce capacity a higher payoff against either rival action (*h* > *h* − φ and *l* > *l* − φ), so scarce capacity is strictly dominant. (b) For the alternating-pricing column, the return to choosing ample over scarce capacity is −φ against a scarce rival and *h* − *l* − φ against an ample rival. Hence (scarce, scarce) is an equilibrium, (ample, ample) is an equilibrium if and only if φ ≤ *h* − *l*, and in a mixed pair the ample host would switch to scarce (gaining φ), so mixed pairs are not equilibria. (c) At any pricing outcome with constant prices, total per-period profit is at most 2*h* (it equals 2*h* at (*H*, *H*) and at most 2*l* < 2*h* elsewhere), so one host earns at most *h* − φ net of holding cost in (ample, ample). Deviating to scarce capacity and posting *L* guarantees *l* each period against any rival price (a scarce host at *L* sells *D*/2 whether it ties or undercuts), and the pricing outcome after the deviation has constant prices in the subgames we consider, so the deviation is profitable whenever *h* − φ < *l*.

Nonemptiness of the interval for β. The four inequalities that must hold are 2 − *r* ≤ 1/*r*, which is (*r* − 1)² ≥ 0; 2 − *r* ≤ (2 − *r*)/(*r* − 1), which is *r* ≤ 2; *r* − 1 ≤ 1/*r*; and *r* − 1 ≤ (2 − *r*)/(*r* − 1). The last two are both equivalent to *r*² − *r* − 1 ≤ 0, that is, *r* ≤ (1 + √5)/2. □

*Remark (cycles with asymmetric capacities).* With one scarce host *A* and one ample host *B*, the profile in which *A* matches the rival's price and *B* plays the opposite price traces the four-move cycle (*H*, *L*), (*L*, *L*), (*L*, *H*), (*H*, *H*) (prices of *A* and *B*), with flows (0, 2*l*), (*l*, *l*), (*l*, *h*), (*h*, *h*). Writing *V~k~* = *f~k~* + β*V*~*k*+1~ around the cycle and checking the four one-shot deviations gives four inequalities in (*r*, β). We solved them numerically, and they agree with an enumeration of all pure profiles at every point of a grid of 197 values of β and five values of *r*. The cycle is an equilibrium for small β and not on the interval of Proposition C.2.

# Appendix B. Computation {.unnumbered}

*B.1. Simultaneous pricing.* (i) For each of the 75 states, the 4 × 4 logit pricing game is solved by damped best-response iteration (damping 0.1, tolerance 10^−12^). (ii) Value functions start at zero with uniform capacity strategies, or at the random draws described in B.3. In each outer iteration the 3 × 3 capacity game in every state is formed from the current continuation values and solved by damped iteration (damping 0.3, tolerance 10^−10^), starting from the previous iteration's capacity strategies. The value functions are then updated with step 0.3, adding the inclusive value of the pricing stage, as in Eq. (A.3). (iii) Iteration stops when the largest change in any value is below 10^−4^. Ergodic averages are computed from the stationary distribution of the Markov chain induced by the final strategies. Warm-starting the capacity game from the previous iteration's strategies is necessary for convergence: restarting it from uniform strategies in every iteration makes the value iteration oscillate between equilibria of the stage capacity game.

*B.2. Verification.* In the base scenario, the solver gives an average transaction price of 1.12607, industry profit of 12.9059, consumer surplus of 9.47719, and mean capacity of 59.77984 from the uniform start. A solver that solves the full 12 × 12 game in each state without using Proposition 1 gives the same values to five decimals.

*B.3. Starting points.* Start 0 uses uniform capacity strategies and zero values. Random starts draw each state's capacity strategies from a Dirichlet(1, 1, 1) distribution and initial values uniformly from [0, 150]; the draws are seeded and reproducible. Table 5 uses 21 starts per scenario (start 0 and 20 random starts), and each run is stopped after 12,000 iterations or five minutes; Table 8 uses five starts for simultaneous and three for committed pricing (zero values and two draws of initial values from [0, 150]).

*B.4. Committed (alternating-move) pricing.* The value functions *V~i~*^*s*^(*m~A~*, *m~B~*, λ, *p~r~*), for host *i* when host *s* is about to move, are four arrays with 600 entries each on the eight-point grid (2,400 unknowns). The mover *q* faces the rival's committed price *p~r~*, and its choice-specific value is

*v~q~*(*p*, *k* | *S*, *p~r~*) = Π~*q*~(*m*, *p*, *p~r~*) − *AC~q~*(*k*) + β Σ~λ′~ *P*~λ~(λ′ | λ) *V~q~*^*r*^(*m*′, λ′, *p*), (7)

where *V~i~*^*s*^ is host *i*'s value when host *s* is about to move and *m*′ reflects the mover's capacity action. The mover's logit choice over its 24 joint actions (price and capacity) follows from Eq. (B.1); the non-mover's value is the expectation of its flow profit and continuation value under the mover's choice probabilities. The system is solved by damped value iteration (step 0.5, tolerance 10^−9^, at most 30,000 iterations) at ρ = 2. For ρ ≤ 1 value iteration does not converge, which is why Section 6.4 reports moderate payoff noise. In the base scenario at ρ = 2 the solver gives mean capacity 57.97, average price 1.191, industry profit 13.99, and consumer surplus 7.82.

*B.5. Fixed capacities.* For Table 6, committed pricing at fixed capacities has 96 unknowns (four value arrays over three demand regimes and eight rival prices). It is solved by damped value iteration at ρ = 4 and then by Newton continuation in ρ (finite-difference Jacobian, backtracking line search, step bisection on failure) in steps of 0.1 down to ρ = 1 and 0.05 below; the case with two replicas each stalls at ρ ≈ 0.32. Simultaneous pricing at fixed capacities is a static logit equilibrium in each demand regime, solved by damped best-response iteration; where the iteration does not converge (the asymmetric pair (1, 3)), we track the principal branch by Newton continuation in ρ from ρ = 4 (McKelvey & Palfrey, 1995). Code: `fixed_cap.py`.

*B.6. Benchmarks.* The joint-profit and planner benchmarks are solved by value iteration on the deterministic problem (no payoff shocks), maximizing over price pairs state by state, since prices do not affect transitions. Ergodic averages start from zero replicas and medium demand.

*B.7. Conditions of Propositions C.1 and C.2.* For each price grid, marginal cost, and discount factor in Table C.2, all pairs of grid prices (*L*, *H*) with *L* > *c* are enumerated, *r* = (*H* − *c*)/(*L* − *c*) is computed, and the conditions of Propositions C.1(b) and C.2 are checked directly (code `check_prop_conditions.py`).

*B.8. Timing experiment.* Designs C1 and C1s use the simultaneous pricing stage of the baseline and a two-phase capacity game: in C1 host A may change capacity in phase 0 and host B in phase 1; in C1s both may change capacity in phase 0 and neither in phase 1. The non-adjusting host's value is its expected continuation under the adjusting host's logit choice. Table B.1 reports mean capacity under the four designs.

**Table B.1.** Mean installed capacity under four timing designs.

| Scenario | C0: simultaneous prices, capacity every period | C1: simultaneous prices, capacity staggered | C1s: simultaneous prices, capacity every second period | C2: committed prices, capacity staggered |
|---|---|---|---|---|
| Base (ρ = 2) | 45.0–45.7 | 45.0 | 45.0–45.3 | 58.0 |
| ρ = 3 | 53.7 | 46.1–53.9 | 46.0–53.9 | 55.9 |
| *c* = 0.4 | 45.0–45.8 | 45.1 | 45.0–45.3 | 57.3 |
| *FC* × 2 | 45.0 | 45.0 | 45.0 | 58.5 |
| β = 0.9 | 45.0–45.5 | 45.1 | 45.0–45.3 | 56.0 |

*Note.* Eight-point price grid, ρ = 2 unless varied. Capacity is in request-units (15 per replica). Ranges are over three starting points per design. Code: `timing.py` (C1, C1s) and `timing_c0c2.py` (C0, C2).

*B.9. Robustness to capacity per replica and demand.* For each combination of κ ∈ {12, 15, 18} and demand scale *s* ∈ {0.8, 1.0, 1.2} (demand regimes *s* × (10, 25, 45)), we solve simultaneous pricing from three starting points and committed pricing from two, at ψ = 0.3, ρ = 2, and on the eight-point grid, under both rejection rules, and compute the efficient capacity with the planner benchmark.

**Table B.2.** Mean installed capacity by capacity per replica and demand scale (ψ = 0.3, ρ = 2, eight-point grid).

| κ | Demand scale | Efficient | Baseline rule: simultaneous | Baseline rule: committed | Unserved-only: simultaneous | Unserved-only: committed |
|---|---|---|---|---|---|---|
| 12 | 0.8 | 36.0 | 36.0–36.4 | 43.2 | 35.9–36.0 | 36.0 |
| 12 | 1.0 | 48.0 | 47.9–49.4 | 47.9 | 47.4–47.9 | 47.4 |
| 12 | 1.2 | 48.0 | 50.8 | 48.0 | 51.0–60.0 | 51.0–52.8 |
| 15 | 0.8 | 30.0 | 43.4–44.5 | 32.6 | 37.4–38.4 | 31.2 |
| 15 | 1.0 | 45.0 | 45.0–45.7 | 58.0 | 45.0 | 45.0 |
| 15 | 1.2 | 60.0 | 59.5–60.1^a^ | 59.9 | 59.3–59.8 | n.c. |
| 18 | 0.8 | 36.0 | 36.0 | 36.0 | 36.0 | 36.0 |
| 18 | 1.0 | 54.0 | 53.6–53.9 | 53.9 | 53.1–53.8 | 53.5 |
| 18 | 1.2 | 54.0 | 54.2–54.9 | n.c. | 54.0 | 54.0 |

*Note.* Capacity is in request-units. Ranges are over converged starting points. n.c.: no run converged. ^a^ One of three runs did not converge. Code: `robustness.py`; results: `results_robustness.json`.

# Appendix C. A two-price benchmark for committed pricing {.unnumbered}

To isolate the mechanism behind committed pricing, we reduce the model to two prices *L* < *H*, with margins *m~L~* = *L* − *c* and *m~H~* = *H* − *c*, constant demand *D*, no rejection cost, and fixed capacities. Let *l* = *m~L~D*/2 and *h* = *m~H~D*/2 denote each host's per-period profit when both post *L* and when both post *H*, and let *r* = *h*/*l* = *m~H~*/*m~L~*, with 1 < *r* < 2 so that undercutting pays in the static game. The hosts take turns: in each period one host, the mover, sets a price that remains in force until its next move two periods later. Two Markov strategies are relevant: always-*L*, and matching, which copies the rival's committed price.

**Proposition C.1** (Commitment). Let both hosts have ample capacity (*K~i~* ≥ *D*) and 1 < *r* < 2. (a) Always-*L* is an MPE for every β. (b) Matching is an MPE if and only if 2 − *r* ≤ β ≤ 1/*r*, and each host then earns *h* per period. (c) Always-*H* and the profile that plays *H* against *L* and *L* against *H* are not equilibria, so no symmetric pure profile generates a price cycle.

The lower bound in part (b) is the usual patience condition. The upper bound is specific to Markov strategies. A very patient host facing a rival at *L* would rather restore *H*, because a matching rival follows one move later, and this makes matching not credible. Part (b) thus shows that committed prices can sustain the high price without explicit threats, but only within a narrow range: the condition is equivalent to *r* ∈ [2 − β, 1/β], an interval of width (1 − β)²/β.

Suppose now that each host chooses, once and for all, whether to be *scarce*, with capacity *D*/2, or *ample*, with capacity *D* at an extra holding cost of φ > 0 per period. Table C.1 gives the resulting per-period payoffs.

**Table C.1.** Per-period payoffs from capacity choices in the two-price benchmark (first entry: row host).

| Capacities | Simultaneous pricing | Alternating (committed) pricing |
|---|---|---|
| (scarce, scarce) | *h*, *h* | *h*, *h* |
| (ample, scarce) | *h* − φ, *l* | *h* − φ, *l* (profile E1) |
| (ample, ample) | *l* − φ, *l* − φ | *h* − φ, *h* − φ (matching) |

*Note.* 1 < *r* < 2. In the mixed pair, profile E1 has the scarce host always post *L* and the ample host post *H* against *L* and *L* against *H*. The alternating-pricing column requires max(2 − *r*, *r* − 1) ≤ β ≤ min(1/*r*, (2 − *r*)/(*r* − 1)).

**Proposition C.2** (Capacity as a strategic complement). Suppose 1 < *r* ≤ (1 + √5)/2 and max(2 − *r*, *r* − 1) ≤ β ≤ min(1/*r*, (2 − *r*)/(*r* − 1)). (a) With simultaneous pricing, scarce capacity is strictly dominant, and (scarce, scarce) is the unique equilibrium of the capacity game. (b) With alternating pricing, with matching played in (ample, ample) and E1 in the mixed pairs, (scarce, scarce) is an equilibrium, (ample, ample) is an equilibrium if and only if φ ≤ *h* − *l*, and the mixed pairs are not equilibria. (c) If φ > *h* − *l*, (ample, ample) is not an equilibrium outcome under any pricing continuation whose outcome settles on constant prices.

With simultaneous pricing, an ample host gains nothing against an ample rival, so both hosts remain scarce. With committed pricing, the margin preserved by matching is worth defending, so one host's expansion makes expansion more attractive for the other. Proposition C.2 shows that a high-capacity equilibrium can exist under committed pricing. It does not show that this equilibrium is selected, and it relies on the pricing subgames being played according to the profiles stated.

*What the benchmark does and does not establish.* The conditions of Propositions C.1(b) and C.2 are restrictive, so we check whether they hold in the numerical settings of Section 6. Table C.2 reports, for each grid and parameter combination, how many pairs of grid prices satisfy them.

**Table C.2.** Pairs of grid prices (*L*, *H*) with 1 < *r* < 2 that satisfy the conditions of Propositions C.1(b) and C.2.

| Price grid | *c* | β = 0.90 | β = 0.95 | β = 0.98 |
|---|---|---|---|---|
| 4 points (base) | 0.3 | 0 / 0 | 0 / 0 | 0 / 0 |
| 8 points | 0.3 | 0 / 0 | 0 / 0 | 0 / 0 |
| 16 points | 0.3 | 1 / 1 | 0 / 0 | 0 / 0 |
| 8 points, floor 0.465 | 0.3 | 0 / 0 | 0 / 0 | 0 / 0 |
| 8 points | 0.1, 0.2, 0.4 | 0 / 0 | 0 / 0 | 0 / 0 |

*Note.* Entries are the number of pairs satisfying Proposition C.1(b) / Proposition C.2. The grids span 0.4 to 1.5 in equal steps unless stated. The single pair on the 16-point grid is (0.987, 1.060). The conditions require *r* ∈ [2 − β, 1/β], whose width is 0.011 at β = 0.90, 0.0026 at β = 0.95, and 0.0004 at β = 0.98.

The conditions fail in every numerical setting except one, which we do not solve. Propositions C.1 and C.2 therefore do not establish the numerical results in Section 6. What they do is isolate a channel: committed prices preserve a margin, and that margin makes additional capacity worth defending. We then examine this channel numerically. As Section 6.4 shows, in the numerical model it operates only when hosts are penalized for rejected requests that a rival serves.
