---
title: "Does AI Build Better AI? Compute, Capability Spillovers, and the Limits of Recursive Self-Improvement"
subtitle: "Manuscript submitted to *Information Systems Research* (Research Article)"
---

**Abstract.** Frontier AI developers are investing in computing infrastructure on the premise that AI systems will increasingly help build their successors. We study this premise as a question about the returns to IT capital when the IT artifact contributes to its own production. We model AI capability as a vector whose components (coding, mathematics, knowledge, agentic task execution, visual-spatial reasoning) grow through mutual spillovers, compute, and AI research labor that scales with the systems' own coding ability. The model yields a single network criterion for self-sustaining growth. Whether compute and AI labor are complements or substitutes in each capability dimension determines whether that dimension feeds the loop. Once power is capped, long-run growth is pinned to chip energy efficiency. We derive an estimating equation whose explosion test does not depend on the arbitrary units of benchmark scores and take it to 4,330 benchmark results for 943 models. Frontier-level estimates suggest supercritical growth, but simulations show that 28 months of data cannot separate spillovers from a common compute trend. We therefore build a ten-lab panel. Month effects absorb common shocks, and a hierarchical Bayesian model propagates measurement error. Lab compute combines satellite-based data-center capacity with training-run records. In a calibration study on 32 synthetic economies, the resulting test for a coding-to-agentic spillover has a false-positive rate near zero and power near one. The real data pass it, with a posterior median of 0.50. The explosion criterion is biased upward in every simulated world, yet its real-data posterior probability is only 0.24.

**Keywords:** artificial intelligence; IT investment; compute; recursive self-improvement; capability measurement; Bayesian panel models; economics of IS

\newpage

# 1. Introduction

The largest AI developers now spend tens of billions of dollars a year on data centers, chips, and the power to run them. Much of the case for these outlays rests on a feedback argument. Better models write better code. Better code, run on more compute, produces better models. If that loop is strong enough, each dollar of compute buys not only a more capable system but a faster rate of improvement. The industry often calls this *recursive self-improvement*, and it underlies both the most optimistic investment theses and some of the most pessimistic risk scenarios.

For information systems research, the argument is a familiar question in unfamiliar form. IS scholars have spent three decades asking when and how investments in IT capital pay off. They have studied the productivity of IT spending (Brynjolfsson and Hitt 1996, Tambe and Hitt 2012), the complementary assets that IT requires (Melville et al. 2004, Brynjolfsson et al. 2021), and the capabilities through which firms turn IT into performance (Bharadwaj 2000). Frontier AI pushes this agenda to an extreme case. The IT artifact is itself an input into producing the next generation of the artifact, and the complement that matters most, skilled research labor, is increasingly supplied by the artifact. Berente et al. (2021) argue that AI differs from earlier IT because it learns and acts autonomously. The feedback loop studied here is perhaps the sharpest economic expression of that difference. Yet we know of no IS work that models how one AI capability feeds the growth of another, or that tries to measure such feedback in data.

This paper addresses two research questions. First, *under what conditions does investment in compute make AI capability growth self-sustaining, and what role does the complementarity between compute and AI research labor play?* Second, *can the capability feedback loop be detected in observed data on frontier AI developers, and how much can current data tell us?*

On the first question we build a model in which AI capability is a vector, not a scalar. Each dimension grows with its own level, with spillovers from other dimensions, and with research input. Research input combines compute with AI research labor through a constant-elasticity-of-substitution (CES) aggregate whose elasticity may differ by dimension. The model delivers a single network criterion. Growth with fixed compute explodes in finite time when the spectral radius of an effective coupling matrix exceeds one (Theorem 1). AI labor enters this matrix only in dimensions where compute and labor are substitutes, so complementarity determines which parts of the capability network can sustain the loop. When the spillover network alone is subcritical, the criterion collapses to a scalar loop gain that has a direct reading: the feedback a marginal unit of AI research labor exerts on itself through the network (Proposition 2). With growing compute the model has a balanced growth path. If data-center power is capped, the long-run growth rate is bounded by the growth of chip energy efficiency (Theorem 3), which separates the roles of building data centers and designing chips. We also give an exact condition under which every capability dimension eventually surpasses a human benchmark (Theorem 4). The condition is the absence of a "partial trap," a set of dimensions that stays below human level however capable the system becomes elsewhere.

On the second question, the model yields an estimating equation, linear in log growth rates. Its explosion test is invariant to the arbitrary, dimension-specific units of benchmark-based capability scores (Proposition 5). We construct capability series for five dimensions from the Epoch AI Benchmarking Hub (56 benchmarks, 943 models, 4,330 results) and estimate the coupling matrix. The industry-frontier estimate looks supercritical: the dominant eigenvalue is 1.24, and the strongest spillover runs from coding to agentic capability. A Monte Carlo study shows that this reading is not warranted. With 28 months of data, a world with no spillovers and a common, compute-driven acceleration produces the same estimates 97% of the time.

The main empirical contribution is to show how far one can get anyway. We make three moves. First, a hierarchical Bayesian state-space model estimates measurement and dynamics jointly, using every model release rather than only frontier-setting ones. In building it we found that a prior that looks weakly informative entry by entry puts 99.99% of its mass on explosion. We therefore construct a prior that is neutral about the quantity of interest. Second, we move from the industry frontier to a panel of ten labs. Month effects absorb any common shock, so the coupling matrix is identified from differences across labs within a month. That is the within-lab, own-model channel the recursive self-improvement argument is about. Third, because lab-level compute turns out to be the weak link, we build a new lab compute measure. It combines satellite-based data-center capacity timelines with training-run records in a latent-compute model. We then calibrate the full pipeline on 32 synthetic economies that reproduce the real data's gaps.

The results separate what current data can and cannot tell us. A decision rule for the coding-to-agentic spillover never fires in the no-spillover simulations and always fires when the spillover is present. The real data pass it decisively, with a posterior median of 0.50 and a posterior probability of 0.99 that the coefficient exceeds 0.05. The explosion criterion behaves differently. Its posterior is biased upward in every simulated world, so a high posterior probability of explosion would not be evidence of one. The real-data posterior probability is only 0.24, below the average in both stable worlds we simulate. Read through the calibration, the evidence favors a coupled but subcritical capability network over 2024–2026.

The paper contributes to IS research in three ways. Theoretically, it extends the IT-capital and complementarity view of IT value to a setting in which the artifact supplies its own complementary labor. It shows that the substitutability of compute and AI labor, dimension by dimension, determines whether investment in IT capital can produce self-sustaining capability growth. Methodologically, it offers a unit-free way to test feedback among multidimensional capability measures, a diagnostic for priors on network criteria, and a calibrated Bayesian panel design that other IS researchers can adapt to settings with short, noisy series of artifact performance. Empirically, it provides, to our knowledge, the first lab-level estimates of dynamic spillovers between AI capabilities, together with an honest account of their limits. The findings also matter for practice. They speak to how AI developers and their investors should think about the marginal value of compute versus capability-specific investments, and to the design of compute measurement for AI governance.

# 2. Related Literature

## 2.1 IT Capital, Complementarities, and the Value of IT

A central finding of IS research is that the returns to IT depend on complements. Firm-level studies resolved the productivity paradox by showing substantial returns to IT capital once measurement improved (Brynjolfsson and Hitt 1996). Later work traced those returns to IT labor and skills (Tambe and Hitt 2012) and to organizational and intangible complements (Melville et al. 2004, Brynjolfsson et al. 2021). The resource-based view frames IT capability as a combination of infrastructure, human skills, and intangibles (Bharadwaj 2000). Our model inherits this logic. Compute is IT capital, AI research labor is the complement, and the elasticity of substitution between them governs returns. The new feature is that the complement is produced by the capital good's own output: AI research labor is the AI system's coding ability multiplied by the compute it runs on. Complementarity therefore becomes a property of a dynamic network rather than of a static production function.

## 2.2 AI as an Object of IS Research

Berente et al. (2021) characterize AI by autonomy, learning, and inscrutability and call for research on how these features change the management of IT. Most IS work on AI studies its use and consequences in organizations. We study an upstream question: how AI capabilities themselves evolve as AI systems are applied to AI development. This matters for organizations downstream, because the pace and profile of capability growth shape which tasks AI can take over and when. A capability network with a strong coding-to-agentic link, for instance, implies that progress in software automation will spill quickly into autonomous task execution.

## 2.3 Economic Models of AI-Driven Growth

Economists have long modeled whether automating research can produce explosive growth. Aghion et al. (2019) show in task-based models that Baumol-type bottlenecks can prevent singularities unless essential tasks are automated, and Jones (2026) gives a corrected condition for finite-time blow-up. Semi-endogenous growth models (Jones 1995) underlie estimates of the returns to AI software research (Erdil et al. 2024) and models of software-driven takeoff (Davidson 2023, Davidson and Houlden 2025); surveys include Erdil and Besiroglu (2023) and Trammell and Korinek (2023). Whitfill and Wu (2025) show that whether compute bottlenecks prevent an explosion depends on the elasticity of substitution between compute and research labor, and Davidson (2025) questions how well economy-wide elasticity estimates transfer to AI research. Liu and Ma (2021) show that the spectral radius of an innovation network separates endogenous from semi-endogenous growth. Davidson et al. (2026) extend the idea to finite-time explosion in networks with automated research and exogenous research effort.

Our theory is closest to Davidson et al. (2026), and we are careful about what is and is not new. Their spectral criterion and balanced growth path correspond to our Theorem 1 and Theorem 3 in the special case without the AI-labor channel; Remark 1 in Online Appendix A shows that the criteria coincide. What we add is the endogenous labor channel with dimension-specific CES regimes. That channel nests the one-dimensional conditions of Whitfill and Wu (2025) and yields the scalar loop gain. We also add the power-cap bound, the partial-trap characterization of surpassing human level in all dimensions, and the measurement results that make the theory testable on benchmark data.

## 2.4 Measuring AI Capabilities

Work on the structure of language-model capabilities is largely cross-sectional. Principal components of benchmark scores (Ruan et al. 2024) and factor analyses (Burnell et al. 2023) find a small number of dimensions. Ho et al. (2025) build a unidimensional item-response index across benchmarks, and METR (2025) compares time-horizon growth across domains. Scaling-law research relates capability to compute (Kaplan et al. 2020, Hoffmann et al. 2022), and Sevilla et al. (2022) document the growth of training compute. None of these studies estimates how the *level* of one capability affects the *growth* of another, which is the object our theory needs.

# 3. Model

## 3.1 Setup

Let $x(t)\in\mathbb R^d_{>0}$ be a vector of capabilities, with logs $u=\ln x$. Dimension 1 is AI research ability, the capability that lets AI systems do the work of improving AI; in our data its closest proxy is coding. Compute is $K(t)$. AI research labor is
$$L(t)=x_1(t)\,K(t),$$
research ability times the compute on which automated researchers run. We follow Whitfill and Wu (2025) in treating human research labor as small relative to automated labor in the regime of interest. Each capability evolves as
$$\dot x_i=\theta_i\,x_i^{\phi_i}\prod_{j\neq i}x_j^{a_{ij}}\,F_i(K,L)^{\lambda_i},\qquad F_i(K,L)=\big(\gamma_iK^{\rho_i}+(1-\gamma_i)L^{\rho_i}\big)^{1/\rho_i},\tag{1}$$
with $\rho_i=(\sigma_i-1)/\sigma_i$ and the Cobb–Douglas limit at $\sigma_i=1$. The matrix $A=(a_{ij})$, with $a_{ii}=\phi_i$, collects own returns and spillovers; we assume $A\ge0$, $\theta_i>0$, $\lambda_i\in(0,1]$, and $\gamma_i\in(0,1)$.

The elasticity $\sigma_i$ is the IS-relevant parameter. It records whether, in dimension $i$, more automated researchers can substitute for compute ($\sigma_i>1$) or are held back by it ($\sigma_i<1$). Let $s_i$ be $0$, $1-\gamma_i$, or $1$ as $\sigma_i$ is below, equal to, or above one, and define the *effective coupling matrix*
$$\bar A=A+(\lambda\circ s)\,e_1^\top.\tag{2}$$
The rank-one term adds $s_i\lambda_i$ to the first column: it is the channel through which research ability supplies labor to dimension $i$. Along any solution, (1) can be written as
$$\dot u_i=\theta_i\,\psi_i(t)\,K^{\lambda_i}\exp\big(((\bar A-I)u)_i\big),\tag{3}$$
where $\psi_i(t)$ is bounded between positive constants (Lemma A1 in Online Appendix A). Complementary dimensions thus receive no feedback from AI labor, because their research input is capped by compute. Substitutable dimensions receive the full exponent $\lambda_i$.

## 3.2 When Is Growth Self-Sustaining?

**Theorem 1.** *Let $K$ be constant and $\bar A$ irreducible. (i) If $\rho(\bar A)>1$, capability (in the sense of a weighted geometric mean with weights given by the left Perron vector of $\bar A$) diverges in finite time. (ii) If $\rho(\bar A)<1$, every capability is bounded by a polynomial in $t$.*

Part (i) follows from Jensen's inequality applied to the Perron-weighted mean of (3), and part (ii) from a Dini-derivative bound along the right Perron vector; proofs are in Online Appendix A. Davidson et al. (2026) show, for the case without the labor channel, that all components then diverge together. For $d=1$ the theorem reproduces the conditions of Whitfill and Wu (2025): explosion requires $\phi>1$ if $\sigma<1$, $\phi+(1-\gamma)\lambda>1$ if $\sigma=1$, and $\phi+\lambda>1$ if $\sigma>1$.

The next result gives the criterion an interpretation that managers and policymakers can use.

**Proposition 2 (AI-labor loop gain).** *Suppose $\rho(A)<1$ and $\bar A$ is irreducible, and let $\Gamma=e_1^\top(I-A)^{-1}(\lambda\circ s)$. Then $\rho(\bar A)<1$ if $\Gamma<1$ and $\rho(\bar A)>1$ if $\Gamma>1$.*

The vector $(I-A)^{-1}(\lambda\circ s)$ is the long-run response of every capability to a unit increase in AI research labor, propagated through the spillover network. Its first element, $\Gamma$, is the resulting feedback on research ability itself. Self-sustaining growth with fixed hardware occurs when this loop gain exceeds one. Two implications stand out. First, "hardware is the binding constraint" is a statement about the whole network, not about a single elasticity. A single substitutable dimension with a strong path back to research ability can push $\Gamma$ above one even if compute and labor are complements elsewhere. Second, complementary dimensions still matter: they cannot receive AI labor directly, but they act as conduits through $A$.

## 3.3 Growing Compute and the Power Cap

**Theorem 3.** *Let $K(t)=K_0e^{\kappa t}$ and $\rho(\bar A)<1$. System (3) has a balanced growth path with growth vector $g=(I-\bar A)^{-1}\lambda\kappa\ge0$. If compute is the product of power and energy efficiency, $K=P\eta$, and power is bounded, then long-run compute growth is at most the growth rate $g_\eta$ of energy efficiency, and long-run capability growth is at most $(I-\bar A)^{-1}\lambda g_\eta$.*

The theorem separates two levers that public discussion often conflates. Building data centers raises $P$ and can make compute grow faster than chip efficiency, but only until power binds. After that, chip design (through $g_\eta$) and the network multiplier $(I-\bar A)^{-1}$ alone set the long-run pace. For a developer weighing data-center expansion against investments that strengthen spillovers, such as better coding tools that feed agentic capability, the multiplier makes the trade-off explicit.

## 3.4 Surpassing Human Level in Every Dimension

Organizations care less about explosion than about when AI matches people across the tasks they need. Let $h$ be a human benchmark and consider a monotone generation map $x_{n+1}=\mathcal F(x_n)$ with $\mathcal F(x_0)\ge x_0$. A *partial trap* is a set of dimensions $J$ and a ceiling $c_J$, with $c_i\le h_i$ for some $i\in J$, such that $\mathcal F_J(c_J,y_{-J})\le c_J$ for every value $y_{-J}$ of the other dimensions.

**Theorem 4.** *Capabilities exceed $h$ in every dimension after finitely many generations if and only if no partial trap exists.*

The theorem replaces the familiar fixed-point argument with a bottleneck that survives unlimited capability elsewhere. Explosive growth in research ability guarantees human-level performance everywhere only if no dimension, such as physical manipulation limited by real-world experimentation, is capped below $h$ independently of the others. On the balanced growth path the time to surpass $h$ in all dimensions is governed by the slowest dimension. The first dimension to pass human level therefore says little about the last.

## 3.5 From Theory to Data

**Proposition 5.** *(a) Taking logs of (3) gives*
$$\ln\dot u_i(t)=c_i+\big((\bar A-I)u(t)\big)_i+\lambda_i\ln K(t)+\varepsilon_i(t).\tag{4}$$
*(b) If capabilities are observed only up to dimension-specific positive affine transformations, (4) holds on the observed scales with slope matrix $(\bar A-I)S$ for an unknown positive diagonal $S$. If $B=\bar A-I$ has non-negative off-diagonal entries, $B$ and $BS$ have spectral abscissae of the same sign, so the test $\rho(\bar A)\gtrless1$ is identified from scores in arbitrary units.*

Proposition 5 does two things for the empirical work. It tells us that the compute term is part of the estimating equation, not an optional control. Omitting it attributes compute-driven acceleration common to all capabilities to spillovers between them. And it turns the non-negativity of spillovers, a substantive assumption of the theory, into the condition that makes the explosion test meaningful on benchmark scales. Benchmark-based capability measures have no natural units, so this invariance is what allows the model to be confronted with data at all.

# 4. Data and Measurement

## 4.1 Capability Measures

We use the Epoch AI Benchmarking Hub (Epoch AI 2026a), retrieved in December 2026. We assign 56 benchmarks to five capability dimensions by content: coding (13 benchmarks, including SWE-bench Verified, Terminal-Bench, Cybench, and METR time horizons), mathematics (9), knowledge and scientific reasoning (18), agentic task execution (10, including OSWorld, The Agent Company, and GDPval), and visual-spatial reasoning (6, including ARC-AGI). Three benchmarks with ambiguous content are excluded. For each model and benchmark we keep the best reported setting, normalize the score between the benchmark's random baseline and ceiling, clip to $[0.01,0.99]$, and take logits. This gives 4,330 model-benchmark results for 943 models.

We fit a dimension-restricted two-parameter latent model,
$$\operatorname{logit}p_{mb}=a_b\,\vartheta_{m,d(b)}+c_b+e_{mb},$$
in which each benchmark loads on the dimension it was assigned to. Each dimension is standardized over the models observed in it. The model fits well (logit RMSE 0.36, $R^2=0.965$). It is the multidimensional analogue of the unidimensional index of Ho et al. (2025), with the factor structure fixed by content rather than estimated. Industry frontier series take, for each dimension and month, the highest $\vartheta$ among models released by then with at least two results in that dimension (Figure 1).

![**Figure 1.** Frontier latent capability by dimension, August 2024 to November 2026. Units are standard deviations of the cross-model distribution in each dimension.](figs/fig1_frontier.png)

## 4.2 Lab Assignment and Lab Compute

We assign models to ten developers: OpenAI, Anthropic, Google DeepMind, Alibaba, DeepSeek, Meta, xAI, Mistral AI, Moonshot, and Z.ai. Together they account for 3,544 benchmark results on 743 models released between January 2024 and November 2026.

Lab compute is hard to observe, and measuring it turned out to be central to the analysis. We use two independent sources. The first is training-run records from Epoch AI's database of notable models (Epoch AI 2026c), which report the estimated training compute of individual models. These records are sparse. Several labs have only two to five records in the window, and the largest-run series stays flat for a year or more. The second source is the Epoch AI Frontier Data Centers hub (Epoch AI 2026b), which reconstructs the build-out of large AI data centers from satellite imagery, permits, and company disclosures. It gives dated capacity in H100-equivalents and lists each site's users. We assign each site's capacity in equal shares to its users and sum across sites. Because users are recorded as of the present, two time-varying assignments for xAI's Colossus sites are hand-coded from the sources in the data set; Online Appendix B gives details. The resulting capacity index covers six labs (OpenAI, Google DeepMind, Meta, and xAI for most of the window; Anthropic from mid-2025; Alibaba and Mistral AI briefly) and none of DeepSeek, Moonshot, or Z.ai. Section 5.4 combines the two sources in a latent-compute model (Figure 2).

![**Figure 2.** Lab compute. Left: capacity index from frontier data-center timelines ($\log_{10}$ H100-equivalents in use). Right: posterior median and 90% band of latent compute, combining the capacity index with training-run records.](figs/fig6_compute.png)

# 5. Empirical Strategy

## 5.1 Industry-Frontier Estimator

Equation (4) is first estimated on the monthly industry frontier with a three-month forward difference,
$$\mathbb E\big[\vartheta_i(t+3)-\vartheta_i(t)\mid\vartheta(t)\big]=\exp\Big(c_i+\sum_jB_{ij}\vartheta_j(t)+\tau_it\Big),$$
where the linear trend $\tau_it$ stands in for $\lambda_i\ln K(t)$ under exponential compute growth. Running-maximum frontiers produce many zero increments, which Poisson pseudo-maximum likelihood (PPML) handles consistently (Santos Silva and Tenreyro 2006). We impose $B_{ij}\ge0$ for $i\neq j$, as Proposition 5 requires, add an $L_2$ penalty on slopes, and compute moving-block bootstrap intervals.

## 5.2 The Identification Problem

A common acceleration in all dimensions, for example from compute growth faster than the linear trend allows, raises every dimension's growth when every dimension's level is high. Over a short sample this pattern is hard to tell apart from spillovers. We assess the problem directly by simulation (Section 6.2). The rest of the strategy is designed around it.

## 5.3 Hierarchical Bayesian State-Space Model

The frontier estimator discards every release that does not set a new record, and its bootstrap treats estimated capabilities as data. We therefore estimate measurement and dynamics jointly. Each producer $l$ has a continuous latent capability stock $u_{l,t}\in\mathbb R^5$ that evolves as
$$u_{l,t+1}=u_{l,t}+g_{l,t},\qquad\ln g_{l,t,i}=c_i+\gamma_{l,i}+\tau_{t,i}+\sum_jB_{ij}u_{l,t,j}+\lambda_ik_{l,t}+s_i\varepsilon_{l,t,i}.\tag{5}$$
A model released by $l$ in month $t$ sits below the stock by an exponentially distributed gap, $\vartheta_{m,d}=u_{l,t,d}-\delta_{m,d}$. Each benchmark result is a noisy linear function of $\vartheta$, with the benchmark parameters given informative priors centered on the first-stage estimates to fix units. In the *industry* version there is a single producer, $\gamma\equiv0$, $k\equiv0$, and $\tau_{t,i}=\kappa_it$. We sample with the No-U-Turn sampler (Hoffman and Gelman 2014) in NumPyro (Phan et al. 2019) and monitor convergence with the rank-normalized $\hat R$ (Vehtari et al. 2021).

The prior on $B$ needs care. The natural "weakly informative" choice, $B_{ii}\sim N(0,0.5^2)$ and half-normal off-diagonals with scale 0.3, implies a prior probability of 0.9999 that $\rho(I+B)>1$. The reason is that the Perron root of a non-negative matrix rises with every off-diagonal entry, and twenty small non-negative couplings add up. This is an instance of the general point that a prior can only be understood together with the quantity it is used to infer (Gelman et al. 2017). We use an *eigenvalue-neutral* hierarchical prior instead. Diagonal entries share a common mean, $B_{ii}=m+0.15z_i$ with $m\sim N(-0.33,0.3^2)$. Off-diagonal entries share a common scale, $B_{ij}=s_{\text{off}}|z_{ij}|$ with $s_{\text{off}}\sim\text{HalfNormal}(0.1)$. This prior implies $P(\rho>1)=0.48$ and a prior probability of 0.41 that the coding-to-agentic coefficient exceeds 0.05. We report the diffuse prior as a sensitivity check. Throughout, $\rho$ denotes the largest real eigenvalue of $I+B$, which equals $\rho(\bar A)$ when the diagonal of $B$ exceeds $-1$ and has the correct sign in all cases.

## 5.4 Lab Panel and Latent Compute

Recursive self-improvement, as modeled in Section 3, is a within-developer loop: a lab's research labor is its *own* models running on its *own* compute. In the *panel* version of (5), the month-by-dimension effects $\tau_{t,i}$ follow random walks shared by all labs. They absorb any common path, linear or not, including industry-wide compute growth, published algorithmic advances, and diffusion of capability across labs. Lab effects $\gamma_{l,i}$ absorb permanent productivity differences. The coupling matrix is then identified only from cross-lab differences within a month. If lab X is ahead of lab Y in coding this month, does X's agentic capability subsequently grow faster than Y's, holding their compute fixed? A common trend cannot produce this pattern; an own-model feedback loop can.

The design is only as good as the measure of lab compute $k_{l,t}$. Our final specification treats compute as latent. Log compute follows a random walk with partially pooled lab-specific drift. The capacity index measures it with small error, floored at 0.05 $\log_{10}$ units because the index is a step function. Training-run records measure it with a common offset and large error. Months and labs without capacity data borrow strength from training runs and from the drift, and compute measurement error propagates into $B$. We compare this specification with one that uses the running maximum of training-run records.

## 5.5 Calibration Study

The ultimate check is whether the pipeline gives the right answer when the answer is known. We simulate ten-lab economies from three worlds. World N has no spillovers (true $\rho=0.93$) and a common accelerating trend. World M has stable spillovers ($\rho=0.97$, coding-to-agentic coefficient 0.47). World S has mildly explosive spillovers ($\rho=1.10$). All three include lab-specific compute growth and an own-compute effect. Each synthetic data set reproduces the real labs' release counts, the real benchmarks' loadings, and the real compute data's gaps. The capacity index is observed exactly where the real one is, with a coverage offset and noise, and training-run records appear at the real records' lab-months, below the compute frontier. We draw 16, 10, and 6 data sets from N, M, and S. Each is fitted with both compute specifications, for 64 fits in all (two chains of 500 warm-up and 500 retained draws each). This follows the logic of simulation-based calibration (Talts et al. 2018), adapted to the question of whether the decision rules a researcher would apply are calibrated. Online Appendix D gives full details.

# 6. Results

## 6.1 Industry Frontier

Figure 3 reports the frontier estimate of $B$. All own coefficients are negative, indicating diminishing returns within a dimension. The largest and most precisely estimated spillover runs from coding to agentic capability (0.44; 90% interval 0.02–0.53). Agentic growth also loads on mathematics and visual-spatial capability. The dominant eigenvalue of $I+\hat B$ is 1.24 (0.99–1.30) and exceeds one in 92% of bootstrap replications. Taken at face value, the 2024–2026 capability network was supercritical, with coding as its hub. The estimate is robust to adding frontier training compute (1.23) and sensitive to the non-negativity constraint (1.19 without it); Online Appendix C reports these and other specifications.

![**Figure 3.** Industry-frontier estimate of $B=\bar A-I$ (rows: growth of dimension $i$; columns: level of dimension $j$). Bold entries have 90% block-bootstrap intervals that exclude zero; intervals are shown below each entry.](figs/fig2_B.png)

## 6.2 Why the Frontier Estimate Is Not Informative

We simulate the continuous-time system, generate noisy model releases around the true path, rebuild running-maximum frontiers, and apply the estimator. With 28 months of data, a world with no spillovers but a common accelerating trend yields an eigenvalue above one in 97% of samples, and a coding-to-agentic coefficient above 0.05 in 68%. The estimator does reject a stable world with sizable spillovers most of the time (23% false positives). Identification improves with length: at 60 months the no-spillover false-positive rate for the eigenvalue falls to 13%, and at 120 months to zero (Online Appendix D, Figure D1). The frontier estimate of 1.24 is therefore what one would expect *either* from a supercritical network *or* from non-interacting capabilities that share an accelerating input. Waiting a decade is one remedy. The rest of this section reports the alternatives.

## 6.3 Bayesian, Panel, and Latent-Compute Estimates

Table 1 collects the estimates. Joint estimation alone weakens the frontier evidence. Under the neutral prior the industry-level posterior median of $\rho$ is 1.17, and the data raise $P(\rho>1)$ from 0.48 to 0.83. The coding-to-agentic coupling shrinks to 0.10. Under the diffuse prior the posterior is far above one, but so is the prior. The data pull the eigenvalue down from a prior median of 2.09 to 1.59, without changing the conclusion the prior had already imposed.

**Table 1.** Estimates of the explosion criterion and the coding-to-agentic spillover

| Specification | $\rho$ (90% interval) | $P(\rho>1)$ | c→a (90% interval) | $P(\text{c→a}>0.05)$ |
|---|---:|---:|---:|---:|
| Industry frontier, PPML | 1.24 (0.99–1.30) | 0.92$^a$ | 0.44 (0.02–0.53) | — |
| Industry, Bayesian | 1.17 (0.88–1.47) | 0.83 | 0.10 (0.01–0.38) | 0.71 |
| Lab panel, two-way FE PPML | −0.06 (−0.39–0.84) | 0.00$^a$ | 0.00 (0.00–0.39) | — |
| Lab panel, Bayesian | 0.98 (0.75–1.20) | 0.45 | 0.51 (0.10–0.97) | 0.98 |
| Lab panel, Bayesian, latent compute | 0.90 (0.66–1.13) | 0.24 | 0.50 (0.14–0.91) | 0.99 |
| *Prior (neutral)* | *0.43–1.58* | *0.48* | — | *0.41* |

*Notes.* $\rho$ is the largest real eigenvalue of $I+B$; c→a is the effect of the coding level on agentic growth. Bayesian rows report posterior medians and 90% credible intervals under the eigenvalue-neutral prior. $^a$Share of bootstrap replications. Diffuse-prior results are in Online Appendix C.

Moving to the lab panel changes the picture in two ways (Figure 4). First, once common month effects are removed, the posterior for the explosion criterion barely moves from the prior ($P(\rho>1)=0.45$). The industry-level evidence for explosion came from the common time path, which is the source the identification argument tells us to distrust. Second, the coding-to-agentic coupling becomes larger and sharper, at 0.51 with $P(>0.05)=0.98$. More broadly, labs that are ahead in one dimension tend to grow faster in others, while strong own-dimension mean reversion keeps the network near or below criticality.

The frequentist two-way fixed-effects estimator points the same way but cannot be trusted at this sample length. Fixed effects with lagged levels in short panels are biased downward (Nickell 1981), and running-maximum frontiers make this worse. In simulation the estimator detects a true explosion in only a quarter of samples (Online Appendix D, Figure D2).

![**Figure 4.** Prior and posterior distributions of the explosion criterion under the eigenvalue-neutral prior: industry model with a linear trend, and lab panel with month effects and own compute (running-maximum compute series).](figs/fig4_posterior.png)

The latent-compute model changes the measurement more than the conclusions (Figure 2, right). Its estimated error scales are telling: 0.05 $\log_{10}$ units for the capacity index (at the floor) against 1.41 for training-run records. Training runs are a very noisy proxy for a lab's compute, which explains why the running-maximum series misled. Compute drifts up by about 0.032 $\log_{10}$ units per month, roughly 2.4-fold per year. With better compute, the own-compute coefficients become more clearly positive, with medians between 0.02 and 0.31 across dimensions. The explosion criterion falls further to $P(\rho>1)=0.24$, while the coding-to-agentic coupling is essentially unchanged (0.50; 0.14–0.91). Sampling shows no divergent transitions, and $\hat R\le1.03$ for all entries of $B$. The smallest effective sample size for an entry of $B$ is 62, however, which reflects a trade-off between lab-specific compute drifts and the couplings.

![**Figure 5.** Calibration of the Bayesian lab panel across 32 synthetic economies (fits with $\hat R<1.1$). Left: share of fits in which $P(\rho>1)>0.9$. Center: share of fits in which $P(\text{c→a}>0.05)>0.9$. Right: mean posterior median of the coding-to-agentic coefficient, with true values marked. N: no spillovers ($\rho=0.93$); M: stable spillovers ($\rho=0.97$); S: mildly explosive spillovers ($\rho=1.10$).](figs/fig7_calibration.png)

## 6.4 Calibration

Table 2 and Figure 5 report the calibration study. We exclude fits whose largest $\hat R$ for $B$ exceeds 1.1. That leaves 16 and 13 fits for world N (running-maximum and latent compute), 8 and 9 for M, and 2 and 3 for S. Explosive synthetic paths remain hard to sample, so the S results are indicative only.

**Table 2.** Calibration of the Bayesian lab panel

| World | Compute measure | Fits | Mean $P(\rho>1)$ | Share $>0.9$ | Mean c→a (truth) | Share $>0.9$ |
|---|---|---:|---:|---:|---:|---:|
| N ($\rho=0.93$) | Running maximum | 16 | 0.91 | 0.50 | 0.07 (0) | 0.06 |
| N | Latent | 13 | 0.78 | 0.38 | 0.07 (0) | 0.00 |
| M ($\rho=0.97$) | Running maximum | 8 | 0.61 | 0.00 | 0.39 (0.47) | 1.00 |
| M | Latent | 9 | 0.44 | 0.00 | 0.39 (0.47) | 1.00 |
| S ($\rho=1.10$) | Running maximum | 2 | 1.00 | 1.00 | 0.44 (0.47) | 1.00 |
| S | Latent | 3 | 1.00 | 1.00 | 0.45 (0.47) | 1.00 |

*Notes.* "Share $>0.9$" is the share of fits in which the posterior probability exceeds 0.9: $P(\rho>1)$ in the first case and $P(\text{c→a}>0.05)$ in the second. Means are across converged fits.

The coupling test is well calibrated. In the no-spillover world, posterior medians of the coding-to-agentic coefficient are small (0.04 to 0.14 across fits) but never zero, as one would expect under a non-negativity constraint. The rule "declare a spillover if $P(\text{c→a}>0.05)>0.9$" fires in none of 13 such data sets with latent compute, and in one of 16 with the running maximum. It fires in every data set from M and S. Point estimates in M and S are shrunk modestly toward zero (0.39–0.45 against a truth of 0.47). The real-data posterior, $P(\text{c→a}>0.05)=0.99$ with median 0.50, therefore passes a rule whose simulated false-positive rate is about zero and whose power is about one.

The explosion test is not calibrated. Its posterior is biased upward in every world. In N, where the truth is 0.93, the mean $P(\rho>1)$ is 0.91 with the running maximum and 0.78 with latent compute. Even with better compute data, $P(\rho>1)>0.9$ occurs in 38% of no-spillover data sets. Two implications follow. A high posterior probability of explosion from this design is *not* evidence of explosion. Conversely, the real-data value of 0.24 lies below the average in both stable worlds. Given that the calibrated bias points upward, it is if anything an overstatement. The calibration therefore weighs against an explosive own-model loop in 2024–2026. It does not prove its absence, because three worlds do not span the space of plausible ones.

Better compute data matter most for the explosion criterion. Replacing the running maximum with latent compute lowers the mean $P(\rho>1)$ from 0.91 to 0.78 in N and from 0.61 to 0.44 in M, and it removes the residual false positives for the coupling. The mechanism behind the remaining bias is one-sided. Under the non-negativity restriction, any acceleration shared by a lab's dimensions that compute does not capture can load only onto non-negative couplings, so the bias always points toward explosion.


# 7. Discussion

## 7.1 Implications for Research

For research on IT value, the model shows how a familiar construct, the complementarity between IT capital and labor, changes character when the artifact supplies its own labor. Complementarity no longer just scales returns. Dimension by dimension, it decides whether a capability can feed a self-reinforcing loop at all, and the network structure decides whether the loop closes. The loop gain $\Gamma$ gives this idea a measurable form. We see three directions for IS research. First, the same structure may describe enterprise settings in which AI tools generate code, data, or models that in turn improve the tools, for instance in software organizations that use AI coding assistants to build internal AI systems. Second, capability measurement deserves more attention as an IS problem. Our results depend less on estimators than on how capabilities and compute are measured, and the unit-invariance result shows that theory can discipline measurement choices. Third, the calibration approach, which tests decision rules on synthetic data that reproduce the real data's gaps, is broadly useful for IS studies that work with short, noisy series of artifact performance.

## 7.2 Implications for Practice and Policy

For AI developers and their investors, the robust empirical finding is a spillover from coding to agentic capability at the lab level. Investments that raise a lab's coding capability appear to accelerate that lab's progress in autonomous task execution, beyond what the lab's compute and industry-wide trends explain. The less robust but policy-relevant finding concerns the explosion criterion. Calibrated evidence does not support the view that the capability network crossed into self-sustaining growth in 2024–2026. Compute continued to matter in its own right. The theory adds a forward-looking point. As data centers run into power constraints, the long-run return to further physical expansion falls toward the return on chip efficiency, and the network multiplier becomes the main lever a developer controls.

For compute governance, the study shows that lab-level compute is both decisive for inference and poorly measured. Training-run records, the most commonly cited source, have an estimated error of more than one order of magnitude as a measure of a lab's compute. Satellite-based capacity data are far more informative. Policies that rely on compute thresholds or reporting would benefit from capacity-based measures, and from disclosure of which developers use which facilities.

## 7.3 Limitations

Several limitations qualify the findings. Latent capability units are standard deviations of the cross-model distribution. The unit-invariance result protects only the sign of the explosion criterion, so magnitudes such as the time to human level would require anchoring the scales, which we do not attempt. The assignment of benchmarks to dimensions is a modeling choice, and benchmark creation and saturation shape the observed frontier. The panel is short (35 months) and small (ten labs), and the most informative labs dominate the evidence. The capacity index omits rented capacity without named users and all three Chinese labs in our sample, and its user assignments are partly hand-coded. Our coding-to-agentic finding is a within-lab association conditional on common shocks and measured compute. Unmeasured lab-specific inputs, such as research talent or data acquisitions correlated with coding capability, could still contribute to it. The calibration covers three worlds and 32 synthetic economies, and the explosive world converged in only a minority of fits. Finally, the theoretical results assume monotone dynamics and non-negative spillovers. Negative spillovers, for example from capacity reallocated between capabilities, would require different tools.

# 8. Conclusion

Whether AI systems are building better AI systems fast enough to sustain their own growth is one of the most consequential questions in technology today. It is also a question about the returns to IT capital. We showed that the answer depends on a network quantity, the effective coupling matrix or equivalently the AI-labor loop gain, in which the complementarity between compute and AI labor determines which capabilities can feed the loop. Once power is capped, chip efficiency sets the long-run pace. Taking the theory to benchmark data requires care at every step: unit-free tests, priors that do not presuppose the answer, cross-lab variation to remove common shocks, better compute measurement, and calibration against known truths. With all of these in place, the evidence supports a coding-to-agentic spillover within labs and does not support an explosive capability loop over 2024–2026. Several more years of data and better lab-level compute series would sharpen both conclusions, and the estimating equation and code are ready for them.

**Use of generative AI.** In accordance with the INFORMS publication ethics policy, the authors disclose that a generative AI system was used to assist with code development, data analysis, and drafting and editing of the manuscript. The authors reviewed, verified, and take full responsibility for all content, analyses, and references.

**Data and code availability.** All data used are publicly available from Epoch AI under a CC BY 4.0 license. Code that reproduces every number, table, and figure will be made available upon publication (and to reviewers upon request through the editor).

# References

Aghion P, Jones BF, Jones CI (2019) Artificial intelligence and economic growth. Agrawal A, Gans J, Goldfarb A, eds. *The Economics of Artificial Intelligence: An Agenda* (University of Chicago Press, Chicago), 237–282.

Berente N, Gu B, Recker J, Santhanam R (2021) Managing artificial intelligence. *MIS Quart.* 45(3):1433–1450.

Berman A, Plemmons RJ (1994) *Nonnegative Matrices in the Mathematical Sciences* (SIAM, Philadelphia).

Bharadwaj AS (2000) A resource-based perspective on information technology capability and firm performance: An empirical investigation. *MIS Quart.* 24(1):169–196.

Brynjolfsson E, Hitt L (1996) Paradox lost? Firm-level evidence on the returns to information systems spending. *Management Sci.* 42(4):541–558.

Brynjolfsson E, Rock D, Syverson C (2021) The productivity J-curve: How intangibles complement general purpose technologies. *Amer. Econom. J. Macroeconom.* 13(1):333–372.

Burnell R, Hao H, Conway ARA, Hernández-Orallo J (2023) Revealing the structure of language model capabilities. Preprint, arXiv:2306.10062.

Davidson T (2023) What a compute-centric framework says about takeoff speeds. Report, Open Philanthropy.

Davidson T (2025) Will compute bottlenecks prevent a software intelligence explosion? Report, Forethought.

Davidson T, Houlden T (2025) How quick and big would a software intelligence explosion be? Report, Forethought.

Davidson T, Halperin B, Houlden T, Korinek A (2026) When does automating AI research produce explosive growth? Feedback loops in innovation networks. NBER Working Paper 35155.

Epoch AI (2026a) Benchmarking hub. Accessed December 2026, https://epoch.ai/benchmarks.

Epoch AI (2026b) Frontier data centers hub. Accessed December 2026, https://epoch.ai/data/data-centers.

Epoch AI (2026c) Data on AI models. Accessed December 2026, https://epoch.ai/data.

Erdil E, Besiroglu T (2023) Explosive growth from AI automation: A review of the arguments. Preprint, arXiv:2309.11690.

Erdil E, Besiroglu T, Ho A (2024) Do the returns to software R&D point towards a singularity? Report, Epoch AI.

Gelman A, Simpson D, Betancourt M (2017) The prior can often only be understood in the context of the likelihood. *Entropy* 19(10):555.

Ho A, et al. (2025) A Rosetta Stone for AI benchmarks. Preprint, arXiv:2512.00193.

Hoffman MD, Gelman A (2014) The No-U-Turn sampler: Adaptively setting path lengths in Hamiltonian Monte Carlo. *J. Machine Learn. Res.* 15:1593–1623.

Hoffmann J, et al. (2022) Training compute-optimal large language models. Preprint, arXiv:2203.15556.

Jones CI (1995) R&D-based models of economic growth. *J. Political Econom.* 103(4):759–784.

Jones CI (2026) A.I., automation, and explosive growth: A condition for finite-time blow-up. Research note, Stanford University.

Kaplan J, et al. (2020) Scaling laws for neural language models. Preprint, arXiv:2001.08361.

Liu E, Ma S (2021) Innovation networks and R&D allocation. NBER Working Paper 29607.

Melville N, Kraemer K, Gurbaxani V (2004) Information technology and organizational performance: An integrative model of IT business value. *MIS Quart.* 28(2):283–322.

METR (2025) How does time horizon vary across domains? Blog post, July 14, https://metr.org.

Nickell S (1981) Biases in dynamic models with fixed effects. *Econometrica* 49(6):1417–1426.

Phan D, Pradhan N, Jankowiak M (2019) Composable effects for flexible and accelerated probabilistic programming in NumPyro. Preprint, arXiv:1912.11554.

Ruan Y, Maddison CJ, Hashimoto T (2024) Observational scaling laws and the predictability of language model performance. *Adv. Neural Inform. Processing Systems* 37.

Santos Silva JMC, Tenreyro S (2006) The log of gravity. *Rev. Econom. Statist.* 88(4):641–658.

Sevilla J, Heim L, Ho A, Besiroglu T, Hobbhahn M, Villalobos P (2022) Compute trends across three eras of machine learning. *Proc. Internat. Joint Conf. Neural Networks* (IEEE), 1–8.

Talts S, Betancourt M, Simpson D, Vehtari A, Gelman A (2018) Validating Bayesian inference algorithms with simulation-based calibration. Preprint, arXiv:1804.06788.

Tambe P, Hitt LM (2012) The productivity of information technology investments: New evidence from IT labor data. *Inform. Systems Res.* 23(3):599–617.

Trammell P, Korinek A (2023) Economic growth under transformative AI. NBER Working Paper 31815.

Varga RS (2000) *Matrix Iterative Analysis*, 2nd ed. (Springer, Berlin).

Vehtari A, Gelman A, Simpson D, Carpenter B, Bürkner PC (2021) Rank-normalization, folding, and localization: An improved $\hat R$ for assessing convergence of MCMC. *Bayesian Anal.* 16(2):667–718.

Whitfill P, Wu C (2025) Will compute bottlenecks prevent an intelligence explosion? Preprint, arXiv:2507.23181.
