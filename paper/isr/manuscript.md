---
title: "When IT Produces Its Own Complement: Compute, AI Capability Spillovers, and the Limits of Recursive Self-Improvement"
subtitle: "Manuscript submitted to *Information Systems Research* (Research Article)"
---

**Abstract.** IS research has long held that IT capital creates value only in combination with scarce complements, above all skilled labor. Frontier AI departs from this pattern because the artifact can supply its own complement: AI systems increasingly do the research work that improves AI. We ask how the value of IT capital changes when IT produces its own complement. We develop a theory of self-complementing IT in which compute is the IT capital, AI capability has several interacting dimensions, and the research labor that complements compute grows with the systems' own coding ability. The theory reduces the question of whether returns to IT capital are bounded to a single number, a loop gain. Whether compute and AI labor are complements or substitutes in each capability decides which capabilities can drive the loop, and once data-center power is capped, returns to infrastructure are tied to chip efficiency. The theory predicts that capability complementarities should appear both where AI is produced and where it is used. Study 1 tracks the capabilities of ten AI developers using 4,330 benchmark results, a hierarchical Bayesian panel with month effects, satellite-based compute measures, and a calibration exercise on 32 synthetic economies. A developer's coding capability raises the later growth of its agentic capability (posterior median 0.50; calibrated false-positive rate near zero), but the evidence does not support unbounded returns over 2024–2026 (posterior probability 0.24). Study 2 relates the capability profiles of 78 models to their usage on a large AI API platform. Holding agentic and general capability fixed, a one-standard-deviation increase in coding capability goes with about six times as many tokens served, and coding and agentic capability are complements in agentic use. The self-produced complement is real and valuable, but it has not yet made returns to IT capital self-sustaining.

**Keywords:** IT value; complementarity; artificial intelligence; compute; recursive self-improvement; AI platforms; capability measurement; Bayesian panel models

\newpage

# 1. Introduction

For three decades, IS research has returned to a simple lesson: IT capital rarely creates value by itself. Computers pay off when firms also invest in the skilled people, work practices, and intangible assets needed to use them (Brynjolfsson and Hitt 1996, Bresnahan et al. 2002, Melville et al. 2004, Tambe and Hitt 2012). The same lesson explains why returns to IT are bounded. A firm can keep buying hardware, but sooner or later it runs short of people who know what to do with it, and each additional dollar of IT capital earns less than the one before.

Frontier AI puts pressure on this lesson in an unusual way. AI developers spend most of their capital on compute, the chips and data centers on which models are trained and run, and the main complement to that compute is research labor. A growing share of this labor is now done by AI systems: models write much of the code in AI labs, run experiments, and analyze the results, and their output goes into the next generation of models. In the language of IS research, the artifact has begun to produce its own complement. If it does so well enough, the usual bound on returns could disappear: more compute would yield better models, better models would supply more research labor, and more research labor would make compute more productive still. The AI industry calls this possibility *recursive self-improvement*. It is part of the rationale for the largest IT investment program in history and a recurring theme in debates about how advanced AI should be governed.

This paper asks a question that IS theory is well placed to answer: *How does the value of IT capital change when the IT artifact produces its own complement?*

A thought experiment shows why the classic answer may no longer hold. Imagine a firm that buys software able to train the employees who use it. Each purchase adds skilled users, and each skilled user raises the value of the next purchase. Whether this process levels off depends on how well trained users can stand in for the software, and on whether learning one task makes employees better at the task that trains them. Our theory makes both ideas precise for AI and shows how they combine.

We call AI an instance of *self-complementing IT*. The theory keeps the standard IS view in which compute is IT capital, research labor is its complement, and the ease of substituting one for the other governs returns. It adds two features. First, research labor is supplied by the artifact: its quantity equals the systems' research ability multiplied by the compute on which they run. Second, AI capability has several dimensions, such as coding, mathematics, and agentic task execution, and progress in one can make progress in another easier. We call these links *capability complementarities*. Whether returns to IT capital are bounded then comes down to one number, the *loop gain*: how much an extra unit of AI-supplied research labor ultimately raises the AI's own research ability, after its effects have worked their way through the links between capabilities. If the loop gain exceeds one, a fixed stock of compute produces ever faster improvement; otherwise the classic bound holds (Theorem 1, Proposition 2). The substitutability of compute and labor, which in classic IT value theory only scales returns, decides capability by capability whether that capability can feed the loop at all, so *where* AI labor can substitute for compute matters more than how much it can on average. Once data centers are limited by power, returns to building more of them are tied to chip efficiency (Theorem 3), and AI surpasses human performance in every capability only if no capability depends on a complement the AI cannot produce for itself (Theorem 4).

The theory points to the link between coding and agentic capability, on both sides of the market. In production, coding is the channel through which the artifact supplies research labor, so a developer whose models are stronger in coding should later improve faster in agentic capability (H1). Whether such complementarities make returns to IT capital self-sustaining is an open question, which we state as a hypothesis to be tested (H2). In use, agentic applications require models to write and run code, so the value of a model in such applications should depend on its coding and agentic capability jointly (H3).

Study 1 tests H1 and H2 with 4,330 benchmark results for 943 models from the Epoch AI Benchmarking Hub. Because benchmark scores have no natural units, we derive an estimating equation whose test for unbounded returns does not depend on units (Proposition 5). Industry-level estimates appear to support self-sustaining growth, but simulations show that over a short period capabilities that share an accelerating input such as compute look exactly like capabilities that feed each other. We therefore follow ten AI developers month by month in a hierarchical Bayesian panel whose month effects absorb everything the developers have in common, measure each developer's compute from satellite-based data-center records and training runs, and test the procedure on 32 synthetic economies. A developer's coding capability raises the later growth of its agentic capability (posterior median 0.50; posterior probability 0.99 that the effect exceeds 0.05), and the decision rule behind this conclusion never fires in simulated economies without the effect and always fires when it is present. The criterion for unbounded returns, in contrast, is biased upward in every simulated world, and its posterior probability in the real data is only 0.24. The evidence supports H1 but not H2.

Study 2 tests H3 with usage data from OpenRouter, a large platform through which applications send requests to hundreds of AI models. Across 78 models, and controlling for price, developer, and other attributes, coding capability is the strongest predictor of adoption: a one-standard-deviation increase goes with about six times as many tokens served. In agentic use, measured by tool calls per request, coding and agentic capability are complements.

The paper makes three contributions. First, it extends the complementarity view of IT value to IT that produces its own complement, showing that the elasticity of substitution between IT capital and labor determines whether returns to IT capital are bounded and that the answer depends on a network of capabilities rather than on any single elasticity. Second, it offers methods for studying IT artifacts whose performance is measured on arbitrary scales over short periods: a unit-free test, a check on what priors imply for network-level quantities, and a panel design whose decision rules are calibrated on synthetic data. Third, it provides, to our knowledge, the first estimates of capability complementarities in both the production and the use of AI, with a careful account of what current data can and cannot establish.

Section 2 reviews the relevant literature. Section 3 develops the theory and derives the hypotheses. Sections 4 and 5 report Studies 1 and 2. Section 6 discusses implications and limitations, and Section 7 concludes. Proofs, data details, and additional results are in the online appendix.

# 2. Theoretical Background

## 2.1 IT Value and Complementarity

Early research on the productivity paradox found little return to IT spending, but better firm-level data later showed that IT capital earns substantial returns (Brynjolfsson and Hitt 1996), and the subsequent explanation for why some firms earn far more than others has consistently been complements. IT, workplace reorganization, and skilled labor are complements (Bresnahan et al. 2002); returns to IT investment trace to IT labor (Tambe and Hitt 2012); IT resources create value only together with complementary organizational resources (Melville et al. 2004, Bharadwaj 2000); and general-purpose technologies require large intangible investments (Aral et al. 2012, Brynjolfsson et al. 2021).

The formal basis for this literature is the theory of complementarity (Milgrom and Roberts 1990), which has two implications for our analysis. In production, the elasticity of substitution between IT capital and its complement determines whether expanding capital alone runs into diminishing returns. In use, complementarity implies supermodularity: the effect of one attribute on performance rises with the level of the other. Both implications carry over to AI, with a twist the classic theory did not anticipate: the complement can be produced by the output of the capital good itself.

## 2.2 AI as Self-Complementing IT

Berente et al. (2021) characterize AI by its autonomy, learning, and inscrutability. Most IS research on AI studies its use in organizations, and field evidence shows that generative AI raises worker productivity, especially in software development and customer service (Peng et al. 2023, Brynjolfsson et al. 2025). We focus on a consequence of autonomy further upstream: when AI systems carry out the research that improves AI, the artifact supplies the complementary labor that IT value research has treated as an outside, scarce input. This raises two questions existing IS theory does not answer: whether investing in such IT capital can create its own complement fast enough to make returns unbounded, and which of the artifact's unevenly developed capabilities supply the complement and which benefit from it.

## 2.3 Economic Models of AI-Driven Growth

Economists have long asked whether automating research could produce explosive growth. Aghion et al. (2019) show in task-based models that bottlenecks can prevent such explosions unless essential tasks are automated, and Jones (2026) gives a corrected condition for growth to become infinite in finite time. Semi-endogenous growth models (Jones 1995) underlie estimates of the returns to AI software research (Erdil et al. 2024) and models of a software-driven takeoff (Davidson 2023, Davidson and Houlden 2025); Erdil and Besiroglu (2023) and Trammell and Korinek (2023) survey this work. Whitfill and Wu (2025) show that whether compute bottlenecks prevent an explosion depends on the elasticity of substitution between compute and research labor. Liu and Ma (2021) show that the spectral radius of an innovation network separates endogenous from semi-endogenous growth, and Davidson et al. (2026) extend this idea to finite-time explosion in networks with automated research.

Our theory is closest to Davidson et al. (2026), whose spectral criterion and balanced growth path correspond to our Theorems 1 and 3 without self-supplied labor (Online Appendix A, Remark A1). We add an endogenous labor channel whose strength differs by capability, which nests the conditions of Whitfill and Wu (2025) and yields the loop gain, together with a bound on returns under a power cap, a characterization of capabilities trapped below human level, and measurement results that make the theory testable. Where this literature calibrates with assumed parameters, we estimate the key quantities from data.

## 2.4 Measuring AI Capabilities

Research on the structure of AI capabilities is mostly cross-sectional. Principal component and factor analyses of benchmark scores find a few underlying dimensions (Ruan et al. 2024, Burnell et al. 2023), Ho et al. (2025) build a single index across benchmarks, METR (2025) compares growth rates across domains, and scaling-law research relates capability to compute (Kaplan et al. 2020, Hoffmann et al. 2022, Sevilla et al. 2022). None of these studies estimates how the level of one capability affects the growth or the use of another. Two features of benchmark data shape our approach: benchmarks saturate and are replaced, so continuous series must be built with a latent-variable model, and scores have no common units, so any test must be unit-free.

# 3. A Theory of Self-Complementing IT

## 3.1 Setup

We start with the idea in words. An AI developer owns compute. Its models have several capabilities, one of which, research ability, lets them do the work of improving AI. The amount of AI research labor available is the models' research ability times the compute they run on, so better models and more compute both mean more labor. Each capability improves at a rate that depends on its own level, on the levels of the other capabilities, and on a combination of compute and research labor. The question is whether this system, left with a fixed amount of compute, slows down or speeds up without limit.

Formally, let $x(t)\in\mathbb R^d_{>0}$ be the vector of the artifact's capabilities, with logs $u=\ln x$. Dimension 1 is research ability, the capability through which AI systems do the work of improving AI; its closest observable proxy is coding. IT capital is compute $K(t)$. The complementary input is research labor, and the defining feature of self-complementing IT is that this labor is supplied by the artifact:
$$L(t)=x_1(t)\,K(t).$$
Following Whitfill and Wu (2025), we treat human research labor as small relative to automated labor in the regime of interest. Each capability evolves as
$$\dot x_i=\theta_i\,x_i^{\phi_i}\prod_{j\neq i}x_j^{a_{ij}}\,F_i(K,L)^{\lambda_i},\qquad F_i(K,L)=\big(\gamma_iK^{\rho_i}+(1-\gamma_i)L^{\rho_i}\big)^{1/\rho_i},\tag{1}$$
with $\rho_i=(\sigma_i-1)/\sigma_i$ and the Cobb–Douglas form as the limit at $\sigma_i=1$. The first factor, $x_i^{\phi_i}$, captures how a capability's own level affects its progress: harder problems remain as a field advances, so $\phi_i$ is typically below one. The second factor captures capability complementarities. The matrix $A=(a_{ij})$, with $a_{ii}=\phi_i$, collects these terms, and $a_{ij}>0$ means that a higher level of capability $j$ makes it easier to improve capability $i$. The third factor is the research input, a combination of compute and labor with weight $\lambda_i$. We assume $A\ge0$, $\theta_i>0$, $\lambda_i\in(0,1]$, and $\gamma_i\in(0,1)$.

The elasticity of substitution $\sigma_i$ is the classic IT value parameter, now specific to each capability. When $\sigma_i<1$, compute and research labor are complements in improving capability $i$. Adding automated researchers without adding compute then eventually yields nothing, because every idea must be tested in compute-intensive experiments. When $\sigma_i>1$, they are substitutes: researchers can work around compute limits, for example by designing more informative experiments or by reusing results. Let $s_i$ equal $0$, $1-\gamma_i$, or $1$ as $\sigma_i$ is below, equal to, or above one, and define the *effective coupling matrix*
$$\bar A=A+(\lambda\circ s)\,e_1^\top.\tag{2}$$
The second term adds $s_i\lambda_i$ to the first column of $A$. It is the self-complementing channel. Research ability supplies labor to the work on capability $i$, but this labor helps in the long run only to the extent that it can substitute for compute there. Where compute is a strict bottleneck ($s_i=0$), the channel is shut. Along any solution, (1) can be written as
$$\dot u_i=\theta_i\,\psi_i(t)\,K^{\lambda_i}\exp\big(((\bar A-I)u)_i\big),\tag{3}$$
where $\psi_i(t)$ stays between two positive constants (Lemma A1). Up to these bounded factors, the log of each capability's growth rate is a linear function of all log capabilities, with slope matrix $\bar A-I$. This linear structure is what makes the theory both tractable and testable.

## 3.2 When Are Returns to IT Capital Unbounded?

**Theorem 1.** *Let $K$ be constant and $\bar A$ irreducible. (i) If $\rho(\bar A)>1$, capability (in the sense of a weighted geometric mean with weights given by the left Perron vector of $\bar A$) diverges in finite time. (ii) If $\rho(\bar A)<1$, every capability is bounded by a polynomial in $t$.*

Here $\rho(\bar A)$ is the spectral radius, the largest eigenvalue of $\bar A$. A useful way to read it is as the factor by which the system amplifies a small improvement each time the improvement travels around the network of capabilities and labor. If the factor exceeds one, each round returns more than it started with, and improvement compounds. If it is below one, each round returns less, and improvement fades. Part (i) of the theorem thus says that a fixed stock of IT capital can generate unbounded capability, because the self-produced complement makes each unit of compute ever more productive. Part (ii) is the classic case, in which the complement eventually binds. With a single capability, the theorem reproduces the conditions of Whitfill and Wu (2025): unbounded returns require $\phi>1$ if $\sigma<1$, $\phi+(1-\gamma)\lambda>1$ if $\sigma=1$, and $\phi+\lambda>1$ if $\sigma>1$.

The contrast with classic IT value theory deserves to be stated plainly. In the classic case, returns to IT capital are bounded because the complement comes from outside the system, at a cost, and in limited supply. A firm can raise the bound by hiring, training, or reorganizing, but the bound remains. With self-complementing IT, the bound is set by technological parameters, namely the substitutability of compute and labor and the strength of capability complementarities, and these may change as the artifact improves. A system can therefore move from bounded to unbounded returns without any increase in IT capital, simply because its capabilities have improved in the dimensions that supply the complement. This is why the question is empirical, and why answering it requires estimates of capability complementarities rather than of aggregate returns alone.

The spectral radius summarizes the whole network, but it hides the role of the labor channel. The next result brings that role into the open.

**Proposition 2 (loop gain).** *Suppose $\rho(A)<1$ and $\bar A$ is irreducible, and let $\Gamma=e_1^\top(I-A)^{-1}(\lambda\circ s)$. Then $\rho(\bar A)<1$ if $\Gamma<1$ and $\rho(\bar A)>1$ if $\Gamma>1$.*

The proposition can be read as a story with three steps. Suppose research ability rises a little, so the artifact supplies a little more research labor. In the first step, this labor raises progress in every capability where it can substitute for compute, in proportion to $\lambda_i s_i$. In the second step, these gains spread through the network of capability complementarities: a gain in one capability makes other capabilities easier to improve, and so on. The matrix $(I-A)^{-1}=I+A+A^2+\cdots$ adds up all these rounds of spillovers. In the third step, we ask how much of the total comes back to research ability, the source of the labor. That amount is the loop gain $\Gamma$. If $\Gamma$ exceeds one, the extra labor generates more than enough research ability to replace itself, and returns to IT capital are unbounded.

The proposition shows precisely how the classic logic of complementarity changes. In the classic setting, complementarity between capital and labor bounds returns because labor comes from outside. With self-complementing IT, the same complementarity decides, capability by capability, whether the artifact's output can relax its own constraint. And because the loop runs through the network, a single capability with a strong path back to research ability can push $\Gamma$ above one even if compute and labor are complements everywhere else.

## 3.3 A Numerical Illustration

A two-capability example makes these ideas concrete. Let dimension 1 be coding and dimension 2 agentic capability, with
$$A=\begin{pmatrix}0.5&0.1\\0.4&0.6\end{pmatrix},\qquad\lambda=(0.5,\,0.5).$$
Coding spills over strongly into agentic capability ($a_{21}=0.4$), agentic capability spills back only weakly into coding ($a_{12}=0.1$), and the network of capabilities on its own is subcritical ($\rho(A)=0.76$). Table 1 shows how returns change depending on which capabilities allow AI labor to substitute for compute.

**Table 1.** Loop gain and returns to fixed IT capital in a two-capability example

| Substitutable capabilities ($\sigma_i>1$) | $\Gamma$ | $\rho(\bar A)$ | Returns to fixed compute |
|---|---:|---:|---|
| None (compute bottleneck everywhere) | 0.00 | 0.76 | Bounded (polynomial growth) |
| Agentic only | 0.31 | 0.85 | Bounded |
| Both Cobb–Douglas ($\sigma_i=1$, $\gamma_i=0.5$) | 0.78 | 0.94 | Bounded |
| Coding only | 1.25 | 1.08 | Unbounded (finite-time explosion) |
| Both | 1.56 | 1.16 | Unbounded |

*Notes.* $\Gamma=e_1^\top(I-A)^{-1}(\lambda\circ s)$; $\rho(\bar A)$ is the spectral radius of the effective coupling matrix (2).

The table carries a simple message: where substitution is possible matters more than how much of it there is. If AI labor can substitute for compute in coding alone, returns are unbounded. If it can do so in agentic capability alone, they are not, because labor that improves agentic capability feeds back into research ability only through the weak link $a_{12}$. Moderate substitutability in both capabilities leaves the system just below the threshold, where small changes in parameters could tip it over. Averages of substitutability across tasks would therefore be a poor guide to whether the loop closes.

The example also shows what capability complementarities are worth when compute grows. Suppose compute is a bottleneck in every capability and grows at rate $\kappa$. Capabilities then grow at the constant rates $(I-\bar A)^{-1}\lambda\kappa=(1.56,\,2.81)\kappa$. Without any network effects, compute alone would contribute $0.5\kappa$ to each. The network multiplies this contribution about threefold for coding and more than fivefold for agentic capability, which benefits from its link to coding.

## 3.4 Infrastructure Versus Efficiency

**Theorem 3.** *Let $K(t)=K_0e^{\kappa t}$ and $\rho(\bar A)<1$. System (3) has a balanced growth path with growth vector $g=(I-\bar A)^{-1}\lambda\kappa\ge0$. If compute is the product of power and energy efficiency, $K=P\eta$, and power is bounded, then long-run compute growth is at most the growth rate $g_\eta$ of energy efficiency, and long-run capability growth is at most $(I-\bar A)^{-1}\lambda g_\eta$.*

The theorem separates two kinds of IT investment that public discussion often runs together. Building data centers raises the power $P$ available for computation and can make compute grow faster than chip efficiency, but only until power runs out. After that, the long-run pace of improvement is set by chip efficiency and by the capability multiplier $(I-\bar A)^{-1}$. For a developer choosing between physical expansion and investments that strengthen capability complementarities, the multiplier makes the trade-off explicit: once power binds, a stronger network is the only way to convert a given improvement in chips into faster capability growth.

## 3.5 The Slowest Complement

Organizations care less about unbounded growth in the abstract than about when AI will match people across the tasks they need done. Let $h$ be a vector of human performance levels and consider a monotone map from one generation of models to the next, $x_{n+1}=\mathcal F(x_n)$, with $\mathcal F(x_0)\ge x_0$. A *partial trap* is a set of capabilities $J$ and a ceiling $c_J$, with $c_i\le h_i$ for some $i\in J$, such that $\mathcal F_J(c_J,y_{-J})\le c_J$ for every level $y_{-J}$ of the other capabilities. In words, the capabilities in $J$ cannot rise above the ceiling, however strong the other capabilities become.

**Theorem 4.** *Capabilities exceed $h$ in every dimension after finitely many generations if and only if no partial trap exists.*

A partial trap arises when some capabilities depend on a complement that the artifact cannot produce, such as physical experimentation or proprietary data. Unbounded growth in research ability guarantees human-level performance everywhere only if no such trap exists. Even without a trap, the time it takes to surpass human performance in every dimension is set by the slowest capability, so fast progress in the most visible capabilities says little about when the rest will follow.

## 3.6 Hypotheses

The theory implies that capability complementarities, in particular the link from coding to agentic capability, shape both the production and the use of AI. In production, coding is the channel through which the artifact supplies its complement: AI systems contribute to AI research mainly by writing and running code. If coding capability makes other capabilities easier to improve ($a_{i1}>0$ for $i\neq1$), a developer whose models are stronger in coding should subsequently improve faster in other capabilities. The link to agentic capability is the most direct case, because the scaffolding, tools, and environments in which agents are trained are all software.

**H1 (production complementarity).** *Within an AI developer, a higher level of coding capability increases the subsequent growth of agentic capability, controlling for compute and common shocks.*

Whether complementarities make returns to IT capital unbounded is the central claim of the argument for recursive self-improvement; we state it as a hypothesis to be tested, not as an expectation.

**H2 (unbounded returns).** *The network of capabilities is supercritical: $\rho(\bar A)>1$.*

In use, agentic applications have models plan and carry out multi-step tasks with software tools, which requires writing, calling, and debugging code. Coding capability should therefore make a model more valuable for agentic use, and, by supermodularity, more so the stronger its agentic capability.

**H3 (use complementarity).** *(a) Holding other capabilities fixed, AI models with higher coding capability are adopted more widely. (b) Coding and agentic capability are complements in agentic use: the effect of coding capability on agentic use increases with agentic capability.*

If H1 and H3 both hold, investments in coding create value twice, in the lab and in the market; H2 asks whether the first channel is strong enough to make IT capital self-sustaining.

## 3.7 From Theory to Data

Benchmark scores have no natural units: a coding score can be rescaled or shifted without changing anything about the model. The following result shows how to estimate the theory and which conclusions survive arbitrary units.

**Proposition 5.** *(a) Taking logs of (3) gives*
$$\ln\dot u_i(t)=c_i+\big((\bar A-I)u(t)\big)_i+\lambda_i\ln K(t)+\varepsilon_i(t).\tag{4}$$
*(b) If capabilities are observed only up to dimension-specific positive affine transformations, (4) holds on the observed scales with slope matrix $(\bar A-I)S$ for an unknown positive diagonal $S$. If $B=\bar A-I$ has non-negative off-diagonal entries, $B$ and $BS$ have spectral abscissae of the same sign, so the test $\rho(\bar A)\gtrless1$ is identified from scores in arbitrary units.*

Part (a) gives the estimating equation and shows that compute must be in it; otherwise acceleration driven by compute, which is common to all capabilities, is wrongly attributed to complementarities. Part (b) shows that rescaling the scores changes the size of the coefficients but not the answer to H2, provided complementarities are non-negative. The sign of the criterion is identified; magnitudes such as the time until human level is reached are not, and we limit our claims accordingly.

# 4. Study 1: Capability Complementarities in AI Production

## 4.1 Data

*Capabilities.* We use the Epoch AI Benchmarking Hub (Epoch AI 2026a), retrieved in December 2026. We assign 56 benchmarks to five capabilities by their content: coding (13 benchmarks, including SWE-bench Verified, Terminal-Bench, and METR time horizons), mathematics (9), knowledge and scientific reasoning (18), agentic task execution (10, including OSWorld, The Agent Company, and GDPval), and visual-spatial reasoning (6, including ARC-AGI). For each model and benchmark we keep the best reported setting, rescale the score so that it runs from the random-guessing baseline to the maximum, clip it to $[0.01,0.99]$, and take logits. This gives 4,330 results for 943 models.

Because benchmarks saturate and are replaced by harder ones, we build continuous series with a latent-variable model in which each benchmark measures one capability,
$$\operatorname{logit}p_{mb}=a_b\,\vartheta_{m,d(b)}+c_b+e_{mb},$$
where $\vartheta_{m,d}$ is model $m$'s capability in dimension $d$, and $a_b$ and $c_b$ are the benchmark's sensitivity and difficulty. Models evaluated on both older and newer benchmarks place all benchmarks of a dimension on a common scale. The standardized scores fit the data well (logit RMSE 0.36, $R^2=0.965$). The model is the multidimensional analogue of Ho et al. (2025), with dimensions fixed by content. Five capabilities balance closeness to the theory against the number of benchmarks per dimension; each corresponds to a distinction developers draw in model documentation and is measured by at least six overlapping benchmarks (alternative assignments in Online Appendix C.4). For each capability and month, the industry frontier is the highest score among all models released by then (Figure 1).

![**Figure 1.** Frontier capability by dimension, August 2024 to November 2026. Units are standard deviations of the cross-model distribution.](figs/fig1_frontier.png)

*Developers and compute.* We assign models to ten developers (OpenAI, Anthropic, Google DeepMind, Alibaba, DeepSeek, Meta, xAI, Mistral AI, Moonshot, and Z.ai), which account for 3,544 results on 743 models released between January 2024 and November 2026. Developers rarely disclose their compute, so we combine two sources. Training-run records (Epoch AI 2026c) are sparse: 5 for OpenAI, 2 for Anthropic, and 4 for xAI in our window. The Epoch AI Frontier Data Centers hub (Epoch AI 2026b) reconstructs large AI data centers from satellite imagery, permits, and disclosures, giving each site's capacity over time and its users. We divide each site's capacity equally among its users (Online Appendix B). The resulting index covers six developers but none of DeepSeek, Moonshot, or Z.ai (Figure 2).

![**Figure 2.** Lab compute. Left: capacity index from frontier data-center timelines ($\log_{10}$ H100-equivalents in use). Right: posterior median and 90% band of latent compute, combining the capacity index with training-run records.](figs/fig6_compute.png)

## 4.2 Empirical Strategy

*Industry frontier.* As a first step, we estimate (4) on the monthly frontier series. The outcome is the three-month change in each capability, and we model its expected value as
$\mathbb E[\vartheta_i(t+3)-\vartheta_i(t)\mid\vartheta(t)]=\exp(c_i+\sum_jB_{ij}\vartheta_j(t)+\tau_it)$, where a linear time trend stands in for compute growth. We use Poisson pseudo-maximum likelihood (PPML; Santos Silva and Tenreyro 2006), which handles the multiplicative form and small or zero changes well. We impose $B_{ij}\ge0$ for $i\neq j$, as Proposition 5 requires, add a ridge penalty, and compute confidence intervals with a block bootstrap.

*The identification problem.* The frontier estimates face a basic difficulty. Suppose capabilities do not affect each other at all, but all of them benefit from a common input, such as compute, that grows faster than a linear trend allows. Then in months when every capability is high, every capability also grows fast, simply because both reflect the same underlying acceleration. Over a short sample, this pattern is hard to distinguish from genuine complementarities. We assess the problem by simulation and build the rest of the strategy around it.

*Hierarchical Bayesian panel.* The solution is to compare developers with one another within the same month. We estimate the measurement model and the dynamics jointly. Each developer $l$ has a latent capability stock $u_{l,t}\in\mathbb R^5$ that evolves as
$$u_{l,t+1}=u_{l,t}+g_{l,t},\qquad\ln g_{l,t,i}=c_i+\gamma_{l,i}+\tau_{t,i}+\sum_jB_{ij}u_{l,t,j}+\lambda_ik_{l,t}+s_i\varepsilon_{l,t,i}.\tag{5}$$
A model released by the developer sits below the developer's capability stock by a random, exponentially distributed gap, and each benchmark result is a noisy linear function of the model's capability. The month-by-capability effects $\tau_{t,i}$ follow random walks shared by all developers and absorb any common path, including industry-wide compute growth, published algorithmic advances, benchmark saturation, and the spread of ideas across developers; the developer effects $\gamma_{l,i}$ absorb permanent differences. $B$ is therefore identified only from differences between developers in the same month: if developer X is ahead of developer Y in coding this month, does X's agentic capability subsequently grow faster, holding compute fixed? A common trend cannot produce such a pattern; a self-complementing loop can. The design measures the channel within each developer, which is the one H1 and H2 concern, and does not estimate spillovers between developers.

We treat each developer's compute $k_{l,t}$ as a latent variable as well:
$$\begin{aligned}&k_{l,t+1}=k_{l,t}+r_l+s_\nu\nu_{l,t},\\&\text{cap}_{l,t}\sim N(k_{l,t},s_{\text{cap}}^2),\qquad\text{run}_j\sim N\big(k_{l(j),t(j)}+o_{\text{run}},\,s_{\text{run}}^2\big).\end{aligned}$$
Log compute follows a random walk with a partially pooled, developer-specific drift $r_l$. The capacity index measures it with small error (floored at 0.05 $\log_{10}$ units because the index moves in steps), and training-run records measure it with a common offset and larger error. Both error scales are estimated, so the data decide how much to trust each source, and uncertainty about compute carries through to the estimates of $B$. We compare this specification with a conventional one that measures compute by the largest training run recorded to date. We sample with the No-U-Turn sampler (Hoffman and Gelman 2014) in NumPyro (Phan et al. 2019) and check convergence with the rank-normalized $\hat R$ (Vehtari et al. 2021).

*Priors.* A natural "weakly informative" prior, with $B_{ii}\sim N(0,0.5^2)$ and half-normal off-diagonal entries with scale 0.3, implies a prior probability of 0.9999 that $\rho>1$, because the largest eigenvalue of a matrix with non-negative off-diagonal entries rises with every one of them and twenty small couplings add up. Such a prior would have answered H2 before the data were seen (cf. Gelman et al. 2017). We therefore use an *eigenvalue-neutral* hierarchical prior: $B_{ii}=m+0.15z_i$ with $m\sim N(-0.33,0.3^2)$, and $B_{ij}=s_{\text{off}}|z_{ij}|$ with $s_{\text{off}}\sim\text{HalfNormal}(0.1)$. It implies $P(\rho>1)=0.48$ and a prior probability of 0.41 that the coefficient from coding to agentic capability exceeds 0.05. Throughout, $\rho$ denotes the largest real eigenvalue of $I+B$, which plays the role of $\rho(\bar A)$ in the discrete-time model.

*Calibration.* Finally, we check whether the decision rules a researcher would apply give the right answers on synthetic data where the truth is known (Talts et al. 2018). We simulate economies with ten developers from three worlds. In world N there are no complementarities (true $\rho=0.93$), but all capabilities share a common accelerating trend. In world M complementarities exist but are stable ($\rho=0.97$, coding-to-agentic coefficient 0.47). In world S they are mildly explosive ($\rho=1.10$). Each synthetic data set reproduces the real developers' release counts, the real benchmarks' loadings, and the gaps in the real compute data. We draw 16, 10, and 6 data sets from N, M, and S and fit each with both compute measures, for 64 fits in all. The *H1 rule* declares a coding-to-agentic complementarity if $P(\text{c→a}>0.05)>0.9$; the *H2 rule* declares unbounded returns if $P(\rho>1)>0.9$.

## 4.3 Results

*Industry frontier.* All own coefficients are negative ($-0.07$ to $-0.37$), so each capability on its own shows diminishing returns. The largest complementarity runs from coding to agentic capability (0.44; 90% interval 0.02–0.53), and the dominant eigenvalue of $I+\hat B$ is 1.24 (0.99–1.30), above one in 92% of bootstrap replications (Figure 3; specification checks in Online Appendix C).

Taken at face value, these estimates support both H1 and H2. Simulations show that they should not be taken at face value. The shared component of capability growth, measured from the month effects of the developer panel below, accelerates by 0.025 per month. At that rate, a world with stable complementarities ($\rho=0.97$) yields an eigenvalue above one in 82% of 28-month samples, and a world without complementarities yields a coding-to-agentic coefficient above 0.05 in half of them; with stronger acceleration the rates approach one (Online Appendix D). The frontier estimates are what one would expect from a supercritical network, but equally what one would expect from independent capabilities that share an accelerating input. The problem eases only slowly as the sample grows (13% false positives at 60 months). The developer panel addresses it directly.

![**Figure 3.** Industry-frontier estimate of $B=\bar A-I$ (rows: growth of capability $i$; columns: level of capability $j$). Bold entries have 90% block-bootstrap intervals that exclude zero.](figs/fig2_B.png)

*Bayesian estimates.* Table 2 collects the estimates. Estimating measurement and dynamics jointly at the industry level already weakens the evidence: $P(\rho>1)$ moves from a prior of 0.48 to 0.83, and the coding-to-agentic coefficient shrinks to 0.10. Once the developer panel removes common month effects (Figure 4), the posterior for H2 barely moves from the prior ($P(\rho>1)=0.45$), while the coding-to-agentic complementarity becomes larger and more precise (0.51; $P(>0.05)=0.98$). Off-diagonal coefficients lie between 0.19 and 0.51 and own coefficients near $-1.2$: developers ahead in one capability tend to grow faster in others, but strong mean reversion keeps the network near or below the threshold. Sampling is clean (no divergent transitions, $\hat R\le1.01$). PPML with developer and month fixed effects also gives $\hat\rho<1$ but is uninformative: it is biased downward in short panels (Nickell 1981) and in simulation detects a true explosion in only a quarter of samples.

Treating compute as latent weakens the evidence for H2 further ($P(\rho>1)=0.24$) and leaves the H1 coefficient unchanged (0.50; 0.14–0.91; $P(>0.05)=0.99$). It also shows how poor the conventional compute measure is: the estimated error scale is 0.05 $\log_{10}$ units for the capacity index but 1.41 for training-run records, which are thus off by more than an order of magnitude. With better compute data, a developer's own compute clearly raises its capability growth (medians 0.02 to 0.31 across capabilities), and compute grows roughly 2.4-fold per year. The fit has no divergent transitions and $\hat R\le1.03$, although the smallest effective sample size for an entry of $B$ is 62.

The pattern across specifications is instructive. As the design removes more of the shared acceleration, the evidence for H2 weakens step by step, from $P(\rho>1)=0.92$ (frontier) to 0.83, 0.45, and 0.24, while the evidence for H1 strengthens once common shocks are removed and then stays stable. This is what one would expect if the complementarity is real and the apparent unbounded returns reflect shared inputs. The diffuse prior illustrates the danger the neutral prior avoids: its industry posterior median for $\rho$ is 1.59, which looks like strong evidence for H2, but its prior median was 2.09.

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

*Calibration.* Table 3 and Figure 5 report the calibration study, excluding fits whose largest $\hat R$ for $B$ exceeds 1.1. The H1 rule fires in none of 13 world-N data sets with latent compute (one of 16 with the conventional measure) and in every data set from worlds M and S, so the real-data posterior passes a rule with a simulated false-positive rate near zero and power near one.

The H2 rule does not perform well. Its posterior is biased upward in every world: in world N, where the true value is 0.93, $P(\rho>1)$ averages 0.78 even with latent compute. A high posterior probability of unbounded returns from this design is therefore not evidence for H2, and since the bias runs upward, the real-data value of 0.24 if anything overstates the true probability. The bias arises because any shared acceleration that measured compute misses can only load on the non-negative complementarities, which push $\rho$ up.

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

*Alternative explanations.* The H1 finding is an association within developers, conditional on common month effects, permanent developer differences, and measured compute. Common shocks cannot produce it, and the calibration shows that a developer's own compute growth does not either, once compute is measured well. Other inputs that vary within a developer could still contribute, above all human talent: a developer whose coding models succeed may hire researchers who then improve its agentic models. Reported headcount at several leading developers grew several-fold over the sample period (Epoch AI 2026d), and public headcount data are too sparse to control for this channel. Two points limit its reach. Hiring that follows coding success is itself one way coding leadership turns into agentic progress, which changes the mechanism but not the managerial reading, and industry-wide hiring is absorbed by the month effects. Mechanical overlap between coding and agentic benchmarks would produce correlated levels, which the measurement model absorbs, rather than today's coding level predicting future agentic growth.

In sum, Study 1 supports H1 and does not support H2. The self-produced complement works through a real capability complementarity, but over 2024–2026 it was not strong enough to make returns to IT capital self-sustaining.

# 5. Study 2: Capability Complementarities in AI Use

## 5.1 Setting and Data

Study 2 moves from the developers that produce AI to the applications that deploy it. We use public usage statistics from OpenRouter (OpenRouter 2026), a platform through which applications, including coding agents, personal and cloud agents, chat front ends, and role-play sites, send requests to several hundred models through a single interface. Because applications can switch models with little effort, usage reveals which models builders of AI products choose, and for what. Prices and capabilities are observed for the same models, and the platform records tool calls, a direct behavioral measure of agentic use. For each model, OpenRouter reports daily requests, tokens, and tool calls, and its five largest applications with their categories.

We collected these statistics for all 361 listed models for November 5 to December 5, 2026. Of the 316 paid models with usage, 140 match a base model in our capability data (79% of platform tokens); unmatched models are mostly small open-weight models and specialized variants. The estimation sample is the 78 models from 13 developers with coding, agentic, and knowledge estimates, which served 22.5 billion requests and 71% of platform tokens. Capability scores are those of the base model's best reasoning setting, standardized within the sample (Online Appendix F).

We measure three outcomes: *adoption*, the log of tokens served; *agentic use intensity*, $\ln(1+\text{tool calls per request})$ (mean 0.27 tool calls per request); and *agentic application share*, the share of tokens among a model's top five applications that come from agentic applications such as command-line and cloud agents, IDE extensions, and programming tools (mean 0.62).

## 5.2 Specification

We estimate cross-sectional regressions of the form
$$\begin{aligned}y_m={}&\beta_c\,\text{coding}_m+\beta_a\,\text{agentic}_m+\beta_k\,\text{knowledge}_m\\&+\beta_{ca}\,\text{coding}_m\times\text{agentic}_m+X_m'\delta+\alpha_{l(m)}+e_m,\end{aligned}\tag{6}$$
where $X_m$ contains the log blended price per million tokens, an indicator for open weights, months since listing, and log context length, and $\alpha_{l(m)}$ are developer effects. Developer effects absorb differences in brand, reliability, and sales channels that affect adoption, so the coefficients are identified from differences among models of the same developer. Knowledge capability serves as a control for general model quality, so $\beta_c$ captures the value of coding capability beyond overall quality. H3a predicts $\beta_c>0$ for adoption, and H3b predicts $\beta_{ca}>0$ for agentic use. We report heteroskedasticity-robust standard errors; standard errors clustered by developer are similar (Online Appendix F). The three capability scores are highly correlated (0.85–0.91), which inflates standard errors but does not bias the coefficients.

## 5.3 Results

Table 4 reports the estimates, and Figure 6 illustrates them. Coding capability is the strongest predictor of adoption. Holding agentic and knowledge capability, price, and developer fixed, a one-standard-deviation increase in coding capability is associated with 1.78 more log points of tokens served (standard error 0.43), or roughly six times as much usage. Agentic capability also predicts adoption (0.67), while knowledge capability does not once coding and agentic capability are taken into account. These results support H3a. Price has the expected negative sign: a 1% higher price is associated with about 1.15% less usage.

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

In agentic use, coding and agentic capability are complements. Both raise tool calls per request (column 3), and their interaction is positive (0.036, standard error 0.015; column 4). As Figure 6(b) shows, raising coding capability by one standard deviation increases predicted tool calls only modestly for a model weak in agentic capability, but considerably more for a model strong in it. This is the supermodularity that H3b predicts. The share of usage from agentic applications, in contrast, follows agentic capability (0.19 per standard deviation) rather than coding capability (columns 5 and 6): applications appear to choose models for agentic products on agentic capability, while coding capability determines how intensively the chosen models act.

Holding coding and agentic capability fixed, models with stronger general knowledge are not used more, so coding capability is not simply a stand-in for overall quality. What the market rewards is the capability through which models act on software, which mirrors the production side of Study 1.

*Robustness.* The coding coefficient is 1.83 (0.51) when we require at least two benchmark results per capability, and 1.31 (0.37) among models listed in the last 12 months. The interaction in agentic use is positive in both subsamples (0.034 and 0.018) but not significant (standard errors 0.021 and 0.015), so we regard H3a as supported and H3b as supported in the full sample but fragile. Because Study 2 is cross-sectional, unobserved attributes correlated with coding capability, such as reliability with tool-use formats or marketing aimed at software developers, could contribute; the results describe how the market values capability profiles, not the causal effect of raising a given model's coding capability.

*Linking the two studies.* With different data and designs, the two studies fit together. Coding capability raises the growth of agentic capability within developers (H1), raises adoption (H3a), and is complementary with agentic capability in use (H3b). A developer that invests in coding capability thus gains twice: its future models improve faster in agentic capability, and its current models are worth more to applications, especially once their agentic capability is strong.

# 6. Discussion

## 6.1 Implications for Research

Our central theoretical claim is that the complementarity view of IT value changes character when IT produces its own complement. Complementarity between IT capital and labor no longer simply scales returns; capability by capability, it decides whether the artifact's output can relax its own constraint, and the network of capabilities decides whether the loop closes. The loop gain $\Gamma$ gives this claim a measurable form, and the two studies show that capability complementarities operate on both sides of the market.

We see four directions for IS research. First, self-complementing IT is not limited to frontier AI. Enterprise systems in which AI tools generate the code, data, or models that improve those same tools have the same structure, as do platforms whose models are trained on data that users generate in response to earlier models. The loop-gain framework can be adapted to ask when such loops are bounded. Second, capability measurement deserves attention as an IS problem in its own right. Our results depend less on the choice of estimator than on how capabilities and compute are measured, and the unit-invariance result shows how theory can discipline measurement. Third, the calibration approach, which tests decision rules on synthetic data that reproduce the real data's gaps, is broadly useful for IS studies that work with short, noisy series on the performance of IT artifacts. Fourth, whenever the quantity of interest is a nonlinear function of many parameters, such as a stability condition or a network multiplier, priors that look harmless coefficient by coefficient can imply a strong prior on that quantity. Researchers should check the implied prior directly.

## 6.2 Implications for Practice and Policy

For AI developers and their investors, coding capability is not only a product but also an input. It speeds up progress in agentic capability (Study 1) and is the strongest capability predictor of adoption (Study 2), so its value is understated if it is judged only by the revenue from coding products. Because agentic applications select models on agentic capability, developers that lead in coding but lag in agentic capability may capture less of the agentic market than their coding scores suggest. At the same time, calibrated evidence does not support investment theses that assume capability growth has become independent of compute: returns to IT capital were bounded over 2024–2026, and a developer's own compute matters. As data centers run into power constraints, Theorem 3 implies that the return to further physical expansion falls toward the return on chip efficiency.

For firms that adopt AI, coding and agentic capability should be evaluated together when choosing models for agentic applications, because their value is complementary. Theorem 4 cautions against extrapolating from the fastest-improving capabilities to the slowest: progress on tasks that depend on physical experimentation or proprietary data is governed by their own bottlenecks.

For policymakers, developer-level compute is both decisive for inference and poorly measured. Training-run records, the most commonly cited source, are off by more than an order of magnitude as a measure of a developer's compute, whereas satellite-based capacity data are far more informative. Compute reporting regimes would benefit from capacity-based measures, and re-estimating the H1 coefficient and the H2 criterion as data accumulate is an inexpensive complement to monitoring compute.

## 6.3 Limitations

Several limitations qualify these findings. Capability units are standard deviations of the cross-model distribution, so only the sign of the H2 criterion is identified, and the assignment of benchmarks to capabilities is a modeling choice. The developer panel is short (35 months) and small (ten developers), and the compute index omits rented capacity without named users as well as the three Chinese developers in the sample. The H1 finding is conditional on common shocks and measured compute. Inputs that vary over time within a developer, above all the hiring of researchers, could contribute to it, and better data on developer-level talent would allow a sharper test. The calibration covers three worlds and 32 synthetic economies, and the explosive world converged in only a minority of fits. Study 2 uses a 30-day cross-section from one platform, which may over-represent software developers and cost-sensitive applications relative to enterprise contracts negotiated directly with AI developers, and its estimates are associations. Finally, the theory assumes monotone dynamics and non-negative complementarities. Negative complementarities, which could arise, for example, when research capacity is shifted from one capability to another, would require different tools.

# 7. Conclusion

IS research has long held that the value of IT capital depends on scarce complements. Frontier AI tests this view in an extreme case, because the artifact can produce its own complement. Returns to IT capital are then unbounded if and only if a loop gain exceeds one, the complementarity between compute and labor decides capability by capability whether the artifact can feed this loop, and power constraints tie returns to infrastructure to chip efficiency. Empirically, the self-produced complement is real and valuable: coding capability speeds up agentic progress within developers and raises the value of models in use. But calibrated evidence does not show that the loop has yet made returns to IT capital self-sustaining. The theory and methods developed here can be used to track whether, and when, that changes.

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

Epoch AI (2026d) Data on AI companies. Accessed December 2026, https://epoch.ai/data/ai-companies.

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
