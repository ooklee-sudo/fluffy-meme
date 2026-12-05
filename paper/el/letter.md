---
title: "Spurious Explosions: Testing for Self-Sustaining AI Progress with Benchmark Data"
---

[Author name(s), affiliation(s), and corresponding author's address]

**Abstract.** When AI systems do AI research, returns to compute become unbounded if a loop gain linking capabilities exceeds one. A natural test regresses the growth of frontier benchmark capabilities on their levels. We show that, in samples of current length, this regression reports explosive growth in 97% of simulated economies that have no spillovers at all, because a common acceleration in compute mimics spillovers. A within-developer Bayesian panel with measured compute removes false spillovers and makes the explosion test informative in one direction. Applied to ten AI developers, it finds a coding-to-agentic spillover but no evidence of explosion.

**Keywords:** artificial intelligence; explosive growth; recursive self-improvement; compute; spurious regression; calibration

**JEL codes:** O33, O41, O47, C11, C23

**Highlights**

- Frontier regressions on AI benchmarks spuriously indicate explosive growth.
- With 28 months of data the false-positive rate is 97% in a no-spillover world.
- A common acceleration in compute masquerades as spillovers between capabilities.
- A within-developer panel with measured compute removes false spillovers.
- Coding raises agentic growth, but self-sustaining returns are not supported.

\newpage

# 1. Introduction

AI developers increasingly use their own models to write code, run experiments, and analyze results. If this automated research labor grows with compute and with the models' research ability, progress could become self-sustaining, the scenario usually called recursive self-improvement. Theory states when this happens: whether compute bottlenecks bind depends on the elasticity of substitution between compute and research labor (Whitfill and Wu, 2025), and in a network of capabilities or sectors on a spectral condition (Liu and Ma, 2021; Davidson et al., 2026). The natural way to take these conditions to data is to regress the growth of each capability at the frontier on the levels of all capabilities and to check whether the implied dominant eigenvalue exceeds one.

This letter shows that, at current sample lengths, this regression is close to uninformative, and proposes a design that is not. The problem is simple. If all capabilities benefit from a common input, such as compute, that accelerates faster than a trend allows, then every capability grows fast precisely when every capability is high. In a short sample this looks like capabilities feeding one another. In simulations calibrated to benchmark data, the frontier regression reports explosion in 97% of samples from a world with no spillovers. Applied to real data, it reports explosion too ($\hat\rho=1.24$). Comparing developers within the same month, with compute measured from satellite-based data-center records, removes false spillovers entirely and turns the explosion test into a one-sided test. On real data, this design finds a well-identified spillover from coding to agentic capability but no support for explosion.

# 2. Framework

Let $x\in\mathbb R^d_{>0}$ be AI capabilities with logs $u=\ln x$; capability 1 is research ability, proxied by coding. Compute is $K$, and research labor is supplied by the AI itself, $L=x_1K$. Each capability evolves as $\dot x_i=\theta_i\prod_jx_j^{a_{ij}}F_i(K,L)^{\lambda_i}$, where $F_i$ is a CES aggregate with elasticity $\sigma_i$. Let $s_i$ equal 0, $1-\gamma_i$ (the labor share parameter of $F_i$), or 1 as $\sigma_i$ is below, equal to, or above one, and let $\bar A=A+(\lambda\circ s)e_1^\top$.

**Proposition 1.** *(i) With constant $K$ and $\bar A$ irreducible, capabilities diverge in finite time if $\rho(\bar A)>1$ and grow at most polynomially if $\rho(\bar A)<1$. (ii) If $\rho(A)<1$, then $\rho(\bar A)\gtrless1$ as the loop gain $\Gamma=e_1^\top(I-A)^{-1}(\lambda\circ s)$ is $\gtrless1$. (iii) Up to bounded terms,*
$$\ln\dot u_i=c_i+\big((\bar A-I)u\big)_i+\lambda_i\ln K+\varepsilon_i,\tag{1}$$
*and if the off-diagonal entries of $B=\bar A-I$ are non-negative, the sign of $\rho(\bar A)-1$ is unchanged when capabilities are measured in arbitrary affine units.*

Proofs are in the online appendix. Part (i) nests the one-capability conditions of Whitfill and Wu (2025) and, without self-supplied labor, the criterion of Davidson et al. (2026). Part (ii) says that returns are unbounded when an extra unit of AI labor, propagated through the spillover network, returns more than one unit of research ability. Part (iii) makes the test feasible with benchmark scores, which have no natural units, and shows that compute belongs in the regression.

# 3. Why frontier regressions find explosions

We use 4,330 results for 943 models on 56 benchmarks from the Epoch AI Benchmarking Hub (Epoch AI, 2026a), assigned to five capabilities (coding, mathematics, knowledge, agentic tasks, visual-spatial reasoning) and linked into continuous scores with a latent-variable model. For each capability and month, the frontier is the best score released so far, giving 28 months (August 2024 to November 2026). We estimate (1) on three-month forward differences by Poisson pseudo-maximum likelihood (Santos Silva and Tenreyro, 2006), with a linear trend in place of compute and non-negative off-diagonal entries, as Proposition 1(iii) requires. The estimate is $\rho=1.24$, above one in 92% of block-bootstrap replications, and the largest spillover runs from coding to agentic capability (0.44).

To see whether this is evidence, we simulate the model with the real data's release frequency, measurement noise, and missingness, and apply the same estimator. In world N there are no spillovers, only own effects and a common accelerating input; in world M spillovers are stable ($\rho=0.97$); in world S they are explosive ($\rho=1.30$). Figure 1(a) shows the result. At 28 months the estimator reports $\rho>1$ in 97% of samples from world N and a coding-to-agentic spillover above 0.05 in 68%. The false-positive rates fall to 13% and 39% at 60 months and to zero only at 120 months. The real-data estimate is therefore what one would expect whether or not capabilities feed one another. The mechanism is one-sided: with non-negative spillovers, any unmodeled common acceleration can load only onto them, pushing $\rho$ up.

![**Figure 1.** Simulated error rates. (a) Frontier regression with a linear trend: share of samples from world N (no spillovers) in which the estimated eigenvalue exceeds one or the coding-to-agentic coefficient exceeds 0.05, by sample length (100 replications per point). (b) At the current sample length: frontier regression (28 months), two-way fixed-effects developer panel (35 months, 40 replications), and the Bayesian developer panel with latent compute (posterior probability above 0.9; 25 converged fits). Worlds S use $\rho=1.30$ in the first two designs and $\rho=1.10$ in the third.](figs/fig_el_identification.png)

# 4. A design that works

The fix is to compare producers within a period. Ten developers account for 3,544 results on 743 models released between January 2024 and November 2026. For developer $l$ in month $t$, latent capability evolves as $u_{l,t+1}=u_{l,t}+g_{l,t}$ with
$$\ln g_{l,t,i}=c_i+\gamma_{l,i}+\tau_{t,i}+\textstyle\sum_jB_{ij}u_{l,t,j}+\lambda_ik_{l,t}+s_i\varepsilon_{l,t,i}.\tag{2}$$
Month effects $\tau_{t,i}$ absorb any common path, so $B$ is identified only from whether a developer that is ahead in one capability subsequently grows faster in another, relative to other developers in the same month. Three further ingredients matter. First, compute $k_{l,t}$ is latent, measured by a data-center capacity index built from satellite imagery and permits (Epoch AI, 2026b) and by training-run records (Epoch AI, 2026c). The estimated error of training-run records is 1.41 $\log_{10}$ units, against 0.05 for the capacity index, so the conventional measure is nearly noise. Second, the prior must be checked on $\rho$, not coefficient by coefficient: independent half-normal priors on the twenty off-diagonal entries imply $P(\rho>1)=0.9999$. We use a hierarchical prior that implies $P(\rho>1)=0.48$. Third, the decision rules must be calibrated on synthetic economies that reproduce the real data's gaps (Talts et al., 2018).

Figure 1(b) compares the designs. The obvious frequentist alternative, a two-way fixed-effects panel, never reports a false explosion, but it also detects a true one in only 25% of samples, because fixed effects with lagged levels are biased downward in short panels (Nickell, 1981). The Bayesian panel with latent compute never reports a false coding-to-agentic spillover and always detects a true one. Its explosion test is still biased upward: in world N it reports $P(\rho>1)>0.9$ in 38% of fits. The test is therefore one-sided. A high posterior probability of explosion is not evidence, but a low one is, because the bias runs toward explosion.

# 5. Application

Table 1 reports the estimates. As the design removes common acceleration, the evidence for explosion disappears: $P(\rho>1)$ falls from 0.92 for the frontier to 0.24 in the developer panel with latent compute, below its prior of 0.48. The coding-to-agentic spillover, in contrast, survives and becomes more precise (0.50; $P>0.05$ of 0.99), passing a rule whose simulated false-positive rate is zero. The spillover is not an artifact of where the line between coding and agentic benchmarks is drawn: under six alternative assignments (moving SWE-bench Verified, METR time horizons, and Terminal-Bench to the agentic capability or dropping them, and narrowing either capability to its core), its posterior median ranges from 0.39 to 0.53 and $P>0.05$ stays at 0.98 or above.

**Table 1.** Explosion criterion ($\rho$) and coding-to-agentic spillover (c→a)

| Design | $\rho$ (90% CI) | $P(\rho>1)$ | c→a (90% CI) | $P(\text{c→a}>0.05)$ |
|:------------------------------------------|------------------:|------------:|------------------:|------------------:|
| Frontier, PPML | 1.24 (0.99–1.30) | 0.92$^a$ | 0.44 (0.02–0.53) | — |
| Frontier, Bayesian | 1.17 (0.88–1.47) | 0.83 | 0.10 (0.01–0.38) | 0.71 |
| Panel | 0.98 (0.75–1.20) | 0.45 | 0.51 (0.10–0.97) | 0.98 |
| Panel, latent compute | 0.90 (0.66–1.13) | 0.24 | 0.50 (0.14–0.91) | 0.99 |
| Prior | 0.43–1.58 | 0.48 | — | 0.41 |

*Notes.* Panel rows are Bayesian developer panels. Posterior medians and 90% credible intervals; NUTS sampling (Hoffman and Gelman, 2014). $^a$Share of block-bootstrap replications.

# 6. Conclusion

Regressions on frontier benchmark series are the obvious way to test whether AI progress has become self-sustaining, and at current sample lengths they will say that it has whether or not it has. Three practices avoid this: identify spillovers from differences between developers within a period, measure compute directly rather than through training-run records, and check what the prior implies for the eigenvalue criterion before reading its posterior. With these practices, the data support a real spillover from coding to agentic capability over 2024–2026, but not self-sustaining returns to compute. Because the remaining bias points toward explosion, re-estimating the criterion as data accumulate is a conservative way to monitor whether this changes.

**Declaration of generative AI and AI-assisted technologies in the writing process.** During the preparation of this work the authors used a generative AI system to assist with code development, data analysis, and drafting and editing. After using this tool, the authors reviewed and edited the content as needed and take full responsibility for the content of the publication.

**Data availability.** Data are publicly available from Epoch AI (CC BY 4.0). Code will be made available on publication.

# References

Davidson, T., Halperin, B., Houlden, T., Korinek, A., 2026. When does automating AI research produce explosive growth? Feedback loops in innovation networks. NBER Working Paper 35155.

Epoch AI, 2026a. Benchmarking hub. https://epoch.ai/benchmarks (accessed December 2026).

Epoch AI, 2026b. Frontier data centers hub. https://epoch.ai/data/data-centers (accessed December 2026).

Epoch AI, 2026c. Data on AI models. https://epoch.ai/data (accessed December 2026).

Hoffman, M.D., Gelman, A., 2014. The No-U-Turn sampler: Adaptively setting path lengths in Hamiltonian Monte Carlo. J. Mach. Learn. Res. 15, 1593–1623.

Liu, E., Ma, S., 2021. Innovation networks and R&D allocation. NBER Working Paper 29607.

Nickell, S., 1981. Biases in dynamic models with fixed effects. Econometrica 49, 1417–1426.

Santos Silva, J.M.C., Tenreyro, S., 2006. The log of gravity. Rev. Econ. Stat. 88, 641–658.

Talts, S., Betancourt, M., Simpson, D., Vehtari, A., Gelman, A., 2018. Validating Bayesian inference algorithms with simulation-based calibration. arXiv:1804.06788.

Whitfill, P., Wu, C., 2025. Will compute bottlenecks prevent an intelligence explosion? arXiv:2507.23181.
