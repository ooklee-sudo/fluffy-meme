---
title: "Are Returns to AI Compute Self-Sustaining? A Calibrated Test with Benchmark Data"
---

[Author name(s), affiliation(s), and corresponding author's address]

**Abstract.** When AI systems do AI research, compute generates its own complementary research labor. We show that returns to a fixed stock of compute are unbounded if and only if a loop gain, which combines spillovers between capabilities with capability-specific substitutability of compute and labor, exceeds one, and that the test does not depend on the arbitrary units of benchmark scores. In a Bayesian panel of ten AI developers (2024–2026) with satellite-based compute measures, coding capability raises later agentic capability growth, but unbounded returns are not supported (posterior probability 0.24). Calibration on synthetic economies shows why industry-level estimates spuriously suggest explosion.

**Keywords:** artificial intelligence; recursive self-improvement; compute; explosive growth; innovation networks; Bayesian panel

**JEL codes:** O33, O41, O47, C11, C23

**Highlights**

- AI that does AI research supplies its own complementary research labor.
- Unbounded returns to fixed compute require a loop gain above one.
- The test is invariant to the arbitrary units of benchmark scores.
- A developer's coding capability raises its later agentic capability growth.
- Calibrated panel estimates do not support self-sustaining returns.

\newpage

# 1. Introduction

AI developers increasingly use their own models to write code, run experiments, and analyze results. If automated research labor grows with both compute and the models' research ability, a larger compute stock raises capability, which raises the research labor that compute supports, which raises capability further. Growth could then become self-sustaining without further investment, the scenario usually called recursive self-improvement. Whether compute bottlenecks rule this out depends on the elasticity of substitution between compute and research labor (Whitfill and Wu, 2025) and, when innovation takes place in a network of sectors, on a spectral condition (Liu and Ma, 2021; Davidson et al., 2026). This work is theoretical or calibrated; the key parameters have not been estimated.

This letter makes two contributions. First, we combine the two strands. With several capabilities, each with its own elasticity of substitution between compute and labor, the condition for unbounded returns to a fixed compute stock reduces to a scalar loop gain, and its sign is identified from benchmark scores measured in arbitrary units. Second, we estimate it. Estimates for the industry frontier appear to indicate explosion, but simulations show that they are uninformative: over a short sample, a common acceleration in compute looks just like spillovers between capabilities. A hierarchical Bayesian panel of ten developers, with month effects, latent compute measured from satellite-based data-center capacity, a prior that is neutral on the eigenvalue criterion, and calibration on synthetic economies, yields a well-identified spillover from coding to agentic capability and no support for unbounded returns.

# 2. Model

Let $x\in\mathbb R^d_{>0}$ be a vector of AI capabilities with logs $u=\ln x$. Capability 1 is research ability, proxied by coding. Compute is $K$, and research labor is supplied by the AI itself, $L=x_1K$. Each capability evolves as
$$\dot x_i=\theta_i\prod_jx_j^{a_{ij}}\,F_i(K,L)^{\lambda_i},\qquad F_i=\big(\gamma_iK^{\rho_i}+(1-\gamma_i)L^{\rho_i}\big)^{1/\rho_i},\tag{1}$$
with elasticity $\sigma_i=1/(1-\rho_i)$, $A=(a_{ij})\ge0$, and $\lambda_i\in(0,1]$. Let $s_i$ equal 0, $1-\gamma_i$, or 1 as $\sigma_i$ is below, equal to, or above one, and define $\bar A=A+(\lambda\circ s)e_1^\top$. The second term is the self-supplied labor channel: research ability feeds capability $i$ only to the extent that labor can substitute for compute there.

**Proposition 1.** *(i) Let $K$ be constant and $\bar A$ irreducible. If $\rho(\bar A)>1$, a weighted geometric mean of capabilities diverges in finite time; if $\rho(\bar A)<1$, every capability is bounded by a polynomial in $t$. (ii) If $\rho(A)<1$, then $\rho(\bar A)\gtrless1$ as $\Gamma\gtrless1$, where $\Gamma=e_1^\top(I-A)^{-1}(\lambda\circ s)$. (iii) If capabilities are observed only up to increasing affine transformations and $B=\bar A-I$ has non-negative off-diagonal entries, the sign of $\rho(\bar A)-1$ is identified.*

Proofs are in the online appendix. For $d=1$, part (i) reproduces the conditions of Whitfill and Wu (2025); without the labor channel it reduces to the criterion of Davidson et al. (2026). The loop gain $\Gamma$ has a simple reading. An extra unit of AI-supplied labor raises progress wherever it can substitute for compute; the effect propagates through the spillover network, summed by $(I-A)^{-1}$; $\Gamma$ is the part that returns to research ability. Where substitution is possible matters more than how much of it there is. With $a_{11}=0.5$, $a_{12}=0.1$, $a_{21}=0.4$, $a_{22}=0.6$, and $\lambda=(0.5,0.5)$, substitutability in coding alone gives $\Gamma=1.25$ and explosion, while substitutability in agentic capability alone gives $\Gamma=0.31$ and bounded growth.

Up to bounded terms, (1) implies the estimating equation
$$\ln\dot u_i=c_i+\big((\bar A-I)u\big)_i+\lambda_i\ln K+\varepsilon_i.\tag{2}$$
Omitting compute would attribute its common acceleration to spillovers.

# 3. Data and estimation

We use 4,330 results for 943 models on 56 benchmarks from the Epoch AI Benchmarking Hub (Epoch AI, 2026a), assigned by content to five capabilities: coding, mathematics, knowledge, agentic task execution, and visual-spatial reasoning. A latent-variable model links saturating and newer benchmarks into continuous scores standardized within each capability. Ten developers account for 3,544 results on 743 models released between January 2024 and November 2026.

For developer $l$ in month $t$, latent capability $u_{l,t}$ evolves as $u_{l,t+1}=u_{l,t}+g_{l,t}$ with
$$\ln g_{l,t,i}=c_i+\gamma_{l,i}+\tau_{t,i}+\textstyle\sum_jB_{ij}u_{l,t,j}+\lambda_ik_{l,t}+s_i\varepsilon_{l,t,i}.\tag{3}$$
Month effects $\tau_{t,i}$ absorb everything developers share, including industry compute growth and diffusion, so $B$ is identified from differences between developers within a month. Benchmark results are noisy measurements of released models, which lie below their developer's latent stock. Developer compute $k_{l,t}$ is latent: a random walk measured by a data-center capacity index built from satellite imagery and permits (Epoch AI, 2026b) and by sparse training-run records (Epoch AI, 2026c), with error scales estimated.

Priors need care. Independent weakly informative priors ($B_{ii}\sim N(0,0.5^2)$, half-normal off-diagonals with scale 0.3) imply $P(\rho>1)=0.9999$, because the Perron root rises with every off-diagonal entry. We use a hierarchical prior that implies $P(\rho>1)=0.48$. Here $\rho$ is the largest real eigenvalue of $I+B$. We sample with NUTS (Hoffman and Gelman, 2014).

To check the decision rules, we simulate economies that reproduce the real release counts, benchmark loadings, and compute data gaps (Talts et al., 2018). World N has no spillovers ($\rho=0.93$) but a common accelerating trend; world M has stable spillovers ($\rho=0.97$, coding-to-agentic coefficient 0.47); world S is explosive ($\rho=1.10$). We fit 32 synthetic economies. The H1 rule declares a coding-to-agentic spillover if $P(B_{\text{a,c}}>0.05)>0.9$; the H2 rule declares unbounded returns if $P(\rho>1)>0.9$.

# 4. Results

Table 1 summarizes the results. The industry frontier, estimated by Poisson pseudo-maximum likelihood (Santos Silva and Tenreyro, 2006) with a linear trend, gives $\rho=1.24$, above one in 92% of bootstrap replications. This is not evidence of explosion: with 28 months of data, world N produces $\rho>1$ in 97% of simulated samples.

**Table 1.** Unbounded returns ($\rho$) and the coding-to-agentic spillover (c→a)

| | $\rho$ (90% interval) | $P(\rho>1)$ | c→a (90% interval) | $P(\text{c→a}>0.05)$ |
|:------------------------------------------|------------------:|------------:|------------------:|------------------:|
| *A. Real data* | | | | |
| Industry frontier, PPML | 1.24 (0.99–1.30) | 0.92$^a$ | 0.44 (0.02–0.53) | — |
| Industry, Bayesian | 1.17 (0.88–1.47) | 0.83 | 0.10 (0.01–0.38) | 0.71 |
| Developer panel | 0.98 (0.75–1.20) | 0.45 | 0.51 (0.10–0.97) | 0.98 |
| Developer panel, latent compute | 0.90 (0.66–1.13) | 0.24 | 0.50 (0.14–0.91) | 0.99 |
| Prior | 0.43–1.58 | 0.48 | — | 0.41 |
| *B. Calibration (latent compute)* | | Share H2 rule fires | | Share H1 rule fires |
| World N (no spillovers), 13 fits | | 0.38 | | 0.00 |
| World M (stable), 9 fits | | 0.00 | | 1.00 |
| World S (explosive), 3 fits | | 1.00 | | 1.00 |

*Notes.* Posterior medians and 90% credible intervals. $^a$Share of block-bootstrap replications. Panel B reports converged fits ($\hat R<1.1$).

Removing common shocks changes the picture. In the developer panel, $P(\rho>1)$ barely moves from the prior (0.45), and with latent compute it falls to 0.24. The coding-to-agentic coefficient, by contrast, rises to 0.50 with $P>0.05$ of 0.99. A developer that is ahead in coding this month grows faster in agentic capability over the following months, relative to other developers and holding compute fixed.

The calibration supports this reading. The H1 rule never fires in world N and always fires in worlds M and S. The H2 rule is biased upward: in world N the mean $P(\rho>1)$ is 0.78, and the rule fires in 38% of fits. The bias is one-sided, because acceleration that measured compute misses can load only onto non-negative spillovers. The real-data value of 0.24 is therefore, if anything, too high.

Compute measurement matters. The estimated error scale of training-run records is 1.41 $\log_{10}$ units, against 0.05 for the capacity index. With latent compute, own-compute effects are positive, and developer compute grows about 2.4-fold per year.

# 5. Conclusion

Self-supplied research labor makes returns to AI compute depend on a loop gain that combines spillovers with capability-specific substitutability. Benchmark data identify its sign but, over short samples, only within-developer comparisons with good compute measures do so reliably. Over 2024–2026, coding capability accelerated agentic progress, but the loop was not strong enough to make returns to compute self-sustaining. The H1 estimate could partly reflect other inputs that vary within developers, such as hiring, which current data cannot control for. Re-estimating both quantities as data accumulate offers a simple way to monitor whether this changes.

**Declaration of generative AI and AI-assisted technologies in the writing process.** During the preparation of this work the authors used a generative AI system to assist with code development, data analysis, and drafting and editing. After using this tool, the authors reviewed and edited the content as needed and take full responsibility for the content of the publication.

**Data availability.** Data are publicly available from Epoch AI (CC BY 4.0). Code will be made available on publication.

# References

Davidson, T., Halperin, B., Houlden, T., Korinek, A., 2026. When does automating AI research produce explosive growth? Feedback loops in innovation networks. NBER Working Paper 35155.

Epoch AI, 2026a. Benchmarking hub. https://epoch.ai/benchmarks (accessed December 2026).

Epoch AI, 2026b. Frontier data centers hub. https://epoch.ai/data/data-centers (accessed December 2026).

Epoch AI, 2026c. Data on AI models. https://epoch.ai/data (accessed December 2026).

Hoffman, M.D., Gelman, A., 2014. The No-U-Turn sampler: Adaptively setting path lengths in Hamiltonian Monte Carlo. J. Mach. Learn. Res. 15, 1593–1623.

Liu, E., Ma, S., 2021. Innovation networks and R&D allocation. NBER Working Paper 29607.

Santos Silva, J.M.C., Tenreyro, S., 2006. The log of gravity. Rev. Econ. Stat. 88, 641–658.

Talts, S., Betancourt, M., Simpson, D., Vehtari, A., Gelman, A., 2018. Validating Bayesian inference algorithms with simulation-based calibration. arXiv:1804.06788.

Whitfill, P., Wu, C., 2025. Will compute bottlenecks prevent an intelligence explosion? arXiv:2507.23181.
