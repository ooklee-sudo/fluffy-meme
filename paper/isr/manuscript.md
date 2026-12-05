---
title: "When IT Produces Its Own Complement: Compute, AI Capability Spillovers, and the Limits of Recursive Self-Improvement"
subtitle: "Manuscript submitted to *Information Systems Research* (Research Article)"
---

**Abstract.** IS research has long held that IT capital creates value only in combination with scarce complements, above all skilled labor. Frontier AI departs from this pattern because the artifact can supply its own complement: AI systems increasingly do the research work that improves AI. We ask how the value of IT capital changes when IT produces its own complement. We develop a theory of self-complementing IT in which compute is the IT capital, AI capability has several interacting dimensions, and the research labor that complements compute grows with the systems' own coding ability. The theory reduces the question of whether returns to IT capital are bounded to a single number, a loop gain. Whether compute and AI labor are complements or substitutes in each capability decides which capabilities can drive the loop, and once data-center power is capped, returns to infrastructure are tied to chip efficiency. The theory predicts that capability complementarities should appear both where AI is produced and where it is used. Study 1 tracks the capabilities of ten AI developers using 4,330 benchmark results, a hierarchical Bayesian panel with month effects, satellite-based compute measures, and a calibration exercise on 32 synthetic economies. A developer's coding capability raises the later growth of its agentic capability (posterior median 0.50; calibrated false-positive rate near zero), but the evidence does not support unbounded returns over 2024–2026 (posterior probability 0.24). Study 2 relates the capability profiles of 78 models to their usage on a large AI API platform. Holding agentic and general capability fixed, a one-standard-deviation increase in coding capability goes with about six times as many tokens served, and coding and agentic capability are complements in agentic use. The self-produced complement is real and valuable, but it has not yet made returns to IT capital self-sustaining.

**Keywords:** IT value; complementarity; artificial intelligence; compute; recursive self-improvement; AI platforms; capability measurement; Bayesian panel models

\newpage

# 1. Introduction

For three decades, IS research has returned to a simple lesson: IT capital rarely creates value by itself. Computers pay off when firms also invest in the skilled people, work practices, and intangible assets needed to use them (Brynjolfsson and Hitt 1996, Bresnahan et al. 2002, Melville et al. 2004, Tambe and Hitt 2012). The same lesson explains why returns to IT are bounded. A firm can keep buying hardware, but sooner or later it runs short of people who know what to do with it, and each additional dollar of IT capital earns less than the one before.

Frontier AI puts pressure on this lesson in an unusual way. AI developers spend most of their capital on compute, the chips and data centers on which models are trained and run. The main complement to that compute is research labor: the engineers and scientists who design training runs, write code, and evaluate the results. A growing share of this work is now done by AI systems. Models write much of the code in AI labs, run experiments, and analyze what they find, and their output goes into the next generation of models. In the language of IS research, the artifact has begun to produce its own complement. If it does so well enough, the usual bound on returns could disappear. More compute would yield better models, better models would supply more research labor, and more research labor would make compute more productive still. The AI industry calls this possibility *recursive self-improvement*. It is part of the rationale for the largest IT investment program in history, in which AI developers and their suppliers spend hundreds of billions of dollars a year on data centers, chips, and power, and it is a recurring theme in debates about how advanced AI should be governed.

This paper asks a question that IS theory is well placed to answer: *How does the value of IT capital change when the IT artifact produces its own complement?*

A simple thought experiment shows why the classic answer may no longer hold. Imagine a firm that buys software able to train the employees who use it. Each purchase increases the number of skilled users, and each skilled user raises the value of the next purchase. Whether this process eventually levels off depends on two things. The first is how well trained users can stand in for the software: if every task still needs a fixed amount of software, extra users soon stop helping. The second is how far improvements in one skill carry over to others: if learning one task makes the employees better at the task that trains them, the process feeds on itself. Our theory makes both ideas precise for AI and shows how they combine.

We call AI an instance of *self-complementing IT*. The theory keeps the standard IS view in which compute is IT capital, research labor is its complement, and the ease of substituting one for the other governs returns. It adds two features that set AI apart from earlier IT. First, research labor is supplied by the artifact: its quantity equals the systems' research ability multiplied by the compute on which they run. Second, AI capability is not a single quantity. Models have distinct capabilities, such as coding, mathematics, and agentic task execution, and progress in one can make progress in another easier. We call these links *capability complementarities*. The theory shows that whether returns to IT capital are bounded comes down to one number, which we call the *loop gain*. It measures how much an extra unit of AI-supplied research labor ultimately raises the AI's own research ability, after its effects have worked their way through the links between capabilities. If the loop gain exceeds one, a fixed stock of compute produces ever faster improvement; if it is below one, the classic bound holds (Theorem 1, Proposition 2). The substitutability of compute and labor, which in classic IT value theory only scales returns up or down, plays a sharper role here. Capability by capability, it decides whether that capability can feed the loop at all, and a numerical example shows that *where* AI labor can substitute for compute matters more than how much it can on average. Two further results concern investment and timing. Once data centers are limited by the power available to them, returns to building more of them are tied to improvements in chip efficiency (Theorem 3). And AI surpasses human performance in every capability only if no capability depends on a complement that the AI cannot produce for itself (Theorem 4).

The theory points to the link between coding and agentic capability as the place to look for evidence, and it implies that this link should matter on both sides of the market. On the production side, coding is the channel through which the artifact supplies research labor, so a developer whose models are stronger in coding should later improve faster in agentic capability (H1). Whether such complementarities are strong enough to make returns to IT capital self-sustaining is an open question, which we state as a hypothesis to be tested rather than as an expectation (H2). On the use side, agentic applications require models to write and run code as they carry out tasks, so the value of deploying a model in such applications should depend on its coding and agentic capability jointly (H3).

Study 1 tests H1 and H2 with 4,330 benchmark results for 943 models from the Epoch AI Benchmarking Hub. Benchmark scores have no natural units, so we first derive an estimating equation whose test for unbounded returns gives the same answer whatever units are used (Proposition 5). Estimates for the industry as a whole appear to support self-sustaining growth, but simulations show why they cannot be trusted: over a short period, capabilities that share a common, accelerating input such as compute look exactly like capabilities that feed each other. We therefore follow ten AI developers month by month in a hierarchical Bayesian panel. Month effects absorb everything the developers have in common, so the estimates rest on comparisons between developers in the same month. We measure each developer's compute by combining satellite-based records of data-center capacity with records of individual training runs, and we test the whole procedure on 32 synthetic economies that reproduce the gaps in the real data. A developer's coding capability raises the later growth of its agentic capability (posterior median 0.50; posterior probability 0.99 that the effect exceeds 0.05). The decision rule behind this conclusion never fires in simulated economies without the effect and always fires when it is present. The criterion for unbounded returns, in contrast, is biased upward in every simulated world, and its posterior probability in the real data is only 0.24. The evidence supports H1 but not H2.

Study 2 tests H3 with usage data from OpenRouter, a large platform through which applications send requests to hundreds of AI models. We match 78 models to the capability estimates of Study 1 and relate their usage over a 30-day window to their capability profiles, controlling for price, open weights, time since listing, and developer. Coding capability is the strongest predictor of adoption. Holding agentic and general capability fixed, a one-standard-deviation increase in coding capability goes with about six times as many tokens served. In agentic use, measured by tool calls per request, coding and agentic capability are complements: coding capability matters more for models that are also strong in agentic capability. The share of a model's usage that comes from agentic applications, however, follows agentic capability rather than coding capability.

The paper makes three contributions. First, it extends the complementarity view of IT value to IT that produces its own complement. It shows that the elasticity of substitution between IT capital and labor, a construct central to IS research, determines whether returns to IT capital are bounded, and that the answer depends on the structure of a network of capabilities rather than on any single elasticity. Second, it offers methods for studying the dynamics of IT artifacts whose performance is measured on arbitrary scales and observed over short periods: a test that does not depend on units, a check on what priors imply for network-level quantities, and a Bayesian panel design whose decision rules are calibrated on synthetic data. Third, it provides, to our knowledge, the first estimates of capability complementarities in both the production and the use of AI, together with a careful account of what current data can and cannot establish. The results bear on how AI developers, their investors, and the firms that adopt AI should value investments in particular capabilities relative to compute, and on how policymakers should measure compute.

Section 2 reviews the relevant literature. Section 3 develops the theory and derives the hypotheses. Sections 4 and 5 report Studies 1 and 2. Section 6 discusses implications and limitations, and Section 7 concludes. Proofs, data details, and additional results are in the online appendix.

# 2. Theoretical Background

## 2.1 IT Value and Complementarity

Early research on the productivity paradox found little return to IT spending; better firm-level data later showed that IT capital earns substantial returns (Brynjolfsson and Hitt 1996). Much of the subsequent work asked why some firms earn far more than others, and the answer has consistently been complements. Bresnahan et al. (2002) show that IT, workplace reorganization, and skilled labor are complements, and Tambe and Hitt (2012) trace returns to IT investment to IT labor. Melville et al. (2004) integrate these findings in a model in which IT resources create value only together with complementary organizational resources, and Bharadwaj (2000) describes IT capability as a bundle of infrastructure, human skills, and intangible assets. Aral et al. (2012) document three-way complementarities among IT, performance pay, and human resource analytics. Brynjolfsson et al. (2021) show that general-purpose technologies require large and poorly measured intangible investments, which produce a "J-curve" in measured productivity.

The formal basis for this literature is the theory of complementarity, in which two activities are complements if doing more of one raises the return to the other (Milgrom and Roberts 1990). Two implications of this theory guide our analysis. On the production side, the elasticity of substitution between IT capital and its complement determines whether expanding capital alone runs into diminishing returns. If capital and labor are poor substitutes, adding capital without labor quickly stops paying; if they are good substitutes, the constraint is looser. On the use side, complementarity implies supermodularity: two attributes are worth more together than the sum of what each is worth alone, so the effect of one attribute on performance should rise with the level of the other. Both implications carry over to AI, with a twist that the classic theory did not anticipate: the complement can be produced by the output of the capital good itself.

## 2.2 AI as Self-Complementing IT

Berente et al. (2021) characterize AI by its autonomy, learning, and inscrutability. Most IS research on AI studies how it is used in organizations and with what consequences, and field evidence shows that generative AI raises worker productivity, especially in software development and customer service (Peng et al. 2023, Brynjolfsson et al. 2025). We focus on a consequence of AI's autonomy that arises further upstream. When AI systems can carry out the research that improves AI, the artifact supplies the complementary labor that IT value research has always treated as an outside, scarce input. We call such an artifact *self-complementing IT*.

Self-complementing IT raises two questions that existing IS theory does not answer. The first concerns returns. In the classic setting, a firm without skilled staff earns low returns on IT and must hire or train people to raise them. With self-complementing IT, investing in IT capital can itself create the missing complement. Whether this leads to unbounded returns depends on how well the artifact's output substitutes for the complement and on how its capabilities interact. The second question concerns the structure of capabilities. AI systems are much better at some tasks than at others, and progress in one area need not carry over to another. Which capabilities supply the complement, and which benefit from it, shapes both how the artifact improves and how it is used.

## 2.3 Economic Models of AI-Driven Growth

Economists have long asked whether automating research could produce explosive growth. Aghion et al. (2019) show in task-based models that bottlenecks can prevent such explosions unless essential tasks are automated, and Jones (2026) gives a corrected condition for growth to become infinite in finite time. Semi-endogenous growth models (Jones 1995) underlie estimates of the returns to AI software research (Erdil et al. 2024) and models of a software-driven takeoff (Davidson 2023, Davidson and Houlden 2025); Erdil and Besiroglu (2023) and Trammell and Korinek (2023) survey this work. Whitfill and Wu (2025) show that whether compute bottlenecks prevent an explosion depends on the elasticity of substitution between compute and research labor. Liu and Ma (2021) show that the spectral radius of an innovation network separates endogenous from semi-endogenous growth, and Davidson et al. (2026) extend this idea to finite-time explosion in networks with automated research.

Our theory is closest to Davidson et al. (2026). Their spectral criterion and balanced growth path correspond to our Theorems 1 and 3 in the special case without self-supplied labor (Online Appendix A, Remark A1). We add an endogenous labor channel whose strength differs by capability, which nests the one-dimensional conditions of Whitfill and Wu (2025) and yields the loop gain. We also add a bound on returns under a power cap, a characterization of capabilities that remain trapped below human level, and measurement results that make the theory testable. The economics literature has mostly calibrated such models with assumed parameters. Our aim is to estimate the key quantities from data and to connect them to IT value theory.

## 2.4 Measuring AI Capabilities

Research on the structure of AI capabilities is mostly cross-sectional. Principal component analyses (Ruan et al. 2024) and factor analyses (Burnell et al. 2023) of benchmark scores find a small number of underlying dimensions, Ho et al. (2025) build a single index across benchmarks, and METR (2025) compares how quickly capabilities grow in different domains. Scaling-law research relates capability to compute (Kaplan et al. 2020, Hoffmann et al. 2022), and Sevilla et al. (2022) document the growth of training compute. None of these studies estimates how the level of one capability affects the growth or the use of another, which is what a theory of capability complementarities needs. Two features of benchmark data shape our approach. Benchmarks saturate and are replaced by harder ones, so continuous capability series must be built by linking benchmarks through a latent-variable model. And benchmark scores have no common units, so any test must give the same answer whatever units are chosen.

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

The theory implies that capability complementarities, and in particular the link from coding to agentic capability, shape both the production and the use of AI. We state three hypotheses.

On the production side, coding is the channel through which the artifact supplies its complement: AI systems contribute to AI research mainly by writing and running code. If coding capability makes other capabilities easier to improve ($a_{i1}>0$ for $i\neq1$), a developer whose models are stronger in coding should subsequently improve faster in other capabilities, holding its compute fixed. The link from coding to agentic capability is the most direct case, because agentic systems are built largely out of code: the scaffolding, tools, and evaluation environments in which agents are trained are all software.

**H1 (production complementarity).** *Within an AI developer, a higher level of coding capability increases the subsequent growth of agentic capability, controlling for compute and common shocks.*

Whether capability complementarities are strong enough to make returns to IT capital unbounded is the central claim of the argument for recursive self-improvement. We state it as a hypothesis to be tested, not as an expectation.

**H2 (unbounded returns).** *The network of capabilities is supercritical: $\rho(\bar A)>1$.*

On the use side, the value of deploying AI also depends on complementary capabilities. In agentic applications, models plan and carry out tasks with many steps using software tools, which requires them to write, call, and debug code as they go. Coding capability should therefore make a model more valuable for agentic use, and, following the supermodularity logic of Milgrom and Roberts (1990), more so the stronger its agentic capability.

**H3 (use complementarity).** *(a) Holding other capabilities fixed, AI models with higher coding capability are adopted more widely. (b) Coding and agentic capability are complements in agentic use: the effect of coding capability on agentic use increases with agentic capability.*

H1 and H3 are connected. If coding capability both speeds up the production of agentic capability and raises the value of agentic deployments, investments in coding create value twice, once in the lab and once in the market. H2 asks whether the first of these channels is strong enough to make IT capital self-sustaining.

## 3.7 From Theory to Data

Testing these hypotheses with benchmark data raises a problem. Benchmark scores have no natural units: a model's score on a coding benchmark can be rescaled, shifted, or transformed without changing anything about the model. A test whose outcome depended on such choices would be meaningless. The following result shows how to estimate the theory and which of its conclusions survive arbitrary units.

**Proposition 5.** *(a) Taking logs of (3) gives*
$$\ln\dot u_i(t)=c_i+\big((\bar A-I)u(t)\big)_i+\lambda_i\ln K(t)+\varepsilon_i(t).\tag{4}$$
*(b) If capabilities are observed only up to dimension-specific positive affine transformations, (4) holds on the observed scales with slope matrix $(\bar A-I)S$ for an unknown positive diagonal $S$. If $B=\bar A-I$ has non-negative off-diagonal entries, $B$ and $BS$ have spectral abscissae of the same sign, so the test $\rho(\bar A)\gtrless1$ is identified from scores in arbitrary units.*

Part (a) gives the estimating equation: the log growth rate of each capability is linear in the levels of all capabilities and in log compute. It also shows that compute must be part of the equation. If it is left out, acceleration driven by compute, which is common to all capabilities, will be wrongly attributed to complementarities between them. Part (b) shows that rescaling the capability scores changes the size of the estimated coefficients but not the answer to the question that matters for H2, provided that complementarities are non-negative. This turns a substantive assumption, that a higher level of one capability never makes another harder to improve, into the condition that makes the test of H2 meaningful on benchmark scales. The sign of the criterion is identified; magnitudes such as the time until human level is reached are not, because they depend on the unknown scales $S$. We limit our claims accordingly.

# 4. Study 1: Capability Complementarities in AI Production

## 4.1 Data

*Capabilities.* We use the Epoch AI Benchmarking Hub (Epoch AI 2026a), retrieved in December 2026. We assign 56 benchmarks to five capabilities by their content: coding (13 benchmarks, including SWE-bench Verified, Terminal-Bench, and METR time horizons), mathematics (9), knowledge and scientific reasoning (18), agentic task execution (10, including OSWorld, The Agent Company, and GDPval), and visual-spatial reasoning (6, including ARC-AGI). For each model and benchmark we keep the best reported setting, rescale the score so that it runs from the random-guessing baseline to the maximum, clip it to $[0.01,0.99]$, and take logits. This gives 4,330 results for 943 models.

Benchmarks come and go: early ones saturate as models improve, and new, harder ones replace them. To build continuous series, we fit a latent-variable model in which each benchmark measures one capability,
$$\operatorname{logit}p_{mb}=a_b\,\vartheta_{m,d(b)}+c_b+e_{mb},$$
where $\vartheta_{m,d}$ is model $m$'s capability in dimension $d$, and $a_b$ and $c_b$ describe how sensitive and how difficult benchmark $b$ is. Because many models are evaluated on both older and newer benchmarks, the model places all benchmarks of a dimension on a common scale. The resulting scores are standardized within each dimension and fit the data well (logit RMSE 0.36, $R^2=0.965$). The model is the multidimensional analogue of the single index of Ho et al. (2025), with the assignment of benchmarks to dimensions fixed by content rather than estimated. The choice of five capabilities balances two concerns. Finer dimensions would match the theory more closely, but each would rest on fewer benchmarks over shorter periods. Coarser dimensions would hide the complementarities we want to study. The five capabilities correspond to distinctions that developers themselves draw in model documentation, and each is measured by at least six benchmarks that overlap in time. For each capability and month, the industry frontier is the highest score among all models released by then (Figure 1).

![**Figure 1.** Frontier capability by dimension, August 2024 to November 2026. Units are standard deviations of the cross-model distribution.](figs/fig1_frontier.png)

*Developers and compute.* We assign models to ten developers (OpenAI, Anthropic, Google DeepMind, Alibaba, DeepSeek, Meta, xAI, Mistral AI, Moonshot, and Z.ai). These account for 3,544 results on 743 models released between January 2024 and November 2026. Developers rarely disclose how much compute they own or rent, and measuring it turned out to be central to the analysis. We combine two sources. Records of individual training runs from Epoch AI's database of notable models (Epoch AI 2026c) are sparse: in our window there are 5 for OpenAI, 2 for Anthropic, and 4 for xAI. The Epoch AI Frontier Data Centers hub (Epoch AI 2026b) reconstructs the construction of large AI data centers from satellite imagery, permits, and public disclosures, giving each site's capacity over time and the companies that use it. We divide each site's capacity equally among its users and hand-code two assignments that change over time (Online Appendix B). The resulting index covers six developers but none of DeepSeek, Moonshot, or Z.ai (Figure 2). The satellite-based data illustrate a broader point for IS research: physical IT infrastructure leaves traces that can be measured from outside the firm.

![**Figure 2.** Lab compute. Left: capacity index from frontier data-center timelines ($\log_{10}$ H100-equivalents in use). Right: posterior median and 90% band of latent compute, combining the capacity index with training-run records.](figs/fig6_compute.png)

## 4.2 Empirical Strategy

*Industry frontier.* As a first step, we estimate (4) on the monthly frontier series. The outcome is the three-month change in each capability, and we model its expected value as
$\mathbb E[\vartheta_i(t+3)-\vartheta_i(t)\mid\vartheta(t)]=\exp(c_i+\sum_jB_{ij}\vartheta_j(t)+\tau_it)$, where a linear time trend stands in for compute growth. We use Poisson pseudo-maximum likelihood (PPML; Santos Silva and Tenreyro 2006), which handles the multiplicative form and small or zero changes well. We impose $B_{ij}\ge0$ for $i\neq j$, as Proposition 5 requires, add a ridge penalty, and compute confidence intervals with a block bootstrap.

*The identification problem.* The frontier estimates face a basic difficulty. Suppose capabilities do not affect each other at all, but all of them benefit from a common input, such as compute, that grows faster than a linear trend allows. Then in months when every capability is high, every capability also grows fast, simply because both reflect the same underlying acceleration. Over a short sample, this pattern is hard to distinguish from genuine complementarities. We assess the problem by simulation and build the rest of the strategy around it.

*Hierarchical Bayesian panel.* The solution is to compare developers with one another within the same month. We estimate the measurement model and the dynamics jointly. Each developer $l$ has a latent capability stock $u_{l,t}\in\mathbb R^5$ that evolves as
$$u_{l,t+1}=u_{l,t}+g_{l,t},\qquad\ln g_{l,t,i}=c_i+\gamma_{l,i}+\tau_{t,i}+\sum_jB_{ij}u_{l,t,j}+\lambda_ik_{l,t}+s_i\varepsilon_{l,t,i}.\tag{5}$$
A model released by the developer sits below the developer's capability stock by a random, exponentially distributed gap, and each benchmark result is a noisy linear function of the model's capability. The month-by-capability effects $\tau_{t,i}$ follow random walks shared by all developers. They absorb any path the developers have in common, including industry-wide compute growth, published algorithmic advances, benchmark saturation, and the spread of ideas across developers. The developer effects $\gamma_{l,i}$ absorb permanent differences between developers. As a result, the complementarity matrix $B$ is identified only from differences between developers in the same month. The question the model asks is this: if developer X is ahead of developer Y in coding this month, does X's agentic capability subsequently grow faster, holding compute fixed? A common trend cannot produce such a pattern; a self-complementing loop can. The design measures the channel within each developer, which is the one that H1 and H2 concern, and it does not estimate spillovers between developers. A version with a single industry-wide producer and a linear trend serves as a benchmark.

We treat each developer's compute $k_{l,t}$ as a latent variable as well:
$$\begin{aligned}&k_{l,t+1}=k_{l,t}+r_l+s_\nu\nu_{l,t},\\&\text{cap}_{l,t}\sim N(k_{l,t},s_{\text{cap}}^2),\qquad\text{run}_j\sim N\big(k_{l(j),t(j)}+o_{\text{run}},\,s_{\text{run}}^2\big).\end{aligned}$$
Log compute follows a random walk whose drift $r_l$ differs by developer but is partially pooled across developers. The capacity index measures it with small error, which we floor at 0.05 $\log_{10}$ units because the index moves in steps, and training-run records measure it with a common offset and larger error. Both error scales are estimated, so the data decide how much to trust each source. Developers and months without capacity data borrow strength from training runs and from the drift, and uncertainty about compute carries through to the estimates of $B$. We compare this specification with a conventional one that measures compute by the largest training run recorded to date. We sample from the posterior with the No-U-Turn sampler (Hoffman and Gelman 2014) in NumPyro (Phan et al. 2019) and check convergence with the rank-normalized $\hat R$ (Vehtari et al. 2021).

*Priors.* The choice of prior turns out to matter more than one might expect. A natural "weakly informative" prior, with $B_{ii}\sim N(0,0.5^2)$ and half-normal off-diagonal entries with scale 0.3, implies a prior probability of 0.9999 that $\rho>1$. The reason is that the largest eigenvalue of a matrix with non-negative off-diagonal entries rises with every one of those entries, and twenty small couplings add up. A researcher who examined only the prior for each coefficient would not notice that the prior had already answered H2 (cf. Gelman et al. 2017). We therefore use an *eigenvalue-neutral* hierarchical prior: $B_{ii}=m+0.15z_i$ with $m\sim N(-0.33,0.3^2)$, and $B_{ij}=s_{\text{off}}|z_{ij}|$ with $s_{\text{off}}\sim\text{HalfNormal}(0.1)$. It implies $P(\rho>1)=0.48$, close to even odds, and a prior probability of 0.41 that the coefficient from coding to agentic capability exceeds 0.05. Throughout, $\rho$ denotes the largest real eigenvalue of $I+B$, which plays the role of $\rho(\bar A)$ in the discrete-time model.

*Calibration.* Finally, we check whether the decision rules a researcher would apply give the right answers on synthetic data where the truth is known (Talts et al. 2018). We simulate economies with ten developers from three worlds. In world N there are no complementarities (true $\rho=0.93$), but all capabilities share a common accelerating trend. In world M complementarities exist but are stable ($\rho=0.97$, coding-to-agentic coefficient 0.47). In world S they are mildly explosive ($\rho=1.10$). Each synthetic data set reproduces the real developers' release counts, the real benchmarks' loadings, and the gaps in the real compute data. We draw 16, 10, and 6 data sets from N, M, and S and fit each with both compute measures, for 64 fits in all. The *H1 rule* declares a coding-to-agentic complementarity if $P(\text{c→a}>0.05)>0.9$; the *H2 rule* declares unbounded returns if $P(\rho>1)>0.9$.

## 4.3 Results

*Industry frontier.* All own coefficients are negative ($-0.07$ to $-0.37$), so each capability on its own shows diminishing returns. The largest complementarity runs from coding to agentic capability (0.44; 90% interval 0.02–0.53), and the dominant eigenvalue of $I+\hat B$ is 1.24 (0.99–1.30), above one in 92% of bootstrap replications (Figure 3; specification checks in Online Appendix C). Agentic growth also loads on mathematics (0.16) and visual-spatial capability (0.20), and coding growth loads on the levels of mathematics, knowledge, and agentic capability. The eigenvalue barely changes when frontier training compute is added as a regressor (1.23), but it is sensitive to the non-negativity constraint (1.19 without it, with 63% of replications above one) and to the forecast horizon (0.97 to 1.19).

Taken at face value, these estimates support both H1 and H2. Simulations show that they should not be taken at face value. With 28 months of data, a world without any complementarities but with a common accelerating trend yields an eigenvalue above one in 97% of samples and a coding-to-agentic coefficient above 0.05 in 68% (Online Appendix D). These rates depend on how strongly the common input accelerates, which the frontier data cannot tell us. Measured from the month effects of the developer panel below, the shared component of capability growth accelerates by 0.025 per month, less than half the value assumed in that world. At the measured value, a world with stable complementarities ($\rho=0.97$) still yields an eigenvalue above one in 82% of samples, and a world without complementarities yields a coding-to-agentic coefficient above 0.05 in half of them (Online Appendix D.1). The frontier estimates are what one would expect from a supercritical network, but they are equally what one would expect from independent capabilities that share an accelerating input. The problem eases as the sample grows: at 60 months the false-positive rate for the eigenvalue falls to 13%, and at 120 months to zero. Waiting a decade is one remedy. The developer panel is another.

![**Figure 3.** Industry-frontier estimate of $B=\bar A-I$ (rows: growth of capability $i$; columns: level of capability $j$). Bold entries have 90% block-bootstrap intervals that exclude zero.](figs/fig2_B.png)

*Bayesian estimates.* Table 2 collects the estimates. Estimating measurement and dynamics jointly at the industry level already weakens the evidence: $P(\rho>1)$ rises from a prior of 0.48 to 0.83, and the coding-to-agentic coefficient shrinks to 0.10. The developer panel changes the picture (Figure 4). Once common month effects are removed, the posterior for H2 barely moves from the prior ($P(\rho>1)=0.45$), which tells us that the industry-level evidence for unbounded returns came from the path the developers shared. The coding-to-agentic complementarity, in contrast, becomes larger and more precise (0.51; $P(>0.05)=0.98$). More generally, every off-diagonal coefficient lies between 0.19 and 0.51, while own coefficients are near $-1.2$. Developers that are ahead in one capability tend to grow faster in others, but strong mean reversion within each capability keeps the network near or below the threshold. Sampling is clean (no divergent transitions, $\hat R\le1.01$).

The conventional frequentist alternative, PPML with developer and month fixed effects, points in the same direction for H2 ($\hat\rho=-0.06$) but is uninformative. Fixed-effects estimators with lagged levels are biased downward in short panels (Nickell 1981), and in simulation this estimator detects a true explosion in only a quarter of samples.

Treating compute as latent weakens the evidence for H2 further ($P(\rho>1)=0.24$), while leaving the H1 coefficient unchanged (0.50; 0.14–0.91; $P(>0.05)=0.99$). The latent-compute model also reveals how poor the conventional compute measure is. The estimated error scale is 0.05 $\log_{10}$ units for the capacity index and 1.41 for training-run records, which means training-run records are off by more than an order of magnitude as a measure of a developer's compute. With better compute data, the effect of a developer's own compute on its capability growth becomes clearly positive, with medians between 0.02 and 0.31 across capabilities. Compute grows by about 0.032 $\log_{10}$ units per month, or roughly 2.4-fold per year. The latent-compute fit has no divergent transitions and $\hat R\le1.03$, although the smallest effective sample size for an entry of $B$ is only 62, which reflects a trade-off between developer-specific compute drifts and the complementarities.

The pattern across specifications is instructive. As the design removes more of the acceleration that developers share, first through month effects and then through better compute measurement, the evidence for H2 weakens step by step: $P(\rho>1)$ falls from 0.92 (frontier) to 0.83 (industry Bayesian), 0.45 (developer panel), and 0.24 (latent compute). The evidence for H1 strengthens once common shocks are removed and stays stable after that. This is the pattern one would expect if the complementarity is real and the apparent unbounded returns reflect shared inputs. The diffuse prior shows the danger the eigenvalue-neutral prior avoids. Under the diffuse prior, the industry posterior median for $\rho$ is 1.59, which looks like strong evidence for H2. But the prior median was 2.09, so the data actually pulled the estimate down; the prior had decided the answer before the data were seen.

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

*Calibration.* Table 3 and Figure 5 report the calibration study, excluding fits whose largest $\hat R$ for $B$ exceeds 1.1. The H1 rule performs well. In the world without complementarities, it fires in none of 13 data sets with latent compute and in one of 16 with the conventional measure, and it fires in every data set from worlds M and S. The real-data posterior thus passes a rule whose simulated false-positive rate is about zero and whose power is about one.

The H2 rule does not perform well. Its posterior is biased upward in every world. In world N, where the true value is 0.93, $P(\rho>1)$ averages 0.78 even with latent compute and exceeds 0.9 in 38% of data sets. A high posterior probability of unbounded returns from this design is therefore not evidence for H2. The real-data value of 0.24 lies below the average in both stable worlds, and since the bias runs upward, the true probability is, if anything, lower. The source of the bias is one-sided. Any acceleration that a developer's capabilities share and that measured compute does not capture has nowhere to go in the model except the non-negative complementarities, and those can only push $\rho$ up.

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

*Alternative explanations.* The H1 finding is an association within developers, conditional on common month effects, permanent differences between developers, and measured compute. Common shocks cannot produce it, because the month effects absorb them. The calibration shows that growth in a developer's own compute does not produce it either, once compute is measured well. Other inputs that vary over time within a developer could still contribute. The most plausible is human talent: a developer whose coding models succeed commercially may use the revenue to hire researchers who then improve its agentic models. Reported headcount at several leading developers grew several-fold over our sample period (Epoch AI 2026d), and in a field where small teams can change a product's trajectory, even modest hiring could matter. Publicly available headcount data are too sparse to control for this channel, so we cannot rule it out. Two points limit its reach, however. Hiring that follows coding success is itself one way in which coding leadership turns into agentic progress, so it would change the mechanism but not the managerial reading that coding leadership predicts subsequent agentic progress. And talent that is hired across the industry at the same time is absorbed by the month effects. Finally, mechanical overlap between coding and agentic benchmarks would produce correlated levels, which the measurement model absorbs, rather than the dynamic pattern we estimate, in which today's coding level predicts future agentic growth.

In sum, Study 1 supports H1 and does not support H2. The self-produced complement works through a real capability complementarity, but over 2024–2026 it was not strong enough to make returns to IT capital self-sustaining.

# 5. Study 2: Capability Complementarities in AI Use

## 5.1 Setting and Data

Study 2 moves from the developers that produce AI to the applications that deploy it. We use public usage statistics from OpenRouter (OpenRouter 2026), a platform through which applications send requests to several hundred AI models from many developers through a single interface. The applications include coding agents that run in a terminal or a development environment, personal and cloud agents that carry out tasks on behalf of users, chat front ends, and role-play and game sites. Because an application can switch from one model to another with little effort, platform usage reveals which models the builders of AI applications choose, and for what purposes.

The setting suits the study of capability complementarities in use for three reasons. First, the decision makers are firms and individual developers building AI products, the adopters IS research cares about. Second, prices and capabilities are observed for the same models, so the value of capability can be separated from cost. Third, the platform records tool calls, the actions through which agentic applications have a model operate software. Tool calls provide a direct behavioral measure of agentic use that does not depend on how applications describe themselves. For each listed model, OpenRouter reports daily requests, tokens, and tool calls, as well as the five applications that use the model most, with each application's category.

We collected these statistics for all 361 listed models for the 30 days from November 5 to December 5, 2026. Of the 316 paid models with usage, 140 match a base model in our capability data; together they account for 79% of tokens on the platform. Unmatched models are mostly small open-weight models and specialized variants that are not evaluated on the benchmarks used in Study 1. The estimation sample consists of the 78 models from 13 developers for which we have coding, agentic, and knowledge capability estimates. These models served 22.5 billion requests in the window and account for 71% of platform tokens. Capability scores are those of the base model's best reasoning setting in Study 1, standardized within the sample. Online Appendix F describes the matching in detail.

We measure three outcomes. *Adoption* is the log of tokens served. *Agentic use intensity* is $\ln(1+\text{tool calls per request})$; the sample mean is 0.27 tool calls per request (standard deviation 0.20). *Agentic application share* is the share of tokens among a model's top five applications that come from agentic applications, namely command-line, personal, and cloud agents, IDE extensions, and programming tools; its mean is 0.62. The first outcome captures how much a model is chosen, the second how intensively it acts once chosen, and the third what kinds of applications choose it.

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

In agentic use, coding and agentic capability are complements. Both raise tool calls per request (column 3), and their interaction is positive (0.036, standard error 0.015; column 4). Figure 6(b) shows what this means in practice. For a model one standard deviation below the mean in agentic capability, moving from average to one standard deviation above average in coding capability raises predicted tool calls per request only modestly. For a model one standard deviation above the mean in agentic capability, the same move raises tool calls considerably more. This is the supermodularity that H3b predicts. The share of a model's usage that comes from agentic applications, in contrast, follows agentic capability (0.19 per standard deviation) and not coding capability, and the interaction is not significant (columns 5 and 6). Applications thus appear to choose models for agentic products on the basis of agentic capability, while coding capability determines how intensively the chosen models act.

The coefficient on knowledge capability is informative as well. Holding coding and agentic capability fixed, models with stronger general knowledge are not used more, and they make somewhat fewer tool calls per request. Coding capability is therefore not simply a stand-in for overall quality. What the market rewards is the specific capability through which models act on software, and that capability is worth most in combination with agentic capability. This mirrors the production side of Study 1, where coding capability raises the growth of agentic capability, and it supports the theory's premise that coding plays a special role in AI's network of capabilities.

*Robustness.* The adoption result is robust. The coding coefficient is 1.83 (0.51) when we require at least two benchmark results per capability, and 1.31 (0.37) among models listed in the last 12 months. The interaction in agentic use is positive in both subsamples (0.034 and 0.018) but not statistically significant in either (standard errors 0.021 and 0.015). We therefore regard H3a as supported and H3b as supported in the full sample but fragile. Study 2 is cross-sectional. Unobserved model attributes that are correlated with coding capability within a developer, such as reliability with tool-use formats or marketing aimed at software developers, could contribute to the estimates. The results describe how the market values capability profiles; they do not identify the causal effect of raising a given model's coding capability.

*Linking the two studies.* The two studies measure capability complementarities at different points in AI's value chain, with different data and different designs, and their findings fit together. Coding capability raises the growth of agentic capability within developers (H1), raises adoption (H3a), and is complementary with agentic capability in use (H3b). A developer that invests in coding capability therefore gains twice: its future models improve faster in agentic capability, and its current models are worth more to the applications that deploy them, especially once their agentic capability is strong. The two gains reinforce each other, because stronger agentic capability raises the value of coding capability in use. This is the sense in which the self-produced complement is economically valuable, even though, as Study 1 shows, it has not yet made returns to IT capital unbounded.

# 6. Discussion

## 6.1 Implications for Research

Our central theoretical claim is that the complementarity view of IT value changes character when IT produces its own complement. Complementarity between IT capital and labor no longer simply scales returns up or down. Capability by capability, it decides whether the artifact's output can relax its own constraint, and the network of capabilities decides whether the loop closes. The loop gain $\Gamma$ gives this claim a measurable form, and the numerical illustration shows that the location of substitutability can matter more than its average level. The two studies add that capability complementarities operate on both sides of the market. The same link from coding to agentic capability that accelerates development within a developer also raises the value of models in use, so investments in the capability that supplies the complement create value twice.

We see four directions for IS research. First, self-complementing IT is not limited to frontier AI. Enterprise systems in which AI tools generate the code, data, or models that improve those same tools have the same structure, as do platforms whose models are trained on data that users generate in response to earlier models. The loop-gain framework can be adapted to ask when such loops are bounded. Second, capability measurement deserves attention as an IS problem in its own right. Our results depend less on the choice of estimator than on how capabilities and compute are measured, and the unit-invariance result shows how theory can discipline measurement. Third, the calibration approach, which tests decision rules on synthetic data that reproduce the real data's gaps, is broadly useful for IS studies that work with short, noisy series on the performance of IT artifacts. Fourth, whenever the quantity of interest is a nonlinear function of many parameters, such as a stability condition or a network multiplier, priors that look harmless coefficient by coefficient can imply a strong prior on that quantity. Researchers should check the implied prior directly.

## 6.2 Implications for Practice and Policy

For AI developers and their investors, coding capability is not only a product but also an input. It speeds up a developer's progress in agentic capability (Study 1), and it is the strongest capability predictor of adoption on an open platform (Study 2). Its value is understated if it is judged only by the revenue from coding products. Developers deciding how to allocate research effort across capabilities, and investors comparing developers, should weigh coding capability by its effects on other capabilities and on the value of deployments, not only by its direct use. Study 2 also shows that agentic applications select models on agentic capability, while coding capability raises how intensively those models act. Developers that lead in coding but lag in agentic capability may therefore capture less of the agentic market than their coding scores suggest. At the same time, calibrated evidence does not support investment theses that assume capability growth has become independent of compute. Returns to IT capital were bounded over 2024–2026, and the effects of a developer's own compute are positive. As data centers run into power constraints, Theorem 3 implies that the return to further physical expansion falls toward the return on chip efficiency, and the capability multiplier becomes the main lever a developer controls.

For firms that adopt AI, Study 2 suggests that coding and agentic capability should be evaluated together when choosing models for agentic applications, because their value in such applications is complementary. A model that excels on one but not the other may deliver less than its headline scores imply. Theorem 4 cautions against extrapolating from the fastest-improving capabilities to the slowest: progress on tasks that depend on physical experimentation or proprietary data is governed by those tasks' own bottlenecks.

For policymakers, developer-level compute is both decisive for inference and poorly measured. Training-run records, the most commonly cited source, are off by more than an order of magnitude as a measure of a developer's compute, whereas satellite-based capacity data are far more informative. Compute reporting regimes would benefit from capacity-based measures and from disclosure of which developers use which facilities. Monitoring the network of capabilities itself, by re-estimating the H1 coefficient and the H2 criterion as data accumulate, is an inexpensive complement to monitoring compute.

## 6.3 Limitations

Several limitations qualify these findings. Capability units are standard deviations of the cross-model distribution, so only the sign of the H2 criterion is identified, and the assignment of benchmarks to capabilities is a modeling choice. The developer panel is short (35 months) and small (ten developers), and the compute index omits rented capacity without named users as well as the three Chinese developers in the sample. The H1 finding is conditional on common shocks and measured compute. Inputs that vary over time within a developer, above all the hiring of researchers, could contribute to it, and better data on developer-level talent would allow a sharper test. The calibration covers three worlds and 32 synthetic economies, and the explosive world converged in only a minority of fits. Study 2 uses a 30-day cross-section from one platform, which may over-represent software developers and cost-sensitive applications relative to enterprise contracts negotiated directly with AI developers, and its estimates are associations. Finally, the theory assumes monotone dynamics and non-negative complementarities. Negative complementarities, which could arise, for example, when research capacity is shifted from one capability to another, would require different tools.

# 7. Conclusion

IS research has long held that the value of IT capital depends on scarce complements. Frontier AI tests this view in an extreme case, because the artifact can produce its own complement. We showed that in this case returns to IT capital are unbounded if and only if a loop gain exceeds one, that the complementarity between compute and labor decides, capability by capability, whether the artifact can feed this loop, and that power constraints tie the returns to infrastructure to chip efficiency. Empirically, the self-produced complement is real and valuable. Coding capability speeds up the growth of agentic capability within AI developers and raises the value of models in use, where coding and agentic capability are complements. But calibrated evidence does not show that the loop has yet made returns to IT capital self-sustaining. As more data accumulate and compute measurement improves, the theory and methods developed here can be used to track whether, and when, that changes.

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
