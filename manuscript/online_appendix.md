# Online Appendix C: Extensions of the Labeling Model

*Supplement to* "Good Enough and Cheap: The Economics of Generative AI Adoption in Creative Industries"

This appendix contains the extensions summarized in Section 4.8 of the main text. Equation, proposition, and lemma numbers not prefixed by C refer to the main text. The numerical checks reported here are reproduced by the scripts in the companion code (planA\_model).

## C.1 Heterogeneous Consumers and Partial Labels

The main model assumes that all consumers share the same premium and that the label reaches everyone. We relax both assumptions numerically. A fraction λ of consumers have premium π and the rest are indifferent to provenance, and a label reaches a fraction d ∈ \[0, 1\] of the former, so that d can be read as the prominence of the label. With two consumer groups the equilibrium no longer has a closed form, and we solve it numerically on a grid of 108 parameter configurations (π ∈ {0.3, 1, 2}, λ ∈ {0.2, 0.5, 0.8}, γ ∈ {0, 0.3, 0.6, 0.9}, and three values of F) and 21 values of d. In every configuration, human revenue increases with d; without congestion, consumer welfare decreases with d; and the platform's preferred label coverage never exceeds the coverage that maximizes consumer welfare. In three configurations the consumer-optimal coverage is interior, which suggests that a partial or less prominent label can sometimes outperform both extremes.

## C.2 Rational Expectations without Labels

In the main model, unlabeled consumers do not discount AI content. Suppose instead that they know the share φ = M~A~/N of AI tracks in the catalog and discount every unlabeled track by the expected loss πφ. This uniform discount scales the appeal of all tracks by the same factor and so leaves the free-entry logic intact. Human revenue without a label is still KF/A, so the ratio in Proposition 12 remains exactly e^π^. Numerically, across twelve combinations of π and γ, the label lowers consumer welfare whenever γ = 0, and its effect for small F has the sign predicted by the threshold γ\*. Our conclusions therefore do not rest on consumer naiveté.

## C.3 Alternative Instruments

Because a label affects human creators in the same way as a higher upload cost, it is natural to compare it with a per-upload fee, which raises the cost of AI entry from F to F + τ without changing what consumers know. A fee of τ = F(e^π^ − 1) delivers the same human revenue as a label, raises revenue for the platform that can be rebated or used for curation, and relieves congestion. Unlike a label, however, it does not let consumers avoid AI content they dislike. A full comparison of labels, fees, and curation is a natural direction for future work.

## C.4 Relaxing IIA: Nested Logit

The sharp form of Lemma 1 relies on the independence of irrelevant alternatives. A natural concern is that AI tracks are closer substitutes for one another than for human tracks, for instance because they share a recognizable sound. We therefore place human and AI tracks in separate nests with dissimilarity parameter λ ∈ (0, 1\], where λ = 1 recovers the logit model and smaller values mean that tracks within a nest are closer substitutes. Let K~λ~ = M~H~^λ^ H. The perceived inclusive value becomes I~L~ = N^−γ^(K~λ~ + M~A~^λ^ a~L~), each AI track still attracts the share F/ρ in equilibrium, and free entry gives

$$
M_A + \frac{M_A^{1-\lambda}\,\big(N^{\gamma} + K_\lambda\big)}{a_L} = \frac{\rho}{F}. \qquad (C1)
$$

Define the congestion relief from labeling as

$$
\Gamma \equiv (1 - \lambda)\ln\frac{M_{A,0}}{M_{A,1}} + \gamma \ln\frac{N_0}{N_1}. \qquad (C2)
$$

**Proposition 16 (Nested Logit).** (a) Consumer welfare satisfies W~0~ − W~1~ = π(1 − s~A,0~) − Γ, and the platform labels if and only if Γ > π. The platform-consumer wedge therefore remains exactly πs~A,0~. (b) Labeling raises human revenue, by the factor e^π^(M~A,1~/M~A,0~)^1−λ^, which lies between one and e^π^ and tends to e^π^ as F → 0. (c) If γ < λ, then for all sufficiently small F labeling raises consumer welfare if γ + (1 − λ) > γ\*(π) and lowers it if γ + (1 − λ) < γ\*(π).

Nesting therefore does not overturn the analysis; it adds to effective congestion. When AI tracks are close substitutes for one another, an additional AI track adds little variety, so deterring AI entry costs consumers less, exactly as when attention is congested. The threshold result of Proposition 14 holds with the effective congestion elasticity γ + (1 − λ) in place of γ. One implication is that the disclosure paradox of Proposition 13 is a property of the benchmark in which neither congestion nor within-nest similarity is present. With sufficiently strong nesting, labels can benefit consumers even without attention congestion. We verified the identities in Proposition 16 and the threshold in part (c) numerically in 1,068 parameter configurations.

## C.5 A Microfounded Model of Recommendation

The congestion term γ ln N is a reduced form. We now replace it with an explicit model of recommendation. Each consumer considers a slate of k tracks rather than the whole catalog. With probability q the recommender is informed and the slate contains the k tracks the consumer would like most, so her choice coincides with a choice from the full catalog; with probability 1 − q the slate is drawn without regard to her tastes, in proportion to the composition of the catalog. The parameter q measures recommendation precision and k measures attention capacity. There is no reduced-form congestion term: crowding arises only because an uninformed slate cannot exploit the variety of a larger catalog. Writing Σ~L~ = K + M~A~ a~L~ for the full-catalog inclusive value, the share of an AI track is q a~L~/(1 + Σ~L~) + (1 − q)(k/N)a~L~/(1 + (k/N)Σ~L~), and consumer welfare without a label is

$$
W_0 = q\ln(1 + \Sigma_0) + (1 - q)\ln\big(1 + \tfrac{k}{N_0}\Sigma_0\big) - \pi\, s_{A,0}, \qquad (C3)
$$

with the same expression, without the last term, under a label. When q = 1 the model reduces to the logit model without congestion, so Proposition 13 applies.

Let p~0~ = kA/(1 + kA) and p~1~ = kAe^−π^/(1 + kAe^−π^) be the probabilities that a consumer facing an uninformed slate of AI tracks streams one, without and with a label, and define

$$
h(\pi, k) = \ln\frac{1 - p_0}{1 - p_1} + \pi p_0 - (p_0 - p_1). \qquad (C4)
$$

**Proposition 17 (Recommendation Precision).** As F → 0, the welfare effect of labeling converges to

$$
\lim_{F\to 0}\,(W_1 - W_0) = q\ln\frac{q + (1 - q)p_1}{q + (1 - q)p_0} + (1 - q)\Big[\ln\frac{1 - p_0}{1 - p_1} + \pi p_0\Big]. \qquad (C5)
$$

(a) The limit is positive when q = 0 and zero when q = 1. (b) If h(π, k) < 0, there is a unique precision threshold q\* ∈ (0, 1) such that, when AI is cheap, labeling raises consumer welfare if q < q\* and lowers it if q > q\*. If h(π, k) ≥ 0, labeling raises consumer welfare for every q < 1. (c) As F → 0, labeling lowers total streams by (1 − q)(p~0~ − p~1~), so an engagement-driven platform does not label.

The microfounded model confirms the logic of the reduced form and sharpens its interpretation. Recommendation precision plays the role of one minus the congestion elasticity: when the recommender reliably surfaces what each consumer likes, a larger catalog is valuable and labels mainly destroy variety; when recommendations are imprecise, many consumers face slates that a flood of AI content has diluted, and a label lets them steer toward human tracks or away from the platform. The model also removes one weakness of the reduced form. In the reduced form, welfare effects vanish as AI becomes very cheap, whereas here they converge to the nonzero limit (C5). For example, with π = 1 the threshold q\* is 0.29 when consumers consider one track at a time, 0.39 with a slate of five, and 0.41 with a slate of twenty; with π = 2 and a single-track slate, h > 0 and labels benefit consumers at any precision below one. In 162 configurations with intermediate costs, human revenue always rose with labeling, and whenever labeling raised streams it also raised consumer welfare, so the qualitative content of Propositions 12 and 15 carries over.

These results also give the congestion elasticity a measurable counterpart. Platforms know how often consumers engage with algorithmically personalized slates rather than generic ones and how accurately their recommenders predict engagement, so q, and with it the welfare case for labeling, can be estimated from data that platforms already hold.

## C.6 Strategic Recommendation

So far the recommender has been either neutral or exogenously imprecise. In practice the platform designs it, and an engagement-driven platform may tilt rankings toward the content that keeps consumers streaming. We model this by letting the platform choose a ranking tilt τ for AI tracks. Promoting AI tracks (τ > 0) raises their exposure and so multiplies their choice weight by e^τ^, while demoting them (τ < 0) does the reverse. Consistent with evidence that ranking position shifts choices without changing what consumers get from a product (Ursu 2018), the tilt affects choices but not experienced utility. The perceived log-appeal of an AI track is then x = ln A − πL + τ, and its experienced log-appeal remains x~t~ = ln A − π. Lemma 1 continues to hold with a~L~ replaced by e^x^, and consumer welfare becomes

$$
W(x) = \ln\big(1 + I(x)\big) - (x - x_t)\, s_A(x). \qquad (C6)
$$

**Proposition 18 (Labels and Rankings Are Substitutes).** All equilibrium outcomes, including catalog size, the AI share of consumption, total streams, human revenue, and consumer welfare, depend on the label and the ranking tilt only through x = ln A − πL + τ. A label is therefore equivalent to demoting AI tracks by π in the ranking, and a platform that promotes AI tracks by τ = π fully undoes a label.

**Proposition 19 (Engagement-Optimal versus Consumer-Optimal Ranking).** (a) Total streams increase in x whenever Ae^τ−πL^ ≥ γH, so a platform that maximizes engagement and faces no constraint on its ranking promotes AI tracks and does not label. (b) An interior consumer-optimal x\* satisfies

$$
x^* - x_t = 1 + \gamma N^{\gamma-1} e^{-x^*} - \frac{\gamma\rho}{F N}. \qquad (C7)
$$

Without congestion, x\* = x~t~ + 1 is the unique optimum. As F → 0, x\* − x~t~ → 1 − γ. (c) Suppose steering is costly, with cost ψτ²/2 subtracted from the platform's payoff, for instance because visibly skewed recommendations erode trust. At an optimum where streams are locally concave in x, a label mandate lowers x by πψ/(ψ − S′′(x)), which is less than π. The platform offsets the fraction −S′′/(ψ − S′′) of the label through its recommender, and the offset becomes complete as ψ → 0. Accordingly, the gain in human revenue from a mandate falls short of e^π^.

Three insights emerge. First, disclosure and ranking are two levers on the same quantity, the appeal of AI content as perceived by consumers, so the effect of a label cannot be assessed without knowing what the recommender does. Second, the consumer-optimal ranking is not neutral. Under free entry with a fixed payout per stream, an additional AI track creates variety that its creator does not capture, so consumers benefit from a modest promotion of AI tracks above their experienced appeal, by 1 − γ in logit units when AI is cheap. Congestion erodes this variety benefit and pushes the optimal promotion toward zero. The engagement-driven platform, however, promotes AI beyond this point, because it does not internalize the authenticity loss on the additional AI consumption. The best policy combines disclosure with a calibrated ranking: a label together with a promotion of 1 − γ, or equivalently no label together with a demotion of π − (1 − γ). Third, a label mandate is only partly effective when the platform controls the ranking. The platform offsets part of the mandate by promoting the AI tracks it labels, and the offset grows as steering becomes less costly.

Numerically, with γ = 0.4 and very cheap AI, the share of a mandate that the platform offsets ranges from under 1% when steering is expensive (ψ = 0.1) to 20% for π = 0.5 and 31% for π = 2 when steering is cheap (ψ = 0.001). Correspondingly, the gain in human revenue from the mandate falls from e² ≈ 7.4 to about 4.0 when π = 2. Across 54 configurations, the offset share always lay strictly between zero and one. Two caveats apply to part (b). When AI is relatively expensive and congestion is strong, consumers may prefer the smallest AI presence compatible with entry rather than the interior optimum in (C7), and welfare can have more than one local maximum. As AI becomes cheap, the interior optimum becomes global and converges to x~t~ + 1 − γ, which we confirmed numerically.

## C.7 Proofs

**Proof of the statement in Appendix C.2.** With a uniform discount c = πφ applied to all unlabeled tracks, every appeal weight is multiplied by e^−c^. The entry condition becomes ρAe^−c^ N^−γ^/(1 + I) = F with I = e^−c^ N^−γ^(K + M~A~ A), and human revenue is ρKe^−c^ N^−γ^/(1 + I) = KF/A, as in Lemma 1(iii). Under a label, human revenue is KFe^π^/A, so the ratio is e^π^. ∎

**Proof of Proposition 16.** With nests H and A and dissimilarity λ, the inclusive value of the AI nest is (M~A~ a~L~^1/λ^N^−γ/λ^)^λ^ = M~A~^λ^ a~L~ N^−γ^ and that of the human nest is K~λ~ N^−γ^, so I~L~ = N^−γ^(K~λ~ + M~A~^λ^ a~L~). An AI track's share is (1/M~A~)M~A~^λ^ a~L~ N^−γ^/(1 + I~L~), and free entry gives 1 + I~L~ = ρM~A~^λ−1^a~L~ N^−γ^/F; substituting I~L~ yields (C1). The left-hand side of (C1) is increasing in M~A~ and decreasing in a~L~, so M~A,1~ < M~A,0~ and N~1~ < N~0~. (a) From 1 + I~L~ above, ln(1 + I~0~) − ln(1 + I~1~) = π − Γ. Welfare is ln(1 + I~L~) up to a constant (McFadden 1978), with the correction −πs~A,0~ under L = 0, which gives the identity. Total streams are S~L~ = 1 − FM~A~^1−λ^N^γ^/(ρa~L~), so S~1~ > S~0~ if and only if Γ > π. (b) Human revenue is ρK~λ~ N^−γ^/(1 + I~L~) = K~λ~ FM~A~^1−λ^/a~L~, which gives the ratio. Using (C1), M~A~^1−λ^/a~L~ = (ρ/F − M~A~)/(N^γ^ + K~λ~); this is larger under the label because both M~A~ and N are smaller, so the ratio exceeds one; it is at most e^π^ because M~A,1~ < M~A,0~. (c) From (C1), 1 − s~A,0~ = (F/ρ)M~A,0~^1−λ^(N~0~^γ^ + K~λ~)/A. If γ < λ, then M~A~^1−λ^N^γ^ = o(M~A~), so M~A,L~F/ρ → 1 and M~A,0~/M~A,1~ → 1 as F → 0. Subtracting the two versions of (C1) gives M~A,0~ − M~A,1~ = (e^π^ − 1)M~A,0~^1−λ^(N~0~^γ^ + K~λ~)/A · (1 + o(1)), and both logarithms in (C2) equal (F/ρ)(e^π^ − 1)M~A,0~^1−λ^(N~0~^γ^ + K~λ~)/A · (1 + o(1)). Hence W~0~ − W~1~ = (F/ρ)M~A,0~^1−λ^(N~0~^γ^ + K~λ~)/A · \[π − (γ + 1 − λ)(e^π^ − 1) + o(1)\]. ∎

**Proof of Proposition 17.** As M~A~ → ∞, Σ~L~ = M~A~ a~L~(1 + o(1)) and (k/N)Σ~L~ → ka~L~, so an AI track's share is \[q + (1 − q)p~L~\]/M~A~ · (1 + o(1)) and free entry gives M~A,L~ = (ρ/F)\[q + (1 − q)p~L~\](1 + o(1)). The AI share of consumption tends to q + (1 − q)p~0~ without a label. Substituting into (C3) and its labeled counterpart, the terms q ln a~L~ and the correction qπ cancel, which gives (C5). (a) At q = 0 the limit is g = ln\[(1 − p~0~)/(1 − p~1~)\] + πp~0~, which is zero at π = 0 and has derivative p~0~ − p~1~ > 0 in π, so g > 0. At q = 1 the limit is zero. (b) Divide (C5) by 1 − q and let t = q/(1 − q). The result is g + φ(t), with φ(t) = t ln\[(t + p~1~)/(t + p~0~)\]. Using ln u ≤ u − 1, φ′(t) ≤ −(p~0~ − p~1~)/(t + p~0~) + t(p~0~ − p~1~)/\[(t + p~0~)(t + p~1~)\] = −p~1~(p~0~ − p~1~)/\[(t + p~0~)(t + p~1~)\] < 0, and φ(t) → −(p~0~ − p~1~) as t → ∞. Thus g + φ decreases strictly from g > 0 toward h(π, k), which gives both cases. (c) Streams from informed slates tend to one under either policy, and streams from uninformed slates tend to p~L~, so S~1~ − S~0~ → (1 − q)(p~1~ − p~0~) < 0. ∎

**Proof of Proposition 18.** The tilt and the label enter choice probabilities only through the perceived weight e^x^ of AI tracks, so Lemma 1 holds with a~L~ replaced by e^x^, and N, s~A~, total streams, and human revenue depend only on x. Experienced utility differs from perceived utility by x − x~t~ on AI streams and by zero otherwise, so welfare is (C6), which also depends only on x. Setting τ = π with L = 1 gives the same x as τ = 0 with L = 0. ∎

**Proof of Proposition 19.** (a) By Lemma 1(ii), S = 1 − Fz/ρ with z = N^γe^^−x^. Differentiating (13) with a = e^x^ gives N′(x) = (K + N^γ^)e^−x^/(1 + γN^γ−1^e^−x^) > 0. Then d ln z/dx = γN′/N − 1, which is negative if and only if γKe^−x^ < N. If e^x^ ≥ γH, then γKe^−x^ ≤ M~H~ < N. (b) Write s~A~ = (N − M~H~)F/ρ and, from (13), 1 − s~A~ = (F/ρ)(K + N^γ^)e^−x^. Since ln(1 + I) = ln(ρ/F) + x − γ ln N, (C6) gives W′(x) = 1 − γN′/N − s~A~ − (x − x~t~)(F/ρ)N′. Substituting N′ and 1 − s~A~ yields W′(x) = (K + N^γ^)e^−x^\[F/ρ − γ/(ND) − (x − x~t~)F/(ρD)\], with D = 1 + γN^γ−1^e^−x^, and setting the bracket to zero gives (C7). With γ = 0, W′(x) = (F/ρ)(K + 1)e^−x^\[1 − (x − x~t~)\], which changes sign once, at x~t~ + 1. As F → 0, NF/ρ → 1 and N^γ−1^ → 0, so the right-hand side of (C7) tends to 1 − γ. (c) The platform chooses x to maximize S(x) − ψ(x − x~0~)²/2, where x~0~ = ln A − πL. The first-order condition is S′(x) = ψ(x − x~0~), and implicit differentiation gives dx/dx~0~ = ψ/(ψ − S′′(x)), which lies in (0, 1) when S′′ < 0 and tends to zero as ψ → 0. Integrating over the change x~0~ → x~0~ − π gives a fall in x smaller than π. Human revenue equals KFe^−x^, so the mandate multiplies it by e^−Δx^, where Δx is the (negative) change in x; since |Δx| < π, the factor is less than e^π^. ∎

## References

McFadden D (1978) Modelling the choice of residential location. Karlqvist A, Lundqvist L, Snickars F, Weibull JW, eds. *Spatial Interaction Theory and Planning Models* (North-Holland, Amsterdam), 75–96.

Ursu RM (2018) The power of rankings: Quantifying the effect of rankings on online consumer search and purchase decisions. *Marketing Sci.* 37(4):530–552.
