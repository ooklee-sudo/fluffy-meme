---
title: "Does AI Build Better AI? Compute, Capability Spillovers, and the Limits of Recursive Self-Improvement"
subtitle: "Manuscript submitted to *Information Systems Research* (Research Article)"
---

**Abstract.** Frontier AI developers are investing in computing infrastructure on the premise that AI systems will increasingly help build their successors. We study this premise as a question about the returns to IT capital when the IT artifact contributes to its own production. We model AI capability as a vector whose components (coding, mathematics, knowledge, agentic task execution, visual-spatial reasoning) grow through mutual spillovers, compute, and AI research labor that scales with the systems' own coding ability. The model yields a single network criterion for self-sustaining growth. Whether compute and AI labor are complements or substitutes in each capability dimension determines whether that dimension feeds the loop. Once power is capped, long-run growth is pinned to chip energy efficiency. We derive an estimating equation whose explosion test does not depend on the arbitrary units of benchmark scores and take it to 4,330 benchmark results for 943 models. Frontier-level estimates suggest supercritical growth, but simulations show that 28 months of data cannot separate spillovers from a common compute trend. We therefore build a ten-lab panel. Month effects absorb common shocks, and a hierarchical Bayesian model propagates measurement error. Lab compute combines satellite-based data-center capacity with training-run records. In a calibration study on 32 synthetic economies, the resulting test for a coding-to-agentic spillover has a false-positive rate near zero and power near one. The real data pass it, with a posterior median of 0.50. The explosion criterion is biased upward in every simulated world, yet its real-data posterior probability is only 0.24.

**Keywords:** artificial intelligence; IT investment; compute; recursive self-improvement; capability measurement; Bayesian panel models; economics of IS

\newpage

# 1. Introduction

The largest AI developers now spend tens of billions of dollars a year on data centers, chips, and the power to run them. Much of the case for these outlays rests on a feedback argument. Better models write better code. Better code, run on more compute, produces better models. If that loop is strong enough, each dollar of compute buys not only a more capable system but a faster rate of improvement. The industry often calls this *recursive self-improvement*. The idea underlies both the most optimistic investment theses and some of the most pessimistic risk scenarios, and it is increasingly cited in corporate disclosures, investor communications, and policy debates about the governance of advanced AI.

Despite its prominence, the argument has rarely been stated precisely enough to be tested. It usually comes in one of two forms. In the first, AI capability is a single number, and the question is whether its returns to itself exceed one. In the second, the argument is a narrative about particular milestones: once AI can write production code, it will automate machine-learning research, which will in turn accelerate everything else. Neither form says what data would confirm or refute it. The scalar version ignores the obvious fact that AI systems are much better at some things than others, and that progress in one area need not carry over to another. The narrative version identifies a specific channel, from coding to everything else, but gives no way to measure its strength or to separate it from the many other reasons capabilities have grown together.

For information systems research, the argument is a familiar question in unfamiliar form. IS scholars have spent three decades asking when and how investments in IT capital pay off. They have studied the productivity of IT spending (Brynjolfsson and Hitt 1996, Tambe and Hitt 2012), the complementary assets that IT requires (Melville et al. 2004, Brynjolfsson et al. 2021), and the capabilities through which firms turn IT into performance (Bharadwaj 2000). Frontier AI pushes this agenda to an extreme case. The IT artifact is itself an input into producing the next generation of the artifact, and the complement that matters most, skilled research labor, is increasingly supplied by the artifact. Berente et al. (2021) argue that AI differs from earlier IT because it learns and acts autonomously. The feedback loop studied here is perhaps the sharpest economic expression of that difference. Yet we know of no IS work that models how one AI capability feeds the growth of another, or that tries to measure such feedback in data.

This paper addresses two research questions. First, *under what conditions does investment in compute make AI capability growth self-sustaining, and what role does the complementarity between compute and AI research labor play?* Second, *can the capability feedback loop be detected in observed data on frontier AI developers, and how much can current data tell us?*

On the first question we build a model in which AI capability is a vector, not a scalar. Each dimension grows with its own level, with spillovers from other dimensions, and with research input. Research input combines compute with AI research labor through a constant-elasticity-of-substitution (CES) aggregate whose elasticity may differ by dimension. AI research labor, in turn, is the product of the systems' research ability and the compute on which they run, so the artifact supplies its own complement. The model delivers a single network criterion. Growth with fixed compute explodes in finite time when the spectral radius of an effective coupling matrix exceeds one (Theorem 1). AI labor enters this matrix only in dimensions where compute and labor are substitutes, so complementarity determines which parts of the capability network can sustain the loop. When the spillover network alone is subcritical, the criterion collapses to a scalar loop gain with a direct reading: the feedback a marginal unit of AI research labor exerts on itself through the network (Proposition 2). With growing compute the model has a balanced growth path. If data-center power is capped, the long-run growth rate is bounded by the growth of chip energy efficiency (Theorem 3), which separates the roles of building data centers and designing chips. We also give an exact condition under which every capability dimension eventually surpasses a human benchmark (Theorem 4). The condition is the absence of a "partial trap," a set of dimensions that stays below human level however capable the system becomes elsewhere.

On the second question, the model yields an estimating equation, linear in log growth rates. Its explosion test is invariant to the arbitrary, dimension-specific units of benchmark-based capability scores (Proposition 5). We construct capability series for five dimensions from the Epoch AI Benchmarking Hub (56 benchmarks, 943 models, 4,330 results) and estimate the coupling matrix. The industry-frontier estimate looks supercritical: the dominant eigenvalue is 1.24, and the strongest spillover runs from coding to agentic capability. A Monte Carlo study shows that this reading is not warranted. With 28 months of data, a world with no spillovers and a common, compute-driven acceleration produces the same estimates 97% of the time.

The main empirical contribution is to show how far one can get anyway. We make three moves. First, a hierarchical Bayesian state-space model estimates measurement and dynamics jointly, using every model release rather than only frontier-setting ones. In building it we found that a prior that looks weakly informative entry by entry puts 99.99% of its mass on explosion. We therefore construct a prior that is neutral about the quantity of interest. Second, we move from the industry frontier to a panel of ten labs. Month effects absorb any common shock, so the coupling matrix is identified from differences across labs within a month. That is the within-lab, own-model channel the recursive self-improvement argument is about. Third, because lab-level compute turns out to be the weak link, we build a new lab compute measure. It combines satellite-based data-center capacity timelines with training-run records in a latent-compute model. We then calibrate the full pipeline on 32 synthetic economies that reproduce the real data's gaps.

The results separate what current data can and cannot tell us. A decision rule for the coding-to-agentic spillover never fires in the no-spillover simulations and always fires when the spillover is present. The real data pass it decisively, with a posterior median of 0.50 and a posterior probability of 0.99 that the coefficient exceeds 0.05. The explosion criterion behaves differently. Its posterior is biased upward in every simulated world, so a high posterior probability of explosion would not be evidence of one. The real-data posterior probability is only 0.24, below the average in both stable worlds we simulate. Read through the calibration, the evidence favors a coupled but subcritical capability network over 2024–2026.

The paper contributes to IS research in three ways. Theoretically, it extends the IT-capital and complementarity view of IT value to a setting in which the artifact supplies its own complementary labor. It shows that the substitutability of compute and AI labor, dimension by dimension, determines whether investment in IT capital can produce self-sustaining capability growth. Methodologically, it offers a unit-free way to test feedback among multidimensional capability measures, a diagnostic for priors on network criteria, and a calibrated Bayesian panel design that other IS researchers can adapt to settings with short, noisy series of artifact performance. Empirically, it provides, to our knowledge, the first lab-level estimates of dynamic spillovers between AI capabilities, together with an honest account of their limits. The findings also matter for practice. They speak to how AI developers and their investors should think about the marginal value of compute versus capability-specific investments, and to the design of compute measurement for AI governance.

The rest of the paper is organized as follows. Section 2 reviews related work in IS and economics. Section 3 presents the model and its main results, with a numerical illustration. Section 4 describes the data and the construction of capability and compute measures. Section 5 sets out the empirical strategy, and Section 6 reports the results, including simulation evidence on what each estimator can identify. Section 7 discusses alternative explanations and robustness. Section 8 draws out implications for research, practice, and policy and states the limitations. Section 9 concludes. Proofs, data details, and additional estimates are in the online appendix.

# 2. Related Literature

## 2.1 IT Capital, Complementarities, and the Value of IT

A central finding of IS research is that the returns to IT depend on complements. Firm-level studies resolved the productivity paradox by showing substantial returns to IT capital once measurement improved (Brynjolfsson and Hitt 1996). Later work traced those returns to IT labor and skills (Tambe and Hitt 2012) and to organizational and intangible complements (Melville et al. 2004, Brynjolfsson et al. 2021). The resource-based view frames IT capability as a combination of infrastructure, human skills, and intangibles (Bharadwaj 2000). A common thread is that IT capital alone rarely explains performance. What matters is how capital combines with the people and practices that put it to use, and how substitutable those inputs are.

Our model inherits this logic but changes one premise. Compute is IT capital, AI research labor is the complement, and the elasticity of substitution between them governs returns. The new feature is that the complement is produced by the capital good's own output: AI research labor is the AI system's coding ability multiplied by the compute it runs on. Complementarity therefore becomes a property of a dynamic network rather than of a static production function. In the classic setting, a firm that lacks skilled IT staff earns low returns on its IT investment, and it must hire or train staff to raise them. In ours, a lab whose models lack research ability earns low returns on compute, but the compute itself, by improving the models, can create the missing complement. Whether this happens depends on whether compute and AI labor are substitutes in the capability dimensions that matter, which is exactly the elasticity that IT-value research has always cared about.

The intangible-capital view of Brynjolfsson et al. (2021) is also relevant. They argue that general-purpose technologies require large complementary investments that are poorly measured, producing a "J-curve" in measured productivity. AI capabilities are a striking example of hard-to-measure intangible capital: they are embodied in model weights, are assessed only through benchmarks of uncertain validity, and have no natural units. Our measurement results can be read as a way to draw inferences about the dynamics of such capital without first solving the problem of its units.

## 2.2 AI as an Object of IS Research

Berente et al. (2021) characterize AI by autonomy, learning, and inscrutability and call for research on how these features change the management of IT. Most IS work on AI studies its use and consequences in organizations: how algorithms are adopted, how they affect work and decisions, and how they should be governed. We study an upstream question: how AI capabilities themselves evolve as AI systems are applied to AI development. This matters for organizations downstream, because the pace and profile of capability growth shape which tasks AI can take over and when. A capability network with a strong coding-to-agentic link, for instance, implies that progress in software automation will spill quickly into autonomous task execution. Managers planning for agentic AI in their own organizations should then watch coding benchmarks as a leading indicator.

The question is also of interest because AI developers are themselves IT-intensive organizations whose main production input, compute, is IT capital. The investment decisions of these firms, and of the cloud providers and chip makers who supply them, are among the largest IT investment decisions ever made. Understanding the returns to those investments is squarely within the scope of the IS discipline, even if the "organizations" in question look unusual.

## 2.3 Economic Models of AI-Driven Growth

Economists have long modeled whether automating research can produce explosive growth. Aghion et al. (2019) show in task-based models that Baumol-type bottlenecks can prevent singularities unless essential tasks are automated, and Jones (2026) gives a corrected condition for finite-time blow-up. Semi-endogenous growth models (Jones 1995) underlie estimates of the returns to AI software research (Erdil et al. 2024) and models of software-driven takeoff (Davidson 2023, Davidson and Houlden 2025); surveys include Erdil and Besiroglu (2023) and Trammell and Korinek (2023). Whitfill and Wu (2025) show that whether compute bottlenecks prevent an explosion depends on the elasticity of substitution between compute and research labor, and Davidson (2025) questions how well economy-wide elasticity estimates transfer to AI research. Liu and Ma (2021) show that the spectral radius of an innovation network separates endogenous from semi-endogenous growth. Davidson et al. (2026) extend the idea to finite-time explosion in networks with automated research and exogenous research effort.

Our theory is closest to Davidson et al. (2026), and we are careful about what is and is not new. Their spectral criterion and balanced growth path correspond to our Theorem 1 and Theorem 3 in the special case without the AI-labor channel; Remark A1 in Online Appendix A shows that the criteria coincide. What we add is the endogenous labor channel with dimension-specific CES regimes. That channel nests the one-dimensional conditions of Whitfill and Wu (2025) and yields the scalar loop gain. We also add the power-cap bound, the partial-trap characterization of surpassing human level in all dimensions, and the measurement results that make the theory testable on benchmark data. The economics literature has, with few exceptions, calibrated these models rather than estimated them. Our empirical work is a step toward estimation, and it shows how much care the step requires.

## 2.4 Measuring AI Capabilities

Work on the structure of language-model capabilities is largely cross-sectional. Principal components of benchmark scores (Ruan et al. 2024) and factor analyses (Burnell et al. 2023) find a small number of dimensions. Ho et al. (2025) build a unidimensional item-response index across benchmarks, and METR (2025) compares time-horizon growth across domains. Scaling-law research relates capability to compute (Kaplan et al. 2020, Hoffmann et al. 2022), and Sevilla et al. (2022) document the growth of training compute. None of these studies estimates how the *level* of one capability affects the *growth* of another, which is the object our theory needs.

Two features of this literature shape our approach. First, benchmarks saturate and are replaced, so any single benchmark covers only a short window, and capability series must be stitched together from overlapping benchmarks through a latent-variable model. Second, benchmark scores have no common units across dimensions: a one-point gain on a coding benchmark is not comparable to a one-point gain on a mathematics benchmark. Any test of cross-dimension feedback must therefore be robust to the choice of units, which motivates our Proposition 5.

# 3. Model

## 3.1 Setup

Let $x(t)\in\mathbb R^d_{>0}$ be a vector of capabilities, with logs $u=\ln x$. Dimension 1 is AI research ability, the capability that lets AI systems do the work of improving AI; in our data its closest proxy is coding. Compute is $K(t)$. AI research labor is
$$L(t)=x_1(t)\,K(t),$$
research ability times the compute on which automated researchers run. We follow Whitfill and Wu (2025) in treating human research labor as small relative to automated labor in the regime of interest. Each capability evolves as
$$\dot x_i=\theta_i\,x_i^{\phi_i}\prod_{j\neq i}x_j^{a_{ij}}\,F_i(K,L)^{\lambda_i},\qquad F_i(K,L)=\big(\gamma_iK^{\rho_i}+(1-\gamma_i)L^{\rho_i}\big)^{1/\rho_i},\tag{1}$$
with $\rho_i=(\sigma_i-1)/\sigma_i$ and the Cobb–Douglas limit at $\sigma_i=1$. The matrix $A=(a_{ij})$, with $a_{ii}=\phi_i$, collects own returns and spillovers; we assume $A\ge0$, $\theta_i>0$, $\lambda_i\in(0,1]$, and $\gamma_i\in(0,1)$.

Each term has a natural interpretation. The own-return parameter $\phi_i$ captures the "standing on shoulders" effect within a dimension: a better coding model is a better starting point for the next coding model. The spillover $a_{ij}$ captures transfer across dimensions: stronger coding ability may make it easier to build agents that operate software, and stronger mathematics may help with formal reasoning in code. The research input $F_i$ captures the resources devoted to improving dimension $i$, and $\lambda_i$ measures diminishing returns to those resources. The weight $\gamma_i$ measures how much of research in dimension $i$ is compute-bound experimentation rather than labor-intensive design.

The elasticity $\sigma_i$ is the IS-relevant parameter. It records whether, in dimension $i$, more automated researchers can substitute for compute ($\sigma_i>1$) or are held back by it ($\sigma_i<1$). When $\sigma_i<1$, adding researchers without adding compute eventually yields nothing, because every new idea must be tested in experiments that need compute. When $\sigma_i>1$, researchers can work around compute limits, for instance by designing better experiments or by reasoning more carefully about which experiments to run. Let $s_i$ be $0$, $1-\gamma_i$, or $1$ as $\sigma_i$ is below, equal to, or above one, and define the *effective coupling matrix*
$$\bar A=A+(\lambda\circ s)\,e_1^\top.\tag{2}$$
The rank-one term adds $s_i\lambda_i$ to the first column: it is the channel through which research ability supplies labor to dimension $i$. Along any solution, (1) can be written as
$$\dot u_i=\theta_i\,\psi_i(t)\,K^{\lambda_i}\exp\big(((\bar A-I)u)_i\big),\tag{3}$$
where $\psi_i(t)$ is bounded between positive constants (Lemma A1 in Online Appendix A). Complementary dimensions thus receive no feedback from AI labor, because their research input is capped by compute. Substitutable dimensions receive the full exponent $\lambda_i$. Equation (3) is the workhorse of both the theory and the empirics: it shows that, up to bounded factors, the log of each growth rate is linear in log capabilities, with slope matrix $\bar A-I$.

## 3.2 When Is Growth Self-Sustaining?

**Theorem 1.** *Let $K$ be constant and $\bar A$ irreducible. (i) If $\rho(\bar A)>1$, capability (in the sense of a weighted geometric mean with weights given by the left Perron vector of $\bar A$) diverges in finite time. (ii) If $\rho(\bar A)<1$, every capability is bounded by a polynomial in $t$.*

Part (i) follows from Jensen's inequality applied to the Perron-weighted mean of (3), and part (ii) from a Dini-derivative bound along the right Perron vector; proofs are in Online Appendix A. Davidson et al. (2026) show, for the case without the labor channel, that all components then diverge together. For $d=1$ the theorem reproduces the conditions of Whitfill and Wu (2025): explosion requires $\phi>1$ if $\sigma<1$, $\phi+(1-\gamma)\lambda>1$ if $\sigma=1$, and $\phi+\lambda>1$ if $\sigma>1$.

The theorem has a simple intuition. In logs, each capability's growth rate depends on a weighted sum of all capabilities. If the weights are large enough that a proportional increase in all capabilities raises growth rates by more than in proportion, the system feeds on itself and accelerates without bound, even with fixed hardware. The spectral radius is the right summary of "large enough" because it measures how much the network amplifies a disturbance along its most responsive direction.

The next result gives the criterion an interpretation that managers and policymakers can use.

**Proposition 2 (AI-labor loop gain).** *Suppose $\rho(A)<1$ and $\bar A$ is irreducible, and let $\Gamma=e_1^\top(I-A)^{-1}(\lambda\circ s)$. Then $\rho(\bar A)<1$ if $\Gamma<1$ and $\rho(\bar A)>1$ if $\Gamma>1$.*

The vector $(I-A)^{-1}(\lambda\circ s)$ is the long-run response of every capability to a unit increase in AI research labor, propagated through the spillover network. Its first element, $\Gamma$, is the resulting feedback on research ability itself. Self-sustaining growth with fixed hardware occurs when this loop gain exceeds one. Two implications stand out. First, "hardware is the binding constraint" is a statement about the whole network, not about a single elasticity. A single substitutable dimension with a strong path back to research ability can push $\Gamma$ above one even if compute and labor are complements elsewhere. Second, complementary dimensions still matter: they cannot receive AI labor directly, but they act as conduits through $A$.

## 3.3 A Numerical Illustration

A two-dimensional example makes these points concrete. Let dimension 1 be coding (research ability) and dimension 2 agentic capability, with
$$A=\begin{pmatrix}0.5&0.1\\0.4&0.6\end{pmatrix},\qquad\lambda=(0.5,\,0.5).$$
Own returns are below one in both dimensions, coding spills strongly into agentic capability ($a_{21}=0.4$), and agentic capability spills weakly back into coding ($a_{12}=0.1$). The spillover network alone is subcritical, with $\rho(A)=0.76$. Table 1 shows how the outcome depends on which dimensions have compute and AI labor as substitutes.

**Table 1.** Loop gain and explosion criterion in the two-dimensional example

| Substitutable dimensions ($\sigma_i>1$) | $\Gamma$ | $\rho(\bar A)$ | Fixed-compute outcome |
|---|---:|---:|---|
| None (compute bottleneck everywhere) | 0.00 | 0.76 | Polynomial growth |
| Agentic only | 0.31 | 0.85 | Polynomial growth |
| Both Cobb–Douglas ($\sigma_i=1$, $\gamma_i=0.5$) | 0.78 | 0.94 | Polynomial growth |
| Coding only | 1.25 | 1.08 | Finite-time explosion |
| Both | 1.56 | 1.16 | Finite-time explosion |

*Notes.* $\Gamma=e_1^\top(I-A)^{-1}(\lambda\circ s)$; $\rho(\bar A)$ is the spectral radius of the effective coupling matrix (2).

Three lessons follow. First, the location of substitutability matters more than its extent. Substitutability in coding alone produces an explosion, whereas substitutability in agentic capability alone does not, because AI labor that improves agentic capability returns to research ability only through the weak spillover $a_{12}=0.1$. If that spillover were zero, the loop gain from agentic-only substitutability would be exactly zero. Second, Proposition 2 holds as stated: in every row $\Gamma$ and $\rho(\bar A)$ lie on the same side of one. Third, moderate substitutability everywhere (the Cobb–Douglas row) can leave the system just below criticality, so small changes in parameters can tip it over. This sensitivity is one reason an empirical test is valuable.

The example also illustrates Theorem 3 below. With all dimensions complementary and compute growing at rate $\kappa$, the balanced growth rates are $g=(I-\bar A)^{-1}\lambda\kappa=(1.56,\,2.81)\kappa$. Compute growth alone would contribute $0.5\kappa$ to each dimension; the network multiplies this threefold for coding and more than fivefold for agentic capability, which benefits from both its own compute and its spillover from coding.

## 3.4 Growing Compute and the Power Cap

**Theorem 3.** *Let $K(t)=K_0e^{\kappa t}$ and $\rho(\bar A)<1$. System (3) has a balanced growth path with growth vector $g=(I-\bar A)^{-1}\lambda\kappa\ge0$. If compute is the product of power and energy efficiency, $K=P\eta$, and power is bounded, then long-run compute growth is at most the growth rate $g_\eta$ of energy efficiency, and long-run capability growth is at most $(I-\bar A)^{-1}\lambda g_\eta$.*

The theorem separates two levers that public discussion often conflates. Building data centers raises $P$ and can make compute grow faster than chip efficiency, but only until power binds. After that, chip design (through $g_\eta$) and the network multiplier $(I-\bar A)^{-1}$ alone set the long-run pace. For a developer weighing data-center expansion against investments that strengthen spillovers, such as better coding tools that feed agentic capability, the multiplier makes the trade-off explicit. In the numerical example, raising the coding-to-agentic spillover changes the long-run growth of agentic capability for any given compute growth, whereas additional data centers change it only for as long as power remains available.

The power cap is not hypothetical. Large training clusters now require hundreds of megawatts to gigawatts of power, and grid connection, generation, and transmission constraints increasingly determine where and how fast data centers can be built. The theorem implies that, as these constraints bind, the economics of AI capability growth will shift from the economics of construction to the economics of semiconductor design and of the capability network itself.

## 3.5 Surpassing Human Level in Every Dimension

Organizations care less about explosion than about when AI matches people across the tasks they need. Let $h$ be a human benchmark and consider a monotone generation map $x_{n+1}=\mathcal F(x_n)$ with $\mathcal F(x_0)\ge x_0$. A *partial trap* is a set of dimensions $J$ and a ceiling $c_J$, with $c_i\le h_i$ for some $i\in J$, such that $\mathcal F_J(c_J,y_{-J})\le c_J$ for every value $y_{-J}$ of the other dimensions.

**Theorem 4.** *Capabilities exceed $h$ in every dimension after finitely many generations if and only if no partial trap exists.*

The theorem replaces the familiar fixed-point argument with a bottleneck that survives unlimited capability elsewhere. Explosive growth in research ability guarantees human-level performance everywhere only if no dimension, such as physical manipulation limited by real-world experimentation, is capped below $h$ independently of the others. On the balanced growth path the time to surpass $h$ in all dimensions is governed by the slowest dimension. The first dimension to pass human level therefore says little about the last. For organizations planning around AI, this means that rapid progress in the most visible capabilities, such as coding, is weak evidence about the timing of progress in capabilities that depend on physical experimentation, tacit knowledge, or data that cannot be generated by the AI system itself.

## 3.6 From Theory to Data

**Proposition 5.** *(a) Taking logs of (3) gives*
$$\ln\dot u_i(t)=c_i+\big((\bar A-I)u(t)\big)_i+\lambda_i\ln K(t)+\varepsilon_i(t).\tag{4}$$
*(b) If capabilities are observed only up to dimension-specific positive affine transformations, (4) holds on the observed scales with slope matrix $(\bar A-I)S$ for an unknown positive diagonal $S$. If $B=\bar A-I$ has non-negative off-diagonal entries, $B$ and $BS$ have spectral abscissae of the same sign, so the test $\rho(\bar A)\gtrless1$ is identified from scores in arbitrary units.*

Proposition 5 does two things for the empirical work. It tells us that the compute term is part of the estimating equation, not an optional control. Omitting it attributes compute-driven acceleration common to all capabilities to spillovers between them. And it turns the non-negativity of spillovers, a substantive assumption of the theory, into the condition that makes the explosion test meaningful on benchmark scales. Benchmark-based capability measures have no natural units, so this invariance is what allows the model to be confronted with data at all.

The proposition also clarifies what cannot be learned without anchoring units. The *sign* of the explosion criterion is identified, but its *magnitude*, the balanced growth rates, and the time to human level depend on $S$. Statements such as "AI will match human researchers in $n$ years" therefore require an external anchor for each dimension's scale, which benchmark data alone do not provide. We restrict our empirical claims accordingly.

# 4. Data and Measurement

## 4.1 Capability Measures

We use the Epoch AI Benchmarking Hub (Epoch AI 2026a), retrieved in December 2026. We assign 56 benchmarks to five capability dimensions by content: coding (13 benchmarks, including SWE-bench Verified, Terminal-Bench, Cybench, and METR time horizons), mathematics (9, including GSM8K, MATH level 5, and FrontierMath), knowledge and scientific reasoning (18, including GPQA Diamond, MMLU, and SimpleQA), agentic task execution (10, including OSWorld, The Agent Company, and GDPval), and visual-spatial reasoning (6, including ARC-AGI). Three benchmarks with ambiguous content are excluded. For each model and benchmark we keep the best reported setting, normalize the score between the benchmark's random baseline and ceiling, clip to $[0.01,0.99]$, and take logits. This gives 4,330 model-benchmark results for 943 models.

The choice of five dimensions balances two concerns. Finer dimensions would better match the theory's notion of distinct capabilities, but each would be measured by fewer benchmarks over shorter windows. Coarser dimensions would be better measured but would hide the cross-dimension spillovers we want to study. The five dimensions we use correspond to distinctions that AI developers themselves draw in model documentation, and each has at least six benchmarks with substantial overlap in time.

We fit a dimension-restricted two-parameter latent model,
$$\operatorname{logit}p_{mb}=a_b\,\vartheta_{m,d(b)}+c_b+e_{mb},$$
in which each benchmark loads on the dimension it was assigned to, with discrimination $a_b$ and difficulty $c_b$. Each dimension is standardized over the models observed in it. The model fits well (logit RMSE 0.36, $R^2=0.965$). It is the multidimensional analogue of the unidimensional index of Ho et al. (2025), with the factor structure fixed by content rather than estimated. Because benchmarks overlap in the models they evaluate, the latent model links saturated older benchmarks with newer, harder ones, producing continuous capability series even as individual benchmarks come and go.

Industry frontier series take, for each dimension and month, the highest $\vartheta$ among models released by then with at least two results in that dimension (Figure 1). All five series exist from August 2024 to November 2026, giving 28 monthly observations. The series rise in all five dimensions, but at different rates and with different timing. Coding and agentic capability show the steepest gains, which is consistent with the industry's emphasis on software engineering and agents over this period.

![**Figure 1.** Frontier latent capability by dimension, August 2024 to November 2026. Units are standard deviations of the cross-model distribution in each dimension.](figs/fig1_frontier.png)

## 4.2 Lab Assignment and Lab Compute

We assign models to ten developers: OpenAI, Anthropic, Google DeepMind, Alibaba, DeepSeek, Meta, xAI, Mistral AI, Moonshot, and Z.ai. Together they account for 3,544 benchmark results on 743 models released between January 2024 and November 2026. The ten labs include U.S., European, and Chinese developers, both closed and open-weight, and differ widely in their release frequency and in the number of benchmarks on which their models are evaluated.

Lab compute is hard to observe, and measuring it turned out to be central to the analysis. Developers rarely disclose the compute they own or rent, and what they do disclose is not comparable across firms. We use two independent sources. The first is training-run records from Epoch AI's database of notable models (Epoch AI 2026c), which report the estimated training compute of individual models. These records are sparse: over the window, OpenAI has 5 records, Anthropic 2, xAI 4, and Mistral AI 3, while Alibaba has 53 and Google DeepMind 34. The largest-run series stays flat for a year or more for several labs. Training runs also measure something different from a lab's compute stock: a lab with a large cluster may publish a small model, and a lab may train on rented capacity.

The second source is the Epoch AI Frontier Data Centers hub (Epoch AI 2026b), which reconstructs the build-out of large AI data centers from satellite imagery, permits, and company disclosures. It gives dated capacity in H100-equivalents and lists each site's users. We assign each site's capacity in equal shares to its users and sum across sites. Because users are recorded as of the present, two time-varying assignments for xAI's Colossus sites are hand-coded from the sources in the data set; Online Appendix B gives details. The resulting capacity index covers six labs (OpenAI, Google DeepMind, Meta, and xAI for most of the window; Anthropic from mid-2025; Alibaba and Mistral AI briefly) and none of DeepSeek, Moonshot, or Z.ai. Section 5.4 combines the two sources in a latent-compute model (Figure 2).

![**Figure 2.** Lab compute. Left: capacity index from frontier data-center timelines ($\log_{10}$ H100-equivalents in use). Right: posterior median and 90% band of latent compute, combining the capacity index with training-run records.](figs/fig6_compute.png)

The satellite-based capacity data are, to our knowledge, new to empirical work on AI development. They illustrate a broader point for IS research: physical IT infrastructure leaves traces that can be measured from outside the firm, and such traces can substitute for disclosures that firms are unwilling or unable to make.

# 5. Empirical Strategy

## 5.1 Industry-Frontier Estimator

Equation (4) is first estimated on the monthly industry frontier with a three-month forward difference,
$$\mathbb E\big[\vartheta_i(t+3)-\vartheta_i(t)\mid\vartheta(t)\big]=\exp\Big(c_i+\sum_jB_{ij}\vartheta_j(t)+\tau_it\Big),$$
where the linear trend $\tau_it$ stands in for $\lambda_i\ln K(t)$ under exponential compute growth. Running-maximum frontiers produce many zero increments, which Poisson pseudo-maximum likelihood (PPML) handles consistently, needing only the conditional mean to be correct (Santos Silva and Tenreyro 2006). We impose $B_{ij}\ge0$ for $i\neq j$, as Proposition 5 requires, add an $L_2$ penalty (weight 1) on slopes, and compute moving-block bootstrap intervals (block length six months, 1,000 replications). With 25 usable observations per equation and seven parameters, both the penalty and the constraint are essential, and we report how much each matters.

## 5.2 The Identification Problem

A common acceleration in all dimensions, for example from compute growth faster than the linear trend allows, raises every dimension's growth when every dimension's level is high. Over a short sample this pattern is hard to tell apart from spillovers. The problem is not specific to our estimator. It arises whenever capability levels trend together and an unobserved common factor also trends, which is the normal situation in a rapidly growing industry. We assess the problem directly by simulation (Section 6.2). The rest of the strategy is designed around it.

## 5.3 Hierarchical Bayesian State-Space Model

The frontier estimator has three weaknesses beyond the identification problem. It discards every release that does not set a new record. Its running-maximum series are step functions with many zero increments. And its bootstrap treats estimated capabilities as data, so measurement error does not reach the interval for $B$. We therefore estimate measurement and dynamics jointly. Each producer $l$ has a continuous latent capability stock $u_{l,t}\in\mathbb R^5$ that evolves as
$$u_{l,t+1}=u_{l,t}+g_{l,t},\qquad\ln g_{l,t,i}=c_i+\gamma_{l,i}+\tau_{t,i}+\sum_jB_{ij}u_{l,t,j}+\lambda_ik_{l,t}+s_i\varepsilon_{l,t,i}.\tag{5}$$
A model released by $l$ in month $t$ sits below the stock by an exponentially distributed gap, $\vartheta_{m,d}=u_{l,t,d}-\delta_{m,d}$, so the stock is the upper envelope of a producer's releases. This captures the fact that labs release smaller and cheaper models alongside their flagship models. Each benchmark result is a noisy linear function of $\vartheta$, $y_{mb}\sim N(a_b\vartheta_{m,d(b)}+c_b,\sigma^2_{d(b)})$, with the benchmark parameters given informative priors centered on the first-stage estimates to fix units. In the *industry* version there is a single producer, $\gamma\equiv0$, $k\equiv0$, and $\tau_{t,i}=\kappa_it$; it uses 3,824 results on 847 models released from January 2024. We sample with the No-U-Turn sampler (Hoffman and Gelman 2014) in NumPyro (Phan et al. 2019), with four chains of 1,000 warm-up and 1,000 retained draws, and monitor convergence with the rank-normalized $\hat R$ (Vehtari et al. 2021).

The prior on $B$ needs care. The natural "weakly informative" choice, $B_{ii}\sim N(0,0.5^2)$ and half-normal off-diagonals with scale 0.3, implies a prior probability of 0.9999 that $\rho(I+B)>1$, with a prior 90% interval of 1.62–2.59. The reason is that the Perron root of a non-negative matrix rises with every off-diagonal entry, and twenty small non-negative couplings add up. This is an instance of the general point that a prior can only be understood together with the quantity it is used to infer (Gelman et al. 2017). The point is easy to miss: each entry of the diffuse prior looks innocuous, and a researcher who checked only marginal priors would not notice that the prior has already answered the research question. We use an *eigenvalue-neutral* hierarchical prior instead. Diagonal entries share a common mean, $B_{ii}=m+0.15z_i$ with $m\sim N(-0.33,0.3^2)$. Off-diagonal entries share a common scale, $B_{ij}=s_{\text{off}}|z_{ij}|$ with $s_{\text{off}}\sim\text{HalfNormal}(0.1)$. This prior implies $P(\rho>1)=0.48$, a prior 90% interval of 0.43–1.58, and a prior probability of 0.41 that the coding-to-agentic coefficient exceeds 0.05. The shared scale lets the data decide whether couplings are generally large or small. We report the diffuse prior as a sensitivity check. Throughout, $\rho$ denotes the largest real eigenvalue of $I+B$, which equals $\rho(\bar A)$ when the diagonal of $B$ exceeds $-1$ and has the correct sign in all cases.

## 5.4 Lab Panel and Latent Compute

Recursive self-improvement, as modeled in Section 3, is a within-developer loop: a lab's research labor is its *own* models running on its *own* compute. In the *panel* version of (5), the month-by-dimension effects $\tau_{t,i}$ follow random walks shared by all labs. They absorb any common path, linear or not, including industry-wide compute growth, published algorithmic advances, benchmark saturation, and diffusion of capability across labs. Lab effects $\gamma_{l,i}\sim N(0,s_\gamma^2)$ absorb permanent productivity differences and are partially pooled. The coupling matrix is then identified only from cross-lab differences within a month. If lab X is ahead of lab Y in coding this month, does X's agentic capability subsequently grow faster than Y's, holding their compute fixed? A common trend cannot produce this pattern; an own-model feedback loop can.

The design has a cost. Cross-lab diffusion, which may be an important channel through which AI improves AI (for instance through published papers, open-weight models, or distillation), is absorbed into the month effects and not estimated. The coupling matrix in the panel therefore measures the own-model channel only. Because the recursive self-improvement argument concerns precisely this channel, and because the industry-wide channel is the one confounded with compute trends, we regard the trade-off as worthwhile.

The design is only as good as the measure of lab compute $k_{l,t}$. Our first specification uses the running maximum of training-run records. Our final specification treats compute as latent:
$$k_{l,t+1}=k_{l,t}+r_l+s_\nu\nu_{l,t},\qquad\text{cap}_{l,t}\sim N(k_{l,t},s_{\text{cap}}^2),\qquad\text{run}_j\sim N\big(k_{l(j),t(j)}+o_{\text{run}},\,s_{\text{run}}^2\big).$$
Log compute follows a random walk with partially pooled lab-specific drift $r_l$. The capacity index measures it with small error, floored at 0.05 $\log_{10}$ units because the index is a step function. Training-run records measure it with a common offset and large error. Months and labs without capacity data borrow strength from training runs and from the drift, and compute measurement error propagates into $B$. The error scales are estimated, so the data decide how much to trust each source.

## 5.5 Calibration Study

The ultimate check is whether the pipeline gives the right answer when the answer is known. We simulate ten-lab economies from three worlds. World N has no spillovers (true $\rho=0.93$) and a common accelerating trend. World M has stable spillovers ($\rho=0.97$, coding-to-agentic coefficient 0.47). World S has mildly explosive spillovers ($\rho=1.10$). All three include lab-specific compute growth and an own-compute effect of 0.3. Each synthetic data set reproduces the real labs' release counts, the real benchmarks' loadings, and the real compute data's gaps. The capacity index is observed exactly where the real one is, with a coverage offset and noise, and training-run records appear at the real records' lab-months, below the compute frontier. We draw 16, 10, and 6 data sets from N, M, and S. Each is fitted with both compute specifications, for 64 fits in all (two chains of 500 warm-up and 500 retained draws each).

This follows the logic of simulation-based calibration (Talts et al. 2018), adapted to a practical question: whether the decision rules a researcher would apply are calibrated. We study two rules. The *coupling rule* declares a coding-to-agentic spillover if $P(\text{c→a}>0.05)>0.9$. The *explosion rule* declares a supercritical network if $P(\rho>1)>0.9$. A well-calibrated rule should rarely fire when the truth is negative and usually fire when it is positive. The worlds are deliberately chosen to be hard: N and M differ in whether spillovers exist but have similar eigenvalues, and M and S differ in whether the network is explosive but have the same spillover from coding to agentic capability.

# 6. Results

## 6.1 Industry Frontier

Figure 3 reports the frontier estimate of $B$. All own coefficients are negative, ranging from $-0.07$ to $-0.37$, indicating diminishing returns within a dimension. The off-diagonal pattern is economically sensible. The largest and most precisely estimated spillover runs from coding to agentic capability (0.44; 90% interval 0.02–0.53). Agentic growth also loads on mathematics (0.16; 0.05–0.36) and visual-spatial capability (0.20; 0.11–0.48), and coding growth loads on mathematics, knowledge, and agentic levels. Estimated trends are positive for four of five dimensions and largest for coding and agentic capability (0.20 per year).

![**Figure 3.** Industry-frontier estimate of $B=\bar A-I$ (rows: growth of dimension $i$; columns: level of dimension $j$). Bold entries have 90% block-bootstrap intervals that exclude zero; intervals are shown below each entry.](figs/fig2_B.png)

The dominant eigenvalue of $I+\hat B$ is 1.24 (0.99–1.30) and exceeds one in 92% of bootstrap replications. Table 2 shows that this is robust to adding frontier training compute as a regressor (1.23) but sensitive to the specification. Dropping the trend raises it to 1.30. Dropping the non-negativity constraint lowers it to 1.19, and the share of replications above one falls to 63%. One-month differences give values between 0.97 and 1.11, depending on the penalty. Taken at face value, the 2024–2026 capability network was supercritical, with coding as its hub.

**Table 2.** Dominant eigenvalue of $I+\hat B$ under alternative frontier specifications

| Specification | $\rho$ | 90% interval | Share $>1$ |
|---|---:|---:|---:|
| Baseline (non-negative spillovers, trend, $h=3$, ridge 1) | 1.24 | 0.99–1.30 | 0.92 |
| No trend | 1.30 | 1.00–1.38 | 0.94 |
| Unconstrained spillovers | 1.19 | 0.92–1.24 | 0.63 |
| Adding log frontier training compute | 1.23 | — | — |
| $h=1$; ridge 0.3 / 1 / 3 | 0.97 / 1.07 / 1.11 | — | — |
| $h=6$; ridge 0.3 / 1 / 3 | 1.12 / 1.17 / 1.19 | — | — |

*Notes.* $h$ is the forecast horizon in months. Intervals and shares are from 1,000 moving-block bootstrap replications.

## 6.2 Why the Frontier Estimate Is Not Informative

We simulate the continuous-time system, generate noisy model releases around the true path, rebuild running-maximum frontiers, and apply the estimator. Each month brings Poisson(12) releases. Each release lags the true path by an exponential amount (mean 0.5), carries Gaussian noise (standard deviation 0.25), and is observed in each dimension with probability 0.5. There are three worlds. In S the truth is the no-trend point estimate, explosive with $\rho=1.30$. In M spillovers are the same, but the diagonal is shifted so that $\rho=0.97$. In N there are no spillovers; only own effects operate, plus a common exogenous acceleration standing in for compute growth.

Figure 4 gives the central result. With 28 months of data, a world with no spillovers but a common accelerating trend yields an eigenvalue above one in 97% of samples, and a coding-to-agentic coefficient above 0.05 in 68%. The estimator does reject a stable world with sizable spillovers most of the time (23% false positives). Identification improves with length: at 60 months the no-spillover false-positive rate for the eigenvalue falls to 13%, and at 120 months to zero. At 120 months the coding-to-agentic false-positive rate is 1% and detection under M is 100%. Explosive paths under S reach the simulator's numerical cap beyond 28 months and are not reported.

![**Figure 4.** Frontier Monte Carlo: share of samples in which the estimated eigenvalue exceeds one (left) and in which the coding-to-agentic coefficient exceeds 0.05 (right), by world and sample length.](figs/fig3_power.png)

The frontier estimate of 1.24 is therefore what one would expect *either* from a supercritical network *or* from non-interacting capabilities that share an accelerating input. The data are informative against a stable network with sizable spillovers, and little else. The positive coding-to-agentic coefficient is suggestive, but its false-positive rate at this sample length is too high to treat it as evidence. Waiting a decade is one remedy. The rest of this section reports the alternatives.

## 6.3 Bayesian Estimates

Table 3 collects the estimates from all estimators. Joint estimation alone weakens the frontier evidence. Under the neutral prior the industry-level posterior median of $\rho$ is 1.17 (0.88–1.47), and the data raise $P(\rho>1)$ from 0.48 to 0.83. That is the same direction as the PPML estimate but weaker, because measurement uncertainty now propagates. The coding-to-agentic coupling shrinks to 0.10 (0.01–0.38), with $P(>0.05)=0.71$ against a prior of 0.41. Under the diffuse prior the posterior is 1.59 (1.29–1.93), far above one, but so is the prior. The data pull the eigenvalue down from a prior median of 2.09, without changing the conclusion the prior had already imposed. All industry-model chains mix ($\hat R\le1.04$, minimum effective sample size 266 for any entry of $B$), with 10 and 37 divergent transitions out of 4,000 under the neutral and diffuse priors.

**Table 3.** Estimates of the explosion criterion and the coding-to-agentic spillover

| Specification | $\rho$ (90% interval) | $P(\rho>1)$ | c→a (90% interval) | $P(\text{c→a}>0.05)$ |
|---|---:|---:|---:|---:|
| Industry frontier, PPML | 1.24 (0.99–1.30) | 0.92$^a$ | 0.44 (0.02–0.53) | — |
| Industry, Bayesian | 1.17 (0.88–1.47) | 0.83 | 0.10 (0.01–0.38) | 0.71 |
| Industry, Bayesian, diffuse prior | 1.59 (1.29–1.93) | 1.00 | 0.22 (0.03–0.58) | 0.90 |
| Lab panel, two-way FE PPML | −0.06 (−0.39–0.84) | 0.00$^a$ | 0.00 (0.00–0.39) | — |
| Lab panel, Bayesian | 0.98 (0.75–1.20) | 0.45 | 0.51 (0.10–0.97) | 0.98 |
| Lab panel, Bayesian, diffuse prior | 1.10 (0.90–1.29) | 0.80 | 0.42 (0.09–0.81) | 0.98 |
| Lab panel, Bayesian, latent compute | 0.90 (0.66–1.13) | 0.24 | 0.50 (0.14–0.91) | 0.99 |
| *Prior (neutral)* | *0.43–1.58* | *0.48* | — | *0.41* |

*Notes.* $\rho$ is the largest real eigenvalue of $I+B$; c→a is the effect of the coding level on agentic growth. Bayesian rows report posterior medians and 90% credible intervals under the eigenvalue-neutral prior unless noted. $^a$Share of bootstrap replications.

## 6.4 Lab-Panel Estimates

Moving to the lab panel changes the picture in two ways (Figure 5). First, once common month effects are removed, the posterior for the explosion criterion barely moves from the prior: $\rho=0.98$ (0.75–1.20) and $P(\rho>1)=0.45$, against a prior of 0.48. The industry-level evidence for explosion came from the common time path, which is the source the identification argument tells us to distrust. Second, the coding-to-agentic coupling becomes larger and sharper, at 0.51 with $P(>0.05)=0.98$. More broadly, every off-diagonal coefficient lies between 0.19 and 0.51, with posterior probabilities of exceeding 0.05 between 0.87 and 0.98, and own coefficients are near $-1.2$. Labs that are ahead in one dimension tend to grow faster in others, while strong own-dimension mean reversion keeps the network near or below criticality. With running-maximum compute, the own-compute coefficients are close to zero, with 90% intervals within $-0.20$ to $0.40$, which we read as a sign that the compute measure is poor. Sampling is clean (no divergences, $\hat R\le1.01$, minimum effective sample size 562).

![**Figure 5.** Prior and posterior distributions of the explosion criterion under the eigenvalue-neutral prior: industry model with a linear trend, and lab panel with month effects and own compute (running-maximum compute series).](figs/fig4_posterior.png)

The frequentist two-way fixed-effects estimator, applied to 114 lab-month rows for the seven labs observed in all five dimensions, points the same way but cannot be trusted at this sample length. It gives own coefficients from $-1.0$ to $-2.4$, $\hat\rho=-0.06$, and a coding-to-agentic coefficient at the bound of zero. Fixed effects with lagged levels in short panels are biased downward (Nickell 1981), and running-maximum frontiers make this worse. In simulation, the estimator detects a true explosion in only a quarter of samples at 35 months, and its mean eigenvalue under the stable world M is $-0.02$ (Online Appendix D, Figure D1). The two-way design does reduce false positives for the coupling relative to the pooled estimator, from 0.60 to 0.40 at 35 months, which confirms that it attacks the right confound. It simply lacks power at current sample lengths, which is why we rely on the Bayesian panel.

**Simulation check.** Before the full calibration study, we refit both Bayesian models to one synthetic benchmark-level data set per world (Table 4). The results foreshadowed what the calibration study later confirmed. The panel model recovers a real coupling: under M it puts the coding-to-agentic coefficient at 0.35 (true 0.47) and the eigenvalue at 0.98 (true 0.97), whereas the industry model misses the coupling. But the panel model is not immune to false positives. In world N, labs' compute grows at different rates, and some lab-specific acceleration not captured by the compute term is absorbed by the couplings: $P(\rho>1)=0.91$, and the coding-to-agentic coefficient is 0.12 with $P(>0.05)=0.87$. When the model is given an unrelated compute series, the bias grows. Lab compute is thus the weak link of the design, which motivated the compute measure of Section 4.2.

**Table 4.** Bayesian simulation check (one synthetic data set per world, neutral prior)

| World | Model | $\rho$ | $P(\rho>1)$ | c→a | $P(\text{c→a}>0.05)$ |
|---|---|---:|---:|---:|---:|
| N | Industry | 1.01 (0.84–1.20) | 0.52 | 0.08 (0.01–0.27) | 0.64 |
| N | Lab panel | 1.09 (0.97–1.20) | 0.91 | 0.12 (0.03–0.25) | 0.87 |
| N, unrelated compute | Lab panel | 1.15 (1.02–1.26) | 0.97 | 0.15 (0.04–0.30) | 0.92 |
| M | Industry | 0.93 (0.74–1.15) | 0.29 | 0.08 (0.01–0.34) | 0.65 |
| M | Lab panel | 0.98 (0.88–1.07) | 0.33 | 0.35 (0.15–0.58) | 1.00 |
| S | Industry | 1.79 (1.65–2.02)$^\dagger$ | 1.00 | 0.13 (0.04–0.32) | 0.92 |
| S | Lab panel | 1.90 (1.80–2.08)$^\dagger$ | 1.00 | 0.54 (0.23–0.82) | 1.00 |

*Notes.* Posterior medians and 90% intervals. Truth: N has no spillovers ($\rho=0.93$, c→a $=0$); M is stable ($\rho=0.97$, c→a $=0.47$); S is explosive ($\rho=1.30$, c→a $=0.47$). In "unrelated compute," the model is given the real labs' compute series, which are unrelated to the synthetic paths. $^\dagger$Chains did not converge ($\hat R$ of 2.0 and 3.1); only the direction of these entries is meaningful.

## 6.5 Latent Compute

The latent-compute model changes the measurement more than the conclusions (Figure 2, right). Its estimated error scales are telling: 0.05 $\log_{10}$ units for the capacity index (at the floor) against 1.41 for training-run records. Training runs are a very noisy proxy for a lab's compute, with errors of more than an order of magnitude, which explains why the running-maximum series misled. Compute drifts up by about 0.032 $\log_{10}$ units per month, roughly 2.4-fold per year. With better compute, the own-compute coefficients become more clearly positive, with medians of 0.13, 0.02, 0.17, 0.12, and 0.31 for coding, mathematics, knowledge, agentic, and visual-spatial capability; the interval for visual-spatial capability excludes zero. The explosion criterion falls further to $\rho=0.90$ (0.66–1.13) and $P(\rho>1)=0.24$, while the coding-to-agentic coupling is essentially unchanged (0.50; 0.14–0.91; $P(>0.05)=0.99$). Sampling shows no divergent transitions, and $\hat R\le1.03$ for all entries of $B$. The smallest effective sample size for an entry of $B$ is 62, however, which reflects a trade-off between lab-specific compute drifts and the couplings.

The pattern across specifications is instructive. As the specification removes more of the common and lab-specific acceleration, through month effects and then through better compute measurement, the evidence for explosion steadily weakens: $P(\rho>1)$ falls from 0.92 (frontier PPML) to 0.83 (industry Bayesian), 0.45 (lab panel), and 0.24 (latent compute). The evidence for the coding-to-agentic coupling, in contrast, strengthens once common shocks are removed and stays stable thereafter. This is what one would expect if the coupling is real and the apparent explosion is driven by shared inputs.

## 6.6 Calibration

Table 5 and Figure 6 report the calibration study. We exclude fits whose largest $\hat R$ for $B$ exceeds 1.1. That leaves 16 and 13 fits for world N (running-maximum and latent compute), 8 and 9 for M, and 2 and 3 for S. Explosive synthetic paths remain hard to sample, so the S results are indicative only.

**Table 5.** Calibration of the Bayesian lab panel

| World | Compute measure | Fits | Mean $P(\rho>1)$ | Share $>0.9$ | Mean c→a (truth) | Share $>0.9$ |
|---|---|---:|---:|---:|---:|---:|
| N ($\rho=0.93$) | Running maximum | 16 | 0.91 | 0.50 | 0.07 (0) | 0.06 |
| N | Latent | 13 | 0.78 | 0.38 | 0.07 (0) | 0.00 |
| M ($\rho=0.97$) | Running maximum | 8 | 0.61 | 0.00 | 0.39 (0.47) | 1.00 |
| M | Latent | 9 | 0.44 | 0.00 | 0.39 (0.47) | 1.00 |
| S ($\rho=1.10$) | Running maximum | 2 | 1.00 | 1.00 | 0.44 (0.47) | 1.00 |
| S | Latent | 3 | 1.00 | 1.00 | 0.45 (0.47) | 1.00 |

*Notes.* "Share $>0.9$" is the share of fits in which the posterior probability exceeds 0.9: $P(\rho>1)$ in the first case and $P(\text{c→a}>0.05)$ in the second. Means are across converged fits.

![**Figure 6.** Calibration of the Bayesian lab panel across 32 synthetic economies (fits with $\hat R<1.1$). Left: share of fits in which $P(\rho>1)>0.9$. Center: share of fits in which $P(\text{c→a}>0.05)>0.9$. Right: mean posterior median of the coding-to-agentic coefficient, with true values marked. N: no spillovers ($\rho=0.93$); M: stable spillovers ($\rho=0.97$); S: mildly explosive spillovers ($\rho=1.10$).](figs/fig7_calibration.png)

The coupling rule is well calibrated. In the no-spillover world, posterior medians of the coding-to-agentic coefficient are small (0.04 to 0.14 across fits) but never zero, as one would expect under a non-negativity constraint. The rule fires in none of 13 such data sets with latent compute, and in one of 16 with the running maximum. It fires in every data set from M and S. Point estimates in M and S are shrunk modestly toward zero (0.39–0.45 against a truth of 0.47). The real-data posterior, $P(\text{c→a}>0.05)=0.99$ with median 0.50, therefore passes a rule whose simulated false-positive rate is about zero and whose power is about one. The real-data median is also seven times the average false-positive magnitude in N (0.07) and close to the values recovered in M and S.

The explosion rule is not calibrated. Its posterior is biased upward in every world. In N, where the truth is 0.93, the mean $P(\rho>1)$ is 0.91 with the running maximum and 0.78 with latent compute. Even with better compute data, $P(\rho>1)>0.9$ occurs in 38% of no-spillover data sets. Two implications follow. A high posterior probability of explosion from this design is *not* evidence of explosion. Conversely, the real-data value of 0.24 lies below the average in both stable worlds. Given that the calibrated bias points upward, it is if anything an overstatement. The calibration therefore weighs against an explosive own-model loop in 2024–2026. It does not prove its absence, because three worlds do not span the space of plausible ones.

Better compute data matter most for the explosion criterion. Replacing the running maximum with latent compute lowers the mean $P(\rho>1)$ from 0.91 to 0.78 in N and from 0.61 to 0.44 in M, and it removes the residual false positives for the coupling. The mechanism behind the remaining bias is one-sided. Under the non-negativity restriction, any acceleration shared by a lab's dimensions that compute does not capture can load only onto non-negative couplings, so the bias always points toward explosion. Further improvements in lab compute measurement should therefore be expected to lower, not raise, estimated explosion probabilities.

# 7. Alternative Explanations and Robustness

The coding-to-agentic finding is a within-lab association, conditional on common month effects, permanent lab differences, and measured compute. We consider four alternative explanations.

*Common shocks and industry trends.* Any shock that affects all labs in the same month, including industry-wide compute growth, published algorithmic advances, and the release of new benchmarks, is absorbed by the month effects. Such shocks cannot produce the coupling. The simulations under world N, which include a common accelerating trend, confirm that the coupling rule does not fire in response to such trends.

*Lab-specific compute growth.* Labs whose compute grows faster may improve faster in all dimensions, which could masquerade as spillovers if compute is poorly measured. This is the main threat the simulation check identified. The latent-compute model addresses it, and the calibration study shows that, with this model, the coupling rule never fires in a world in which lab-specific compute growth is the only source of co-movement. The real-data coupling is unchanged when the compute measure is improved (0.51 versus 0.50), whereas the explosion criterion, which is sensitive to unmeasured acceleration, falls.

*Unmeasured lab-specific inputs.* Labs may differ in time-varying inputs other than compute, such as research talent, data acquisitions, or strategic focus. If a lab that is strong in coding also hires agent-focused researchers, the coupling could reflect that decision rather than a technological spillover. Permanent differences are absorbed by lab effects, but time-varying ones are not. We cannot rule this channel out. We note, however, that it would not change the managerial reading of the result: in either case, coding leadership predicts subsequent agentic progress within a lab.

*Measurement artifacts.* Some agentic benchmarks involve coding tasks, so a lab's coding ability could mechanically raise its measured agentic score. This would produce a contemporaneous correlation between levels, which the dimension-specific latent model and the lab effects largely absorb. It would not by itself produce the dynamic pattern we estimate, in which today's coding level predicts *future growth* in agentic capability. Benchmark assignment is nonetheless a modeling choice, and a finer measurement model with cross-loadings would be a useful extension.

Across specifications, the qualitative conclusions are stable. The coding-to-agentic coupling is positive in every specification except the underpowered two-way fixed-effects estimator, and its posterior probability of exceeding 0.05 is at least 0.98 in every lab-panel specification, including the diffuse prior. The explosion criterion, in contrast, depends on the estimator, the prior, and the compute measure, and it falls whenever common or lab-specific acceleration is better controlled.

# 8. Discussion

## 8.1 Implications for Research

For research on IT value, the model shows how a familiar construct, the complementarity between IT capital and labor, changes character when the artifact supplies its own labor. Complementarity no longer just scales returns. Dimension by dimension, it decides whether a capability can feed a self-reinforcing loop at all, and the network structure decides whether the loop closes. The loop gain $\Gamma$ gives this idea a measurable form, and the numerical illustration shows that the location of substitutability can matter more than its average level.

We see four directions for IS research. First, the same structure may describe enterprise settings in which AI tools generate code, data, or models that in turn improve the tools, for instance in software organizations that use AI coding assistants to build internal AI systems, or in platforms whose recommendation models are trained on data generated by users responding to earlier recommendations. The loop-gain framework could be adapted to ask when such loops are self-reinforcing and when they are bounded by a complementary input. Second, capability measurement deserves more attention as an IS problem. Our results depend less on estimators than on how capabilities and compute are measured, and the unit-invariance result shows that theory can discipline measurement choices. Third, the calibration approach, which tests decision rules on synthetic data that reproduce the real data's gaps, is broadly useful for IS studies that work with short, noisy series of artifact performance. Fourth, the prior diagnostic generalizes beyond our setting: whenever a study's target is a nonlinear function of many parameters, such as a network centrality, a stability condition, or a multiplier, marginal priors that look innocuous can imply a strong prior on the target, and researchers should check the implied prior directly.

## 8.2 Implications for Practice

For AI developers and their investors, the robust empirical finding is a spillover from coding to agentic capability at the lab level. Investments that raise a lab's coding capability appear to accelerate that lab's progress in autonomous task execution, beyond what the lab's compute and industry-wide trends explain. This suggests that coding capability is not only a product in its own right but also an input into other capabilities, and that its value to a developer is understated if it is assessed only by the revenue of coding products.

The less robust but strategically important finding concerns the explosion criterion. Calibrated evidence does not support the view that the capability network crossed into self-sustaining growth in 2024–2026. Compute continued to matter in its own right, and the latent-compute estimates show positive own-compute effects. Investment theses that assume AI capability growth will soon become independent of compute investment are therefore not supported by the evidence to date. The theory adds a forward-looking point. As data centers run into power constraints, the long-run return to further physical expansion falls toward the return on chip efficiency, and the network multiplier becomes the main lever a developer controls.

For organizations that adopt AI rather than build it, the results suggest using progress in coding capability as a leading indicator of progress in agentic capability. They also caution, through Theorem 4, against extrapolating from the fastest-improving capabilities to the slowest: the timing of AI's arrival in tasks that depend on physical experimentation or proprietary data is governed by those tasks' own bottlenecks.

## 8.3 Implications for Policy

For compute governance, the study shows that lab-level compute is both decisive for inference and poorly measured. Training-run records, the most commonly cited source, have an estimated error of more than one order of magnitude as a measure of a lab's compute. Satellite-based capacity data are far more informative. Policies that rely on compute thresholds or reporting would benefit from capacity-based measures, and from disclosure of which developers use which facilities. Monitoring the capability network itself, by tracking whether the explosion criterion and the coding-to-agentic coupling change as more data accumulate, is a low-cost complement to compute-based monitoring. The estimating equation and calibrated decision rules developed here could serve that purpose.

## 8.4 Limitations

Several limitations qualify the findings. Latent capability units are standard deviations of the cross-model distribution. The unit-invariance result protects only the sign of the explosion criterion, so magnitudes such as the time to human level would require anchoring the scales, which we do not attempt. The assignment of benchmarks to dimensions is a modeling choice, and benchmark creation and saturation shape the observed frontier. The panel is short (35 months) and small (ten labs), and the most informative labs dominate the evidence. The capacity index omits rented capacity without named users and all three Chinese labs in our sample, and its user assignments are partly hand-coded. Our coding-to-agentic finding is a within-lab association conditional on common shocks and measured compute; as discussed in Section 7, unmeasured time-varying lab inputs could contribute to it. The calibration covers three worlds and 32 synthetic economies, the explosive world converged in only a minority of fits, and the latent-compute fit has a low minimum effective sample size. Finally, the theoretical results assume monotone dynamics and non-negative spillovers. Negative spillovers, for example from capacity reallocated between capabilities, would require different tools.

# 9. Conclusion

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
