---
title: "When IT Produces Its Own Complement: Compute, AI Capability Spillovers, and the Limits of Recursive Self-Improvement"
subtitle: "Manuscript submitted to *Information Systems Research* (Research Article)"
---

**Abstract.** A central lesson of IS research is that the value of IT capital depends on scarce complements, above all skilled labor. Frontier AI breaks a premise of this lesson: the artifact can supply its own complement, because AI systems increasingly perform the research labor that improves AI. We ask how the value of IT capital changes when the artifact produces its own complement. We develop a theory of self-complementing IT in which AI capability is a vector of interacting dimensions, compute is the IT capital, and AI research labor scales with the systems' own coding ability. The theory yields a single loop-gain criterion for unbounded returns to IT capital. Whether compute and AI labor are complements or substitutes, dimension by dimension, determines which capabilities can close the loop. Once power is capped, returns to infrastructure are pinned to chip efficiency. The theory implies that capability complementarities matter on both sides of the market, in producing AI and in deploying it, and we test this in two studies. Study 1 estimates capability dynamics for ten AI developers from 4,330 benchmark results, using a hierarchical Bayesian panel with month effects, satellite-based compute measures, and a calibration study on 32 synthetic economies. A lab's coding capability raises the subsequent growth of its agentic capability (posterior median 0.50; calibrated false-positive rate near zero), but calibrated evidence does not support unbounded returns over 2024–2026 (posterior probability 0.24). Study 2 links capability estimates to usage of 78 models on a large AI API platform. Holding agentic and general capability fixed, a one-standard-deviation increase in coding capability is associated with roughly six times as many tokens served, and coding and agentic capability are complements in agentic use. The self-produced complement is real and valuable, but it has not yet made returns to IT capital self-sustaining.

**Keywords:** IT value; complementarity; artificial intelligence; compute; recursive self-improvement; AI platforms; capability measurement; Bayesian panel models

\newpage

# 1. Introduction

A central lesson of three decades of IS research is that IT capital rarely creates value on its own. Returns to IT spending depend on complementary investments in skilled labor, organizational practices, and intangible assets (Brynjolfsson and Hitt 1996, Bresnahan et al. 2002, Melville et al. 2004, Tambe and Hitt 2012). Firms that buy computers without the people and processes to use them earn little; firms that combine them earn a premium. Complementarity also explains why the returns to IT are bounded. However much a firm invests in IT capital, the scarce complement eventually binds, and further investment yields diminishing returns.

Frontier AI challenges a premise of this lesson. The most important complement to AI's IT capital, the compute on which models are trained and run, is skilled research labor. Increasingly, that labor is supplied by the AI systems themselves. Models write the code, design the experiments, and analyze the results that produce the next generation of models. The artifact thus produces its own complement. If it does so effectively enough, the classic bound on IT returns disappears: more compute yields better models, better models supply more research labor, and more research labor makes compute more productive. The industry calls this possibility *recursive self-improvement*. It underlies the largest IT investment program in history, with AI developers and their suppliers spending hundreds of billions of dollars a year on data centers, chips, and power, and it figures prominently in debates about the governance of advanced AI.

This paper asks a question that IS theory is well placed to answer: *How does the value of IT capital change when the IT artifact produces its own complement?* We develop the answer in theory and test it in two empirical studies, one on the production side and one on the use side of AI.

Our theory of *self-complementing IT* starts from the standard IS view. Compute is IT capital, research labor is its complement, and their elasticity of substitution governs returns. We add two features that distinguish AI from earlier IT. First, AI research labor is supplied by the artifact: it equals the systems' research ability times the compute on which they run. Second, the artifact's capabilities are multidimensional and interact. Progress in coding may spill into agentic task execution, progress in mathematics into coding, and so on. The theory delivers a single criterion for unbounded returns to IT capital, a *loop gain* that measures how strongly a marginal unit of self-supplied labor feeds back on itself through the capability network (Theorem 1, Proposition 2). The complementarity between compute and AI labor, which in classic theory scales returns, here plays a sharper role. Dimension by dimension, it decides whether a capability can feed the loop at all. A numerical illustration shows that *where* AI labor can substitute for compute matters more than how much. We also show that once data-center power is capped, the returns to infrastructure investment are pinned to chip efficiency (Theorem 3), and that AI surpasses human performance in every dimension only if no capability is trapped by a complement it cannot produce (Theorem 4).

The theory implies that capability complementarities, especially between coding and agentic capability, should be visible on both sides of the market. On the production side, a developer's coding capability should raise the growth of its other capabilities, because coding is the channel through which the artifact supplies research labor (H1). Whether these complementarities are strong enough to make returns to IT capital self-sustaining is an open empirical question (H2). On the use side, the value that users and firms obtain from deploying AI in agentic applications should depend on coding and agentic capability jointly, because agentic applications require models to write and execute code as they act (H3).

Study 1 tests H1 and H2 using 4,330 benchmark results for 943 models from the Epoch AI Benchmarking Hub. We derive an estimating equation whose test for unbounded returns does not depend on the arbitrary units of benchmark scores (Proposition 5). Industry-level estimates suggest self-sustaining growth, but simulations show that a short time series cannot separate capability spillovers from a common compute trend. We therefore estimate a hierarchical Bayesian panel of ten AI developers in which month effects absorb common shocks. Lab compute is measured with a new combination of satellite-based data-center capacity and training-run records. We then calibrate the full pipeline on 32 synthetic economies that reproduce the real data's gaps. A lab's coding capability raises the subsequent growth of its agentic capability (posterior median 0.50; posterior probability 0.99 that the effect exceeds 0.05). The corresponding decision rule never fires in simulated economies without the spillover and always fires when it is present. The criterion for unbounded returns, in contrast, is biased upward in every simulated world, and its real-data posterior probability is only 0.24. The evidence supports H1 and does not support H2.

Study 2 tests H3 using usage data from OpenRouter, a large API platform through which applications route requests to hundreds of AI models. We match 78 models to the capability estimates of Study 1 and relate their usage over a 30-day window to their capability profiles, controlling for price, open weights, time since listing, and developer. Coding capability is the strongest predictor of adoption. Holding agentic and general capability fixed, a one-standard-deviation increase in coding capability is associated with about six times as many tokens served. In agentic use, measured by tool calls per request, coding and agentic capability are complements: the effect of coding capability is larger for models with stronger agentic capability. The share of a model's usage that comes from agentic applications, in contrast, tracks agentic capability rather than coding capability.

The paper makes three contributions. First, it extends the complementarity view of IT value to IT that produces its own complement. It shows that the elasticity of substitution between IT capital and labor, a construct central to IS research, determines whether returns to IT capital are bounded, and that the answer depends on the structure of a capability network rather than on any single elasticity. Second, it offers methods for studying the dynamics of IT artifacts whose performance is measured on arbitrary scales and observed over short windows: a unit-invariant test, a diagnostic for priors on network criteria, and a calibrated Bayesian panel design. Third, it provides, to our knowledge, the first estimates of capability complementarities in both the production and the use of AI, together with a careful account of what current data can and cannot establish. The results bear on how AI developers, their investors, and the firms that adopt AI should value capability-specific investments relative to compute, and on how policymakers should measure compute.

Section 2 reviews the theoretical background. Section 3 develops the theory and derives the hypotheses. Sections 4 and 5 report Studies 1 and 2. Section 6 discusses implications and limitations, and Section 7 concludes. Proofs, data details, and additional results are in the online appendix.

# 2. Theoretical Background

## 2.1 IT Value and Complementarity

Research on the business value of IT established that IT capital earns substantial returns once measurement improves (Brynjolfsson and Hitt 1996), and that those returns depend on complements. Bresnahan et al. (2002) show that IT, workplace reorganization, and skilled labor are complements, and Tambe and Hitt (2012) trace the returns to IT investment to IT labor. Melville et al. (2004) integrate these findings in a model in which IT resources create value only in combination with complementary organizational resources, and Bharadwaj (2000) frames IT capability as a bundle of infrastructure, human skills, and intangibles. Aral et al. (2012) document three-way complementarities among IT, performance pay, and human resource analytics. Brynjolfsson et al. (2021) show that general-purpose technologies require large, poorly measured intangible investments, producing a "J-curve" in measured productivity.

The formal backbone of this literature is the theory of complementarity, in which two activities are complements if doing more of one raises the return to the other (Milgrom and Roberts 1990). Two implications of that theory guide our analysis. On the production side, the elasticity of substitution between IT capital and its complement determines whether expanding capital alone runs into diminishing returns. On the use side, complementarity implies supermodularity: the value of combining two attributes exceeds the sum of their separate values, so the effect of one attribute on performance should rise with the level of the other. Both implications carry over to AI, but with a twist that the classic theory did not anticipate: the complement can be produced by the capital good's own output.

## 2.2 AI as Self-Complementing IT

Berente et al. (2021) characterize AI by its autonomy, learning, and inscrutability. Most IS research on AI studies its use and consequences in organizations, and field evidence shows that generative AI raises worker productivity, especially in software and customer service (Peng et al. 2023, Brynjolfsson et al. 2025). We focus on an upstream consequence of AI's autonomy. When AI systems can perform the research that improves AI, the artifact supplies the complementary labor that IT value research has always treated as an external, scarce input. We call such an artifact *self-complementing IT*.

Self-complementing IT raises two questions that existing IS theory does not answer. The first concerns returns. In classic settings, a firm without skilled staff earns low returns on IT and must hire or train staff to raise them. With self-complementing IT, investment in IT capital can itself create the missing complement. Whether this leads to unbounded returns depends on how effectively the artifact's output substitutes for the complement, and on how its capabilities interact. The second question concerns capability structure. AI systems are much better at some tasks than others, and progress in one area need not carry over to another. Which capabilities supply the complement, and which capabilities benefit from it, determines both how the artifact improves and how it is used.

## 2.3 Economic Models of AI-Driven Growth

Economists have long modeled whether automating research can produce explosive growth. Aghion et al. (2019) show in task-based models that bottlenecks can prevent singularities unless essential tasks are automated, and Jones (2026) gives a corrected condition for finite-time blow-up. Semi-endogenous growth models (Jones 1995) underlie estimates of the returns to AI software research (Erdil et al. 2024) and models of software-driven takeoff (Davidson 2023, Davidson and Houlden 2025); see Erdil and Besiroglu (2023) and Trammell and Korinek (2023) for surveys. Whitfill and Wu (2025) show that whether compute bottlenecks prevent an explosion depends on the elasticity of substitution between compute and research labor. Liu and Ma (2021) show that the spectral radius of an innovation network separates endogenous from semi-endogenous growth, and Davidson et al. (2026) extend the idea to finite-time explosion in networks with automated research.

Our theory is closest to Davidson et al. (2026). Their spectral criterion and balanced growth path correspond to our Theorem 1 and Theorem 3 in the special case without the self-supplied labor channel (Online Appendix A, Remark A1). We add the endogenous labor channel with dimension-specific substitution regimes, which nests the one-dimensional conditions of Whitfill and Wu (2025) and yields the loop gain; the power-cap bound; the partial-trap characterization; and the measurement results that make the theory testable. This literature has mostly calibrated its models. Our contribution is to estimate the key quantities and to link them to IT value theory.

## 2.4 Measuring AI Capabilities

Work on the structure of AI capabilities is largely cross-sectional. Principal components (Ruan et al. 2024) and factor analyses (Burnell et al. 2023) of benchmark scores find a small number of dimensions, Ho et al. (2025) build a unidimensional index across benchmarks, and METR (2025) compares capability growth across domains. Scaling-law research relates capability to compute (Kaplan et al. 2020, Hoffmann et al. 2022), and Sevilla et al. (2022) document the growth of training compute. None of these studies estimates how the level of one capability affects the growth or the use of another, which is what a theory of capability complementarities requires. Two features of benchmark data shape our approach: benchmarks saturate and are replaced, so capability series must be stitched together through a latent-variable model, and benchmark scores have no common units, so any test must be robust to the choice of units.

# 3. A Theory of Self-Complementing IT

## 3.1 Setup

Let $x(t)\in\mathbb R^d_{>0}$ be the artifact's capability vector, with logs $u=\ln x$. Dimension 1 is research ability, the capability through which AI systems perform the work of improving AI; its closest observable proxy is coding. IT capital is compute $K(t)$. The complementary input is research labor, and the defining feature of self-complementing IT is that this labor is supplied by the artifact:
$$L(t)=x_1(t)\,K(t),$$
research ability times the compute on which automated researchers run. Following Whitfill and Wu (2025), we treat human research labor as small relative to automated labor in the regime of interest. Each capability evolves as
$$\dot x_i=\theta_i\,x_i^{\phi_i}\prod_{j\neq i}x_j^{a_{ij}}\,F_i(K,L)^{\lambda_i},\qquad F_i(K,L)=\big(\gamma_iK^{\rho_i}+(1-\gamma_i)L^{\rho_i}\big)^{1/\rho_i},\tag{1}$$
with $\rho_i=(\sigma_i-1)/\sigma_i$ and the Cobb–Douglas limit at $\sigma_i=1$. The matrix $A=(a_{ij})$, with $a_{ii}=\phi_i$, collects own returns and *capability complementarities* in production: $a_{ij}>0$ means that a higher level of capability $j$ raises the productivity of improving capability $i$. We assume $A\ge0$, $\theta_i>0$, $\lambda_i\in(0,1]$, and $\gamma_i\in(0,1)$.

The elasticity of substitution $\sigma_i$ is the classic IT-value parameter, now specific to each capability. When $\sigma_i<1$, compute and research labor are complements in improving capability $i$: adding automated researchers without adding compute eventually yields nothing, because every idea must be tested in compute-intensive experiments. When $\sigma_i>1$, they are substitutes: researchers can work around compute limits, for instance by designing better experiments. Let $s_i$ be $0$, $1-\gamma_i$, or $1$ as $\sigma_i$ is below, equal to, or above one, and define the *effective coupling matrix*
$$\bar A=A+(\lambda\circ s)\,e_1^\top.\tag{2}$$
The rank-one term adds $s_i\lambda_i$ to the first column. It is the self-complementing channel: research ability supplies labor to dimension $i$, but only to the extent that labor can substitute for compute there. Along any solution, (1) can be written as
$$\dot u_i=\theta_i\,\psi_i(t)\,K^{\lambda_i}\exp\big(((\bar A-I)u)_i\big),\tag{3}$$
where $\psi_i(t)$ is bounded between positive constants (Lemma A1). Up to bounded factors, the log of each growth rate is linear in log capabilities, with slope matrix $\bar A-I$.

## 3.2 When Are Returns to IT Capital Unbounded?

**Theorem 1.** *Let $K$ be constant and $\bar A$ irreducible. (i) If $\rho(\bar A)>1$, capability (in the sense of a weighted geometric mean with weights given by the left Perron vector of $\bar A$) diverges in finite time. (ii) If $\rho(\bar A)<1$, every capability is bounded by a polynomial in $t$.*

Part (i) means that a fixed stock of IT capital generates unbounded capability: the self-produced complement makes each unit of compute ever more productive. Part (ii) is the classic case, in which the complement eventually binds. For $d=1$ the theorem reproduces the conditions of Whitfill and Wu (2025): unbounded returns require $\phi>1$ if $\sigma<1$, $\phi+(1-\gamma)\lambda>1$ if $\sigma=1$, and $\phi+\lambda>1$ if $\sigma>1$. With multiple capabilities, the spectral radius summarizes how strongly the network amplifies a disturbance along its most responsive direction.

The contrast with classic IT value theory is worth stating plainly. In the classic case, the returns to IT capital are bounded because the complement is supplied from outside the system, at a cost, and in limited quantity. A firm can raise the bound by hiring, training, or reorganizing, but the bound remains. With self-complementing IT, the bound is endogenous. It depends on technological parameters, namely the substitutability of compute and labor and the strength of capability complementarities, that the artifact's own improvement may change. A system can therefore move from bounded to unbounded returns without any change in the quantity of IT capital, simply because its capabilities have improved in the dimensions that supply the complement. This is why the question is empirical, and why it requires estimates of capability complementarities rather than of aggregate returns alone.

**Proposition 2 (loop gain).** *Suppose $\rho(A)<1$ and $\bar A$ is irreducible, and let $\Gamma=e_1^\top(I-A)^{-1}(\lambda\circ s)$. Then $\rho(\bar A)<1$ if $\Gamma<1$ and $\rho(\bar A)>1$ if $\Gamma>1$.*

The vector $(I-A)^{-1}(\lambda\circ s)$ is the long-run response of every capability to a unit increase in self-supplied research labor, propagated through the capability network. Its first element, $\Gamma$, is the resulting feedback on research ability, that is, on the supply of the complement itself. Returns to IT capital are unbounded when this loop gain exceeds one. The proposition makes precise how the classic complementarity logic changes. In classic settings, complementarity between capital and labor bounds returns because labor is external. With self-complementing IT, the same complementarity determines, capability by capability, whether the artifact's output can relax its own constraint. And because the loop runs through the capability network, a single capability with a strong path back to research ability can push $\Gamma$ above one even if compute and labor are complements elsewhere.

## 3.3 A Numerical Illustration

Let dimension 1 be coding and dimension 2 agentic capability, with
$$A=\begin{pmatrix}0.5&0.1\\0.4&0.6\end{pmatrix},\qquad\lambda=(0.5,\,0.5).$$
Coding spills strongly into agentic capability ($a_{21}=0.4$), agentic capability spills weakly back into coding ($a_{12}=0.1$), and the capability network alone is subcritical ($\rho(A)=0.76$). Table 1 shows how returns depend on where compute and AI labor are substitutes.

**Table 1.** Loop gain and returns to fixed IT capital in a two-capability example

| Substitutable capabilities ($\sigma_i>1$) | $\Gamma$ | $\rho(\bar A)$ | Returns to fixed compute |
|---|---:|---:|---|
| None (compute bottleneck everywhere) | 0.00 | 0.76 | Bounded (polynomial growth) |
| Agentic only | 0.31 | 0.85 | Bounded |
| Both Cobb–Douglas ($\sigma_i=1$, $\gamma_i=0.5$) | 0.78 | 0.94 | Bounded |
| Coding only | 1.25 | 1.08 | Unbounded (finite-time explosion) |
| Both | 1.56 | 1.16 | Unbounded |

*Notes.* $\Gamma=e_1^\top(I-A)^{-1}(\lambda\circ s)$; $\rho(\bar A)$ is the spectral radius of the effective coupling matrix (2).

The location of substitutability matters more than its extent. Substitutability in coding alone produces unbounded returns, whereas substitutability in agentic capability alone does not, because self-supplied labor that improves agentic capability returns to research ability only through the weak complementarity $a_{12}$. Moderate substitutability everywhere leaves the system just below the threshold, so modest changes in parameters can tip it over. The example also shows the value of capability complementarities when compute grows. With all capabilities bottlenecked and compute growing at rate $\kappa$, balanced growth rates are $(I-\bar A)^{-1}\lambda\kappa=(1.56,\,2.81)\kappa$. Compute alone would contribute $0.5\kappa$ to each; the network multiplies this threefold for coding and more than fivefold for agentic capability, which benefits from its complementarity with coding.

## 3.4 Infrastructure Versus Efficiency

**Theorem 3.** *Let $K(t)=K_0e^{\kappa t}$ and $\rho(\bar A)<1$. System (3) has a balanced growth path with growth vector $g=(I-\bar A)^{-1}\lambda\kappa\ge0$. If compute is the product of power and energy efficiency, $K=P\eta$, and power is bounded, then long-run compute growth is at most the growth rate $g_\eta$ of energy efficiency, and long-run capability growth is at most $(I-\bar A)^{-1}\lambda g_\eta$.*

The theorem separates two kinds of IT investment that public discussion often conflates. Building data centers raises $P$ and can make compute grow faster than chip efficiency, but only until power binds. After that, chip efficiency and the capability multiplier $(I-\bar A)^{-1}$ alone set the long-run pace. For a developer choosing between physical expansion and investments that strengthen capability complementarities, the multiplier makes the trade-off explicit.

## 3.5 The Slowest Complement

Organizations care less about unbounded growth than about when AI matches people across the tasks they need. Let $h$ be a human benchmark and consider a monotone generation map $x_{n+1}=\mathcal F(x_n)$ with $\mathcal F(x_0)\ge x_0$. A *partial trap* is a set of capabilities $J$ and a ceiling $c_J$, with $c_i\le h_i$ for some $i\in J$, such that $\mathcal F_J(c_J,y_{-J})\le c_J$ for every level $y_{-J}$ of the other capabilities.

**Theorem 4.** *Capabilities exceed $h$ in every dimension after finitely many generations if and only if no partial trap exists.*

A partial trap is a set of capabilities whose improvement depends on a complement the artifact cannot produce, such as physical experimentation or proprietary data. Unbounded growth in research ability guarantees human-level performance everywhere only if no such trap exists. On the balanced growth path, the time to surpass $h$ in all dimensions is governed by the slowest capability, so rapid progress in the most visible capabilities says little about the timing of the rest.

## 3.6 Hypotheses

The theory implies that capability complementarities, and in particular the link from coding to agentic capability, shape both the production and the use of AI. We state three hypotheses.

On the production side, coding is the channel through which the artifact supplies its complement. If coding capability raises the productivity of improving other capabilities ($a_{i1}>0$ for $i\neq1$), a developer whose models are stronger in coding should subsequently improve faster in other capabilities, holding its compute fixed. The coding-to-agentic link is the most direct case, because agentic systems are built largely from code.

**H1 (production complementarity).** *Within an AI developer, a higher level of coding capability increases the subsequent growth of agentic capability, controlling for compute and common shocks.*

Whether capability complementarities are strong enough to make returns to IT capital unbounded is the central claim of the recursive self-improvement argument. We state it as a hypothesis to be tested, not as an expectation.

**H2 (unbounded returns).** *The capability network is supercritical: $\rho(\bar A)>1$.*

On the use side, the value of deploying AI also depends on complementary capabilities. Agentic applications, in which models plan and carry out multistep tasks using software tools, require models to write, call, and debug code as they act. Coding capability should therefore raise the value of a model for agentic use, and, by the supermodularity logic of Milgrom and Roberts (1990), the more so the stronger its agentic capability.

**H3 (use complementarity).** *(a) Holding other capabilities fixed, AI models with higher coding capability are adopted more widely. (b) Coding and agentic capability are complements in agentic use: the effect of coding capability on agentic use increases with agentic capability.*

H1 and H3 are linked. If coding capability both accelerates the production of agentic capability and raises the value of agentic deployment, investments in coding create value twice, once in the lab and once in the market. H2 asks whether the first channel is strong enough to make IT capital self-sustaining.

## 3.7 From Theory to Data

**Proposition 5.** *(a) Taking logs of (3) gives*
$$\ln\dot u_i(t)=c_i+\big((\bar A-I)u(t)\big)_i+\lambda_i\ln K(t)+\varepsilon_i(t).\tag{4}$$
*(b) If capabilities are observed only up to dimension-specific positive affine transformations, (4) holds on the observed scales with slope matrix $(\bar A-I)S$ for an unknown positive diagonal $S$. If $B=\bar A-I$ has non-negative off-diagonal entries, $B$ and $BS$ have spectral abscissae of the same sign, so the test $\rho(\bar A)\gtrless1$ is identified from scores in arbitrary units.*

Proposition 5 does two things. It makes compute part of the estimating equation: omitting it attributes compute-driven acceleration common to all capabilities to complementarities between them. And it turns non-negative complementarities, a substantive assumption, into the condition that makes the test of H2 meaningful on benchmark scales. The sign of the criterion is identified; magnitudes such as the time to human level are not, because they depend on the unknown scales $S$. We restrict our claims accordingly.

# 4. Study 1: Capability Complementarities in AI Production

## 4.1 Data

*Capabilities.* We use the Epoch AI Benchmarking Hub (Epoch AI 2026a), retrieved in December 2026. We assign 56 benchmarks to five capabilities by content: coding (13 benchmarks, including SWE-bench Verified, Terminal-Bench, and METR time horizons), mathematics (9), knowledge and scientific reasoning (18), agentic task execution (10, including OSWorld, The Agent Company, and GDPval), and visual-spatial reasoning (6, including ARC-AGI). For each model and benchmark we keep the best reported setting, normalize the score between the random baseline and the ceiling, clip to $[0.01,0.99]$, and take logits, giving 4,330 results for 943 models. A dimension-restricted two-parameter latent model,
$$\operatorname{logit}p_{mb}=a_b\,\vartheta_{m,d(b)}+c_b+e_{mb},$$
links overlapping benchmarks into continuous capability scores $\vartheta$, standardized within each dimension (logit RMSE 0.36, $R^2=0.965$). It is the multidimensional analogue of the unidimensional index of Ho et al. (2025), with the factor structure fixed by content rather than estimated. Because benchmarks overlap in the models they evaluate, the model links saturated older benchmarks with newer, harder ones. The choice of five capabilities balances two concerns. Finer dimensions would better match the theory but would each be measured by fewer benchmarks over shorter windows; coarser dimensions would hide the complementarities we want to study. The five capabilities correspond to distinctions that developers themselves draw in model documentation, and each has at least six benchmarks that overlap in time. Industry frontier series take, for each capability and month, the highest $\vartheta$ among models released by then (Figure 1).

![**Figure 1.** Frontier capability by dimension, August 2024 to November 2026. Units are standard deviations of the cross-model distribution.](figs/fig1_frontier.png)

*Developers and compute.* We assign models to ten developers (OpenAI, Anthropic, Google DeepMind, Alibaba, DeepSeek, Meta, xAI, Mistral AI, Moonshot, and Z.ai), which account for 3,544 results on 743 models released between January 2024 and November 2026. Developers rarely disclose the compute they own or rent, and measuring it turned out to be central to the analysis. We combine two sources. Training-run records from Epoch AI's database of notable models (Epoch AI 2026c) are sparse: OpenAI has 5 records in the window, Anthropic 2, and xAI 4. The Epoch AI Frontier Data Centers hub (Epoch AI 2026b) reconstructs the build-out of large AI data centers from satellite imagery, permits, and disclosures, giving dated capacity and each site's users. We assign each site's capacity in equal shares to its users, hand-coding two time-varying assignments (Online Appendix B). The resulting index covers six developers, and none of DeepSeek, Moonshot, or Z.ai (Figure 2). The satellite-based capacity data illustrate a broader point for IS research: physical IT infrastructure leaves traces that can be measured from outside the firm.

![**Figure 2.** Lab compute. Left: capacity index from frontier data-center timelines ($\log_{10}$ H100-equivalents in use). Right: posterior median and 90% band of latent compute, combining the capacity index with training-run records.](figs/fig6_compute.png)

## 4.2 Empirical Strategy

*Industry frontier.* We first estimate (4) on the monthly frontier with a three-month forward difference,
$\mathbb E[\vartheta_i(t+3)-\vartheta_i(t)\mid\vartheta(t)]=\exp(c_i+\sum_jB_{ij}\vartheta_j(t)+\tau_it)$, where the trend stands in for compute growth. We use Poisson pseudo-maximum likelihood (Santos Silva and Tenreyro 2006), impose $B_{ij}\ge0$ for $i\neq j$ as Proposition 5 requires, add a ridge penalty, and compute block-bootstrap intervals.

*The identification problem.* A common acceleration in all capabilities, for example from compute growth faster than the trend allows, raises every capability's growth when every capability's level is high. Over a short sample this is hard to distinguish from complementarities. We assess the problem by simulation and design the rest of the strategy around it.

*Hierarchical Bayesian panel.* We estimate measurement and dynamics jointly. Each developer $l$ has a latent capability stock $u_{l,t}\in\mathbb R^5$ that evolves as
$$u_{l,t+1}=u_{l,t}+g_{l,t},\qquad\ln g_{l,t,i}=c_i+\gamma_{l,i}+\tau_{t,i}+\sum_jB_{ij}u_{l,t,j}+\lambda_ik_{l,t}+s_i\varepsilon_{l,t,i}.\tag{5}$$
A released model sits below its developer's stock by an exponentially distributed gap, and each benchmark result is a noisy linear function of the model's capability. Month-by-capability effects $\tau_{t,i}$ follow random walks shared by all developers. They absorb any common path, including industry-wide compute growth, published algorithmic advances, benchmark saturation, and diffusion across developers. Developer effects $\gamma_{l,i}$ absorb permanent differences. The complementarity matrix $B$ is therefore identified only from differences between developers within a month: if developer X is ahead of developer Y in coding this month, does X's agentic capability subsequently grow faster, holding compute fixed? A common trend cannot produce this pattern; a self-complementing loop can. The design measures the within-developer channel, which is the one H1 and H2 concern, and it does not estimate cross-developer diffusion. An *industry* version with a single producer and a linear trend serves as a benchmark.

Lab compute $k_{l,t}$ is treated as latent:
$$\begin{aligned}&k_{l,t+1}=k_{l,t}+r_l+s_\nu\nu_{l,t},\\&\text{cap}_{l,t}\sim N(k_{l,t},s_{\text{cap}}^2),\qquad\text{run}_j\sim N\big(k_{l(j),t(j)}+o_{\text{run}},\,s_{\text{run}}^2\big).\end{aligned}$$
Log compute follows a random walk with partially pooled developer-specific drift $r_l$. The capacity index measures it with small error, floored at 0.05 $\log_{10}$ units because the index is a step function, and training-run records measure it with a common offset and large error. Both error scales are estimated, so the data decide how much to trust each source. Developers and months without capacity data borrow strength from training runs and from the drift, and compute measurement error propagates into $B$. We compare this specification with a conventional one that uses the running maximum of training-run records. We sample with the No-U-Turn sampler (Hoffman and Gelman 2014) in NumPyro (Phan et al. 2019) and monitor convergence with the rank-normalized $\hat R$ (Vehtari et al. 2021).

*Priors.* The natural "weakly informative" prior, with $B_{ii}\sim N(0,0.5^2)$ and half-normal off-diagonals with scale 0.3, implies a prior probability of 0.9999 that $\rho>1$. The reason is that the Perron root of a non-negative matrix rises with every off-diagonal entry, and twenty small couplings add up. A researcher who checked only marginal priors would not notice that the prior had already answered H2 (cf. Gelman et al. 2017). We use an *eigenvalue-neutral* hierarchical prior: $B_{ii}=m+0.15z_i$ with $m\sim N(-0.33,0.3^2)$, and $B_{ij}=s_{\text{off}}|z_{ij}|$ with $s_{\text{off}}\sim\text{HalfNormal}(0.1)$. It implies $P(\rho>1)=0.48$ and a prior probability of 0.41 that the coding-to-agentic coefficient exceeds 0.05. Throughout, $\rho$ denotes the largest real eigenvalue of $I+B$.

*Calibration.* We test the decision rules a researcher would apply on synthetic data with known truth. We simulate ten-developer economies from three worlds: N, with no complementarities (true $\rho=0.93$) and a common accelerating trend; M, with stable complementarities ($\rho=0.97$, coding-to-agentic coefficient 0.47); and S, with mildly explosive complementarities ($\rho=1.10$). Each synthetic data set reproduces the real developers' release counts, the real benchmarks' loadings, and the real compute data's gaps. We draw 16, 10, and 6 data sets from N, M, and S and fit each with two compute measures, for 64 fits (Talts et al. 2018). The *H1 rule* declares a coding-to-agentic complementarity if $P(\text{c→a}>0.05)>0.9$; the *H2 rule* declares unbounded returns if $P(\rho>1)>0.9$.

## 4.3 Results

*Industry frontier.* All own coefficients are negative ($-0.07$ to $-0.37$). The largest complementarity runs from coding to agentic capability (0.44; 90% interval 0.02–0.53), and the dominant eigenvalue of $I+\hat B$ is 1.24 (0.99–1.30), above one in 92% of bootstrap replications (Figure 3; specification checks in Online Appendix C). Agentic growth also loads on mathematics (0.16) and visual-spatial capability (0.20), and coding growth loads on mathematics, knowledge, and agentic levels. The eigenvalue is robust to adding frontier training compute as a regressor (1.23) but sensitive to the non-negativity constraint (1.19 without it, with 63% of replications above one) and to the forecast horizon (0.97 to 1.19). Taken at face value, these estimates support both H1 and H2. Simulations show that they should not be taken at face value. With 28 months of data, a world without complementarities but with a common accelerating trend yields an eigenvalue above one in 97% of samples and a coding-to-agentic coefficient above 0.05 in 68% (Online Appendix D). The frontier estimates are what one would expect either from a supercritical network or from non-interacting capabilities that share an accelerating input. Identification improves with sample length: at 60 months the false-positive rate for the eigenvalue falls to 13%, and at 120 months to zero. Waiting a decade is one remedy; the developer panel is another.

![**Figure 3.** Industry-frontier estimate of $B=\bar A-I$ (rows: growth of capability $i$; columns: level of capability $j$). Bold entries have 90% block-bootstrap intervals that exclude zero.](figs/fig2_B.png)

*Bayesian estimates.* Table 2 collects the estimates. Joint estimation of measurement and dynamics at the industry level weakens the evidence: $P(\rho>1)$ rises from a prior of 0.48 to 0.83, and the coding-to-agentic coefficient shrinks to 0.10. The developer panel changes the picture (Figure 4). Once common month effects are removed, the posterior for H2 barely moves from the prior ($P(\rho>1)=0.45$), so the industry-level evidence for unbounded returns came from the common time path. The coding-to-agentic complementarity, by contrast, becomes larger and sharper (0.51; $P(>0.05)=0.98$). More broadly, every off-diagonal coefficient lies between 0.19 and 0.51, while own coefficients are near $-1.2$: developers that are ahead in one capability tend to grow faster in others, and strong mean reversion within each capability keeps the network near or below the threshold. Sampling is clean (no divergent transitions, $\hat R\le1.01$). The frequentist two-way fixed-effects estimator points in the same direction for H2 ($\hat\rho=-0.06$) but is uninformative: fixed effects with lagged levels are biased downward in short panels, and in simulation the estimator detects a true explosion in only a quarter of samples. With latent compute, the evidence for H2 weakens further ($P(\rho>1)=0.24$), while the H1 coefficient is unchanged (0.50; 0.14–0.91; $P(>0.05)=0.99$). The latent-compute model also reveals how poor the conventional compute measure is: estimated error scales are 0.05 $\log_{10}$ units for the capacity index and 1.41 for training-run records, more than an order of magnitude. With better compute, own-compute effects become clearly positive, with medians between 0.02 and 0.31 across capabilities; compute grows by about 0.032 $\log_{10}$ units per month, roughly 2.4-fold per year. The latent-compute fit has no divergent transitions and $\hat R\le1.03$, although the smallest effective sample size for an entry of $B$ is only 62, reflecting a trade-off between developer-specific compute drifts and the complementarities.

The pattern across specifications is instructive. As the design removes more of the common and developer-specific acceleration, first through month effects and then through better compute measurement, the evidence for H2 steadily weakens: $P(\rho>1)$ falls from 0.92 (frontier) to 0.83 (industry Bayesian), 0.45 (developer panel), and 0.24 (latent compute). The evidence for H1 strengthens once common shocks are removed and stays stable thereafter. This is what one would expect if the complementarity is real and the apparent unbounded returns reflect shared inputs. The diffuse prior illustrates the danger the eigenvalue-neutral prior avoids: under it the industry posterior for $\rho$ is 1.59, but the prior median was 2.09, so the data actually pulled the estimate down while the prior had already decided the answer.

**Table 2.** Study 1: Estimates of the H2 criterion and the H1 coefficient

| Specification | $\rho$ (90% interval) | $P(\rho>1)$ | c→a (90% interval) | $P(\text{c→a}>0.05)$ |
|---|---:|---:|---:|---:|
| Industry frontier, PPML | 1.24 (0.99–1.30) | 0.92$^a$ | 0.44 (0.02–0.53) | — |
| Industry, Bayesian | 1.17 (0.88–1.47) | 0.83 | 0.10 (0.01–0.38) | 0.71 |
| Industry, Bayesian, diffuse prior | 1.59 (1.29–1.93) | 1.00 | 0.22 (0.03–0.58) | 0.90 |
| Developer panel, two-way FE PPML | −0.06 (−0.39–0.84) | 0.00$^a$ | 0.00 (0.00–0.39) | — |
| Developer panel, Bayesian | 0.98 (0.75–1.20) | 0.45 | 0.51 (0.10–0.97) | 0.98 |
| Developer panel, Bayesian, diffuse prior | 1.10 (0.90–1.29) | 0.80 | 0.42 (0.09–0.81) | 0.98 |
| Developer panel, Bayesian, latent compute | 0.90 (0.66–1.13) | 0.24 | 0.50 (0.14–0.91) | 0.99 |
| *Prior (neutral)* | *0.43–1.58* | *0.48* | — | *0.41* |

*Notes.* $\rho$ is the largest real eigenvalue of $I+B$; c→a is the effect of the coding level on agentic growth. Bayesian rows report posterior medians and 90% credible intervals under the eigenvalue-neutral prior unless noted. $^a$Share of bootstrap replications. The two-way fixed-effects estimator is biased downward in short panels (Nickell 1981) and has little power at this sample length (Online Appendix D).

![**Figure 4.** Prior and posterior distributions of the H2 criterion under the eigenvalue-neutral prior: industry model with a linear trend, and developer panel with month effects and own compute.](figs/fig4_posterior.png)

*Calibration.* Table 3 and Figure 5 report the calibration study, excluding fits whose largest $\hat R$ for $B$ exceeds 1.1. The H1 rule is well calibrated. In the world without complementarities, it fires in none of 13 data sets with latent compute and in one of 16 with the conventional measure, and it fires in every data set from M and S. The real-data posterior therefore passes a rule whose simulated false-positive rate is about zero and whose power is about one. The H2 rule is not calibrated. Its posterior is biased upward in every world: in N, where the truth is 0.93, $P(\rho>1)$ averages 0.78 even with latent compute, and exceeds 0.9 in 38% of data sets. A high posterior probability of unbounded returns from this design is therefore not evidence for H2. The real-data value of 0.24 lies below the average in both stable worlds, and since the bias points upward, it is if anything an overstatement. The mechanism is one-sided: any acceleration shared by a developer's capabilities that compute does not capture can load only onto non-negative complementarities.

**Table 3.** Study 1: Calibration of the Bayesian developer panel

| World | Compute measure | Fits | Mean $P(\rho>1)$ | Share $>0.9$ | Mean c→a (truth) | Share $>0.9$ |
|---|---|---:|---:|---:|---:|---:|
| N ($\rho=0.93$) | Running maximum | 16 | 0.91 | 0.50 | 0.07 (0) | 0.06 |
| N | Latent | 13 | 0.78 | 0.38 | 0.07 (0) | 0.00 |
| M ($\rho=0.97$) | Running maximum | 8 | 0.61 | 0.00 | 0.39 (0.47) | 1.00 |
| M | Latent | 9 | 0.44 | 0.00 | 0.39 (0.47) | 1.00 |
| S ($\rho=1.10$) | Running maximum | 2 | 1.00 | 1.00 | 0.44 (0.47) | 1.00 |
| S | Latent | 3 | 1.00 | 1.00 | 0.45 (0.47) | 1.00 |

*Notes.* "Share $>0.9$" is the share of converged fits ($\hat R<1.1$) in which the posterior probability exceeds 0.9: $P(\rho>1)$ for H2 and $P(\text{c→a}>0.05)$ for H1. Explosive synthetic paths are hard to sample, so the S rows are indicative only.

![**Figure 5.** Calibration across 32 synthetic economies. Left: share of fits in which $P(\rho>1)>0.9$. Center: share of fits in which $P(\text{c→a}>0.05)>0.9$. Right: mean posterior median of the coding-to-agentic coefficient, with true values marked.](figs/fig7_calibration.png)

*Alternative explanations.* The H1 finding is a within-developer association, conditional on common month effects, permanent developer differences, and measured compute. Common shocks cannot produce it, and the calibration shows that developer-specific compute growth does not produce it once compute is measured well. Time-varying developer inputs other than compute, such as hiring of agent-focused researchers by coding-strong developers, could contribute; we cannot rule this out, but it would not change the managerial reading that coding leadership predicts subsequent agentic progress. Mechanical overlap between coding and agentic benchmarks would produce correlated levels, which the measurement model absorbs, rather than the dynamic pattern we estimate, in which today's coding level predicts future agentic growth.

In sum, Study 1 supports H1 and does not support H2. The self-produced complement operates through a real capability complementarity, but over 2024–2026 it was not strong enough to make returns to IT capital self-sustaining.

# 5. Study 2: Capability Complementarities in AI Use

## 5.1 Setting and Data

Study 2 moves from the developers that produce AI to the applications that deploy it. We use public usage statistics from OpenRouter (OpenRouter 2026), an API platform through which applications route requests to several hundred AI models from many developers. The applications include coding agents that run in a terminal or development environment, personal and cloud agents that carry out tasks for users, chat front ends, and role-play and game sites. Because applications can switch models with little effort, platform usage reveals which models developers of AI applications choose, and for what purposes. The setting is well suited to studying the use side of capability complementarities for three reasons. First, the decision makers are firms and individual developers building AI products, which are the adopters IS research cares about. Second, prices and capabilities are observed for the same models, so we can separate the value of capability from cost. Third, the platform records tool calls, the actions through which agentic applications have models operate software, which provides a direct behavioral measure of agentic use that does not rely on how applications describe themselves. For each listed model, OpenRouter reports daily requests, tokens, and tool calls, and the top five applications using the model, with each application's category.

We collected these statistics for all 361 listed models for the 30 days from November 5 to December 5, 2026. Of the 316 paid models with usage, 140 match a base model in our capability data, accounting for 79% of tokens on the platform. Unmatched models are mostly small open-weight models and specialized variants that are not evaluated on the benchmarks in Study 1. Our estimation sample consists of the 78 models from 13 developers with coding, agentic, and knowledge capability estimates. These models served 22.5 billion requests in the window and account for 71% of platform tokens. Capability scores are the base model's best reasoning setting from Study 1, standardized within the sample. Details of matching are in Online Appendix F.

We measure three outcomes. *Adoption* is the log of tokens served. *Agentic use intensity* is $\ln(1+\text{tool calls per request})$; tool calls are the actions through which agentic applications have a model invoke software, and the sample mean is 0.27 calls per request (standard deviation 0.20). *Agentic application share* is the share of tokens among the model's top five applications that come from agentic applications (CLI, personal, and cloud agents, IDE extensions, and programming tools); its mean is 0.62.

## 5.2 Specification

We estimate cross-sectional regressions of the form
$$\begin{aligned}y_m={}&\beta_c\,\text{coding}_m+\beta_a\,\text{agentic}_m+\beta_k\,\text{knowledge}_m\\&+\beta_{ca}\,\text{coding}_m\times\text{agentic}_m+X_m'\delta+\alpha_{l(m)}+e_m,\end{aligned}\tag{6}$$
where $X_m$ contains the log blended price per million tokens, an open-weights indicator, months since listing, and log context length, and $\alpha_{l(m)}$ are developer effects. Developer effects absorb brand, reliability, and go-to-market differences that affect adoption, so the coefficients are identified from differences among models of the same developer. Knowledge capability controls for general capability, so $\beta_c$ captures the value of coding capability beyond overall model quality. H3a predicts $\beta_c>0$ for adoption; H3b predicts $\beta_{ca}>0$ for agentic use. We report heteroskedasticity-robust standard errors; standard errors clustered by developer are similar (Online Appendix F). The three capability scores are highly correlated (0.85–0.91), which inflates standard errors but does not bias the coefficients.

## 5.3 Results

Table 4 reports the estimates, and Figure 6 illustrates them. Coding capability is the strongest predictor of adoption. Holding agentic and knowledge capability, price, and developer fixed, a one-standard-deviation increase in coding capability is associated with 1.78 more log points of tokens served (standard error 0.43), roughly six times as much usage. Agentic capability also predicts adoption (0.67), while knowledge capability does not once coding and agentic capability are controlled for. This supports H3a. Price enters with the expected negative sign: a 1% higher price is associated with about 1.15% less usage.

**Table 4.** Study 2: Capability profiles and AI use on the platform

| | Log tokens | | Agentic use intensity | | Agentic app share | |
|---|---:|---:|---:|---:|---:|---:|
| | (1) | (2) | (3) | (4) | (5) | (6) |
| Coding | 1.784** | 1.822** | 0.071* | 0.080* | 0.063 | 0.071 |
| | (0.431) | (0.426) | (0.034) | (0.034) | (0.087) | (0.088) |
| Agentic | 0.674* | 0.569 | 0.080** | 0.055* | 0.194** | 0.173** |
| | (0.307) | (0.392) | (0.029) | (0.026) | (0.062) | (0.064) |
| Knowledge | −0.815 | −0.846 | −0.090* | −0.097* | −0.014 | −0.020 |
| | (0.631) | (0.616) | (0.041) | (0.042) | (0.123) | (0.124) |
| Coding × agentic | | 0.155 | | 0.036* | | 0.031 |
| | | (0.195) | | (0.015) | | (0.036) |
| Log price | −1.152** | −1.123** | 0.022 | 0.028 | −0.068 | −0.062 |
| | (0.208) | (0.209) | (0.017) | (0.017) | (0.041) | (0.040) |
| Controls, developer effects | Yes | Yes | Yes | Yes | Yes | Yes |
| $R^2$ | 0.86 | 0.86 | 0.74 | 0.76 | 0.70 | 0.70 |

*Notes.* $N=78$ models, 13 developers. Capabilities are standardized. Agentic use intensity is $\ln(1+\text{tool calls per request})$. Controls are an open-weights indicator, months since listing, and log context length. Heteroskedasticity-robust standard errors in parentheses. \* $p<0.05$, \*\* $p<0.01$.

![**Figure 6.** Study 2. (a) Partial-residual plot of log tokens served against coding capability, net of the other regressors in column (1) of Table 4. (b) Predicted tool calls per request against coding capability for models one standard deviation below and above the mean in agentic capability, from column (4).](figs/fig8_platform.png)

In agentic use, coding and agentic capability are complements. Both raise tool calls per request (column 3), and their interaction is positive (0.036, standard error 0.015; column 4). Figure 6(b) shows what this means. For a model one standard deviation below the mean in agentic capability, moving from average to one standard deviation above average in coding capability raises predicted tool calls per request only modestly. For a model one standard deviation above the mean in agentic capability, the same move raises tool calls by considerably more. This is the supermodularity predicted by H3b. The share of a model's usage that comes from agentic applications, in contrast, tracks agentic capability (0.19 per standard deviation) and not coding capability, and the interaction is not significant (columns 5 and 6). Applications appear to choose models for agentic products on the basis of agentic capability, while coding capability raises how intensively the chosen models act.

The coefficient on knowledge capability is informative as well. Conditional on coding and agentic capability, models with stronger general knowledge are not used more and are used somewhat less intensively for tool calls. Coding capability is thus not a proxy for overall quality. What the market rewards is the specific capability through which models act on software, and its value is highest when it is combined with agentic capability. This mirrors the production side of Study 1, where coding capability raises the growth of agentic capability, and it supports the theory's premise that coding plays a special role in AI's capability network.

*Robustness.* The adoption result is robust. The coding coefficient is 1.83 (0.51) when we require at least two benchmark results per capability and 1.31 (0.37) among models listed in the last 12 months. The interaction in agentic use is positive in both subsamples (0.034 and 0.018) but not statistically significant in either (standard errors 0.021 and 0.015). We therefore regard H3a as supported and H3b as supported in the full sample but fragile. Study 2 is cross-sectional. Unobserved model attributes correlated with coding capability within a developer, such as reliability on tool-use formats or marketing aimed at developers, could contribute to the estimates. The results describe how the market values capability profiles; they do not identify the causal effect of raising a given model's coding capability.

*Linking the two studies.* The studies measure capability complementarities at different points in AI's value chain, with different data and designs, and their findings fit together. Coding capability raises the growth of agentic capability within developers (H1), raises adoption (H3a), and is complementary with agentic capability in use (H3b). A developer that invests in coding capability therefore gains twice: its future models improve faster in agentic capability, and its current models are worth more to the applications that deploy them, especially once their agentic capability is strong. The two returns reinforce each other, because better agentic capability raises the return to coding capability in use. This is the sense in which the self-produced complement is economically valuable, even though, as Study 1 shows, it has not yet made returns to IT capital unbounded.

# 6. Discussion

## 6.1 Implications for Research

Our central theoretical claim is that the complementarity view of IT value changes character when IT produces its own complement. Complementarity between IT capital and labor no longer only scales returns. Capability by capability, it decides whether the artifact's output can relax its own constraint, and the capability network decides whether the loop closes. The loop gain $\Gamma$ gives this claim a measurable form, and the numerical illustration shows that the location of substitutability can matter more than its average level. The two studies add that capability complementarities operate on both sides of the market. The same coding-to-agentic link that accelerates development within a developer also raises the value of models in use, so investments in a capability that supplies the complement create value twice.

We see four directions for IS research. First, self-complementing IT is not limited to frontier AI. Enterprise systems in which AI tools generate code, data, or models that improve the tools, and platforms whose models are trained on data generated by users responding to earlier models, have the same structure, and the loop-gain framework can be adapted to ask when such loops are bounded. Second, capability measurement deserves attention as an IS problem: our results depend less on estimators than on how capabilities and compute are measured, and the unit-invariance result shows how theory can discipline measurement. Third, the calibration approach, which tests decision rules on synthetic data that reproduce the real data's gaps, is broadly useful for IS studies with short, noisy series of artifact performance. Fourth, whenever a study's target is a nonlinear function of many parameters, such as a stability condition or a network multiplier, marginal priors that look innocuous can imply a strong prior on the target, and researchers should check the implied prior directly.

## 6.2 Implications for Practice and Policy

For AI developers and investors, coding capability is not only a product but also an input. It accelerates a developer's progress in agentic capability (Study 1) and is the strongest capability predictor of adoption on an open platform (Study 2). Its value is understated if it is assessed only by the revenue of coding products. Developers allocating research effort across capabilities, and investors comparing developers, should weigh coding capability by its effects on other capabilities and on the value of deployments, not only by its direct use. Because Study 2 shows that agentic applications select models on agentic capability while coding capability raises how intensively they act, developers that lead in coding but lag in agentic capability may capture less of the agentic market than their coding scores suggest. At the same time, calibrated evidence does not support investment theses that assume capability growth has become independent of compute: returns to IT capital were bounded over 2024–2026, and own-compute effects are positive. As data centers run into power constraints, Theorem 3 implies that the return to further physical expansion falls toward the return on chip efficiency, and the capability multiplier becomes the main lever a developer controls.

For firms that adopt AI, Study 2 suggests that models' coding and agentic capabilities should be evaluated jointly when choosing models for agentic applications, because their value in such applications is complementary. Theorem 4 cautions against extrapolating from the fastest-improving capabilities to the slowest: progress on tasks that depend on physical experimentation or proprietary data is governed by those tasks' own bottlenecks.

For policymakers, lab-level compute is both decisive for inference and poorly measured. Training-run records, the most commonly cited source, have an estimated error of more than an order of magnitude as a measure of a developer's compute, whereas satellite-based capacity data are far more informative. Compute reporting regimes would benefit from capacity-based measures and from disclosure of which developers use which facilities. Monitoring the capability network itself, by re-estimating the H1 coefficient and the H2 criterion as data accumulate, is a low-cost complement to compute-based monitoring.

## 6.3 Limitations

Several limitations qualify the findings. Capability units are standard deviations of the cross-model distribution, so only the sign of the H2 criterion is identified, and benchmark assignment to capabilities is a modeling choice. The developer panel is short (35 months) and small (ten developers), and the compute index omits rented capacity without named users and the three Chinese developers in the sample. The H1 finding is conditional on common shocks and measured compute, and time-varying developer inputs could contribute to it. The calibration covers three worlds and 32 synthetic economies, and the explosive world converged in only a minority of fits. Study 2 uses a 30-day cross-section of one platform, which may over-represent developers and cost-sensitive applications relative to enterprise contracts negotiated directly with AI developers, and its estimates are associations. Finally, the theory assumes monotone dynamics and non-negative complementarities; negative complementarities, for example from reallocating research capacity between capabilities, would require different tools.

# 7. Conclusion

IS research has long held that the value of IT capital depends on scarce complements. Frontier AI tests this view in an extreme case, because the artifact can produce its own complement. We showed that in this case returns to IT capital are unbounded if and only if a loop gain exceeds one, that the complementarity between compute and labor decides capability by capability whether the artifact can feed this loop, and that power constraints shift the returns to infrastructure toward chip efficiency. Empirically, the self-produced complement is real and valuable: coding capability accelerates the growth of agentic capability within AI developers and raises the value of models in use, where coding and agentic capability are complements. But calibrated evidence does not show that the loop has yet made returns to IT capital self-sustaining. As more data accumulate and compute measurement improves, the theory and methods developed here can track whether and when that changes.

**Use of generative AI.** In accordance with the INFORMS publication ethics policy, the authors disclose that a generative AI system was used to assist with code development, data collection and analysis, and drafting and editing of the manuscript. The authors reviewed, verified, and take full responsibility for all content, analyses, and references.

**Data and code availability.** Capability and compute data are publicly available from Epoch AI under a CC BY 4.0 license; platform usage statistics are publicly displayed by OpenRouter. Code that reproduces every number, table, and figure will be made available upon publication (and to reviewers upon request through the editor).

# References

Aghion P, Jones BF, Jones CI (2019) Artificial intelligence and economic growth. Agrawal A, Gans J, Goldfarb A, eds. *The Economics of Artificial Intelligence: An Agenda* (University of Chicago Press, Chicago), 237–282.

Aral S, Brynjolfsson E, Wu L (2012) Three-way complementarities: Performance pay, human resource analytics, and information technology. *Management Sci.* 58(5):913–931.

Berente N, Gu B, Recker J, Santhanam R (2021) Managing artificial intelligence. *MIS Quart.* 45(3):1433–1450.

Berman A, Plemmons RJ (1994) *Nonnegative Matrices in the Mathematical Sciences* (SIAM, Philadelphia).

Bharadwaj AS (2000) A resource-based perspective on information technology capability and firm performance: An empirical investigation. *MIS Quart.* 24(1):169–196.

Bresnahan TF, Brynjolfsson E, Hitt LM (2002) Information technology, workplace organization, and the demand for skilled labor: Firm-level evidence. *Quart. J. Econom.* 117(1):339–376.

Brynjolfsson E, Hitt L (1996) Paradox lost? Firm-level evidence on the returns to information systems spending. *Management Sci.* 42(4):541–558.

Brynjolfsson E, Li D, Raymond L (2025) Generative AI at work. *Quart. J. Econom.* 140(2):889–942.

Brynjolfsson E, Rock D, Syverson C (2021) The productivity J-curve: How intangibles complement general purpose technologies. *Amer. Econom. J. Macroeconom.* 13(1):333–372.

Burnell R, Hao H, Conway ARA, Hernández-Orallo J (2023) Revealing the structure of language model capabilities. Preprint, arXiv:2306.10062.

Davidson T (2023) What a compute-centric framework says about takeoff speeds. Report, Open Philanthropy.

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

Milgrom P, Roberts J (1990) The economics of modern manufacturing: Technology, strategy, and organization. *Amer. Econom. Rev.* 80(3):511–528.

Nickell S (1981) Biases in dynamic models with fixed effects. *Econometrica* 49(6):1417–1426.

OpenRouter (2026) Model usage statistics and application rankings. Accessed December 2026, https://openrouter.ai/rankings.

Peng S, Kalliamvakou E, Cihon P, Demirer M (2023) The impact of AI on developer productivity: Evidence from GitHub Copilot. Preprint, arXiv:2302.06590.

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
