---
title: "Online Appendix"
subtitle: "When IT Produces Its Own Complement: Compute, AI Capability Spillovers, and the Limits of Recursive Self-Improvement"
---

This appendix supports the main text in six parts. Appendix A proves the formal results of Section 3. Appendix B explains how the benchmark and compute data for Study 1 were built, including the full assignment of benchmarks to capabilities. Appendix C reports additional estimates for Study 1, among them a check of whether the H1 result depends on how benchmarks are assigned to capabilities. Appendix D describes the simulation studies that motivate the empirical design. Appendix E explains how to reproduce the results, and Appendix F gives details of Study 2. Equation numbers without a prefix refer to the main text.

# Appendix A. Proofs

The proofs rely on one preliminary result. Lemma A1 shows that, in each of the three substitution regimes, the research input $F_i(K,L)$ behaves like a simple power of $L$ up to bounded factors. This is what allows the general model (1) to be written in the near-linear form (3).

**Lemma A1 (CES regimes).** *Fix $K>0$ and $L_0>0$, and drop the index $i$. There are constants $0<m\le M<\infty$ such that, for all $L\ge L_0$: (a) if $\sigma<1$, then $m\le F(K,L)\le M$; (b) if $\sigma=1$, then $F(K,L)=K^\gamma L^{1-\gamma}$; (c) if $\sigma>1$, then $mL\le F(K,L)\le ML$. Moreover, $F(K,x_1K)=K\,F(1,x_1)$.*

*Proof.* (a) With $\rho<0$, $\gamma K^\rho+(1-\gamma)L^\rho>\gamma K^\rho$, and raising both sides to the power $1/\rho<0$ reverses the inequality, so $F<\gamma^{1/\rho}K=:M$. Monotonicity in $L$ gives $F\ge F(K,L_0)=:m>0$. (c) With $\rho>0$, $F\ge(1-\gamma)^{1/\rho}L$. For $L\ge L_0$, $K^\rho\le(K/L_0)^\rho L^\rho$, so $F\le(\gamma(K/L_0)^\rho+1-\gamma)^{1/\rho}L$. Part (b) and the homogeneity statement are immediate. $\square$

In words, when compute and labor are complements, extra labor eventually adds nothing (case a); when they are substitutes, the research input grows in proportion to labor (case c); the Cobb–Douglas case lies in between. Because every $\dot x_i>0$, $x_1$ never decreases along a solution, so Lemma A1 applies with $L_0=x_1(0)K$. Substituting into (1) yields (3) with $\psi_i(t)\in[m_i,M_i]$.

**Proof of Theorem 1.** The idea is to follow a single summary of the capability vector, a weighted average of log capabilities, and to show that it satisfies a scalar inequality whose solution either explodes or grows only logarithmically. Choose units so that $x(0)\ge\mathbf 1$.

(i) Normalize the left Perron vector $w>0$ so that $\sum_iw_i=1$ and $w^\top\bar A=\rho w^\top$, and set $v=w\cdot u$. By (3) and Jensen's inequality for the convex exponential,
$$\dot v=\sum_iw_i\theta_i\psi_iK^{\lambda_i}e^{((\bar A-I)u)_i}\ \ge\ c\,\exp\Big(\sum_iw_i((\bar A-I)u)_i\Big)=c\,e^{(\rho-1)v},$$
with $c=\min_i\theta_im_iK^{\lambda_i}$. Comparison with $\dot y=c\,e^{(\rho-1)y}$, $y(0)=v(0)$, shows that $v$ diverges no later than $t^*=e^{-(\rho-1)v(0)}/(c(\rho-1))$.

(ii) Let $r>0$ be the right Perron vector, $\bar Ar=\rho r$, and let $\mu(t)=\max_iu_i(t)/r_i\ge0$. At an index $i$ attaining the maximum, $u\le\mu r$ and $\bar A\ge0$ give $((\bar A-I)u)_i\le\mu\rho r_i-\mu r_i=-(1-\rho)\mu r_i$. Hence the upper Dini derivative satisfies $D^+\mu\le Ce^{-k\mu}$, with $C=\max_i\theta_iM_iK^{\lambda_i}/r_i$ and $k=(1-\rho)\min_ir_i>0$. Integrating, $e^{k\mu(t)}\le e^{k\mu(0)}+kCt$, so $u_i\le r_i\mu=O(\ln t)$ and $x_i=O(t^{r_i/k})$. $\square$

For irreducible systems without the labor channel, Davidson et al. (2026, Proposition 1) show that every component diverges at the same finite time and that the boundary case $\rho=1$ is bounded by double-exponential growth. Our proof of part (i) is shorter but establishes divergence of the weighted mean only.

**Corollary A1 (a single capability).** *For $d=1$, $\bar A=\phi+s\lambda$, so explosion requires $\phi>1$ if $\sigma<1$, $\phi+(1-\gamma)\lambda>1$ if $\sigma=1$, and $\phi+\lambda>1$ if $\sigma>1$. These are the conditions of Whitfill and Wu (2025).*

**Proof of Proposition 2.** The idea is to switch on the labor channel gradually, multiplying it by $\tau\in[0,1]$, and to locate the value of $\tau$ at which the spectral radius crosses one. Let $b=\lambda\circ s\ge0$. By the matrix determinant lemma, $\det(I-A-\tau be_1^\top)=\det(I-A)(1-\tau\Gamma)$, and $\det(I-A)>0$ because $I-A$ is a nonsingular M-matrix (Berman and Plemmons 1994). The map $\tau\mapsto\rho(A+\tau be_1^\top)$ is continuous and non-decreasing on $[0,1]$ and starts below one. Because the spectral radius of a non-negative matrix is an eigenvalue, it can reach one only where the determinant vanishes, that is, at $\tau=1/\Gamma$. If $\Gamma<1$, this point lies outside $[0,1]$, so $\rho(\bar A)<1$. If $\Gamma>1$, then $\rho=1$ at $\tau=1/\Gamma<1$, and strict monotonicity of the spectral radius for irreducible matrices gives $\rho(\bar A)>1$. $\square$

**Remark A1 (relation to Davidson et al. 2026).** With exogenous labor ($b=0$), the normalized matrix of Davidson et al. (2026) is $F=D^{-1}(A-\operatorname{diag}A)$ with $D=\operatorname{diag}(1-\phi_i)$. For $\phi_i<1$, the regular splitting $I-A=D-(A-\operatorname{diag}A)$ gives $\rho(A)<1\iff\rho(F)<1$ (Varga 2000, regular-splitting theorem). The two criteria therefore coincide, and our framework reduces to theirs when the artifact does not supply its own labor.

**Proof of Theorem 3 (sketch).** Along a balanced growth path the exponent in (3), $((\bar A-I)u)_i+\lambda_i\kappa t$, must be constant. For $u=u_0+gt$ this holds exactly when $(\bar A-I)g+\lambda\kappa=0$, so $g=(I-\bar A)^{-1}\lambda\kappa$, and $(I-\bar A)^{-1}=\sum_k\bar A^k\ge0$ when $\rho(\bar A)<1$. For the power cap, $\ln K(t)\le\ln P_{\max}+\ln\eta(t)$, so $\limsup_tt^{-1}\ln K(t)\le g_\eta$. Because (3) is monotone in $\kappa$, the comparison principle carries this bound to $u$. Convergence of every solution to the path follows as in Davidson et al. (2026, Proposition 1). For $d=1$ and $\sigma<1$, the growth rate reduces to the familiar $\lambda\kappa/(1-\phi)$. $\square$

**Proof of Theorem 4.** Assume $\mathcal F$ is continuous and monotone (componentwise order-preserving), with $\mathcal F(x_0)\ge x_0$, and require in the definition of a partial trap that $c_J\ge x_{0,J}$. The proof has three steps.

*A trap rules out surpassing $h$.* If $x_{n,J}\le c_J$, then $x_{n+1,J}=\mathcal F_J(x_{n,J},x_{n,-J})\le\mathcal F_J(c_J,x_{n,-J})\le c_J$. By induction, $x_{n,i}\le c_i\le h_i$ for all $n$.

*Failing to surpass $h$ implies a trap.* By monotonicity and $\mathcal F(x_0)\ge x_0$, the sequence $x_n$ is non-decreasing and has a limit $x_\infty\in(0,\infty]^d$. Let $J$ be the set of coordinates with a finite limit, and let $c_J=x_{\infty,J}$. If $x_n>h$ never holds, some coordinate satisfies $x_{\infty,i}\le h_i$ and belongs to $J$. Fix any $y_{-J}$. Since $x_{n,-J}\to\infty$, eventually $x_{n,-J}\ge y_{-J}$, and then $\mathcal F_J(x_{n,J},y_{-J})\le\mathcal F_J(x_n)=x_{n+1,J}\le c_J$. Letting $n\to\infty$ and using continuity gives $\mathcal F_J(c_J,y_{-J})\le c_J$.

*Finite time.* If no trap exists, every coordinate's limit exceeds $h_i$, so each crosses at a finite $n_i$; take $\max_in_i$. If, in addition, $\mathcal F_i(x)-x_i\ge\delta>0$ for all $i$ and all $x\in[x_0,h]$, applying the scalar argument coordinate by coordinate to $\min(x_n,h)$ gives $n\le\max_i\lceil(h_i-x_{0,i})/\delta\rceil$. On the balanced growth path of Theorem 3, the time to exceed $h$ in every dimension is asymptotically $\max_i(h_i-u_i(0))/g_i$, which is governed by the slowest capability. $\square$

**Proof of Proposition 5.** Part (a) follows from taking logs of (3), with $\varepsilon_i=\ln(\psi_i/\bar\psi_i)$ bounded; under exponential compute growth, $\lambda_i\ln K(t)=\lambda_i\ln K_0+\lambda_i\kappa t$. When $\sigma_i<1$, or once $x_1$ is large, $\psi_i$ is asymptotically constant. For part (b), write the observed score as $\vartheta_j=(u_j-o_j)/\varsigma_j$, with an unknown offset $o_j$ and scale $\varsigma_j>0$. Then (4) holds in $\vartheta$ with slope matrix $(\bar A-I)S$, $S=\operatorname{diag}(\varsigma)$, and the offsets are absorbed in the intercepts. A Metzler matrix $B$ is Hurwitz if and only if there exists $v>0$ with $Bv<0$ (Berman and Plemmons 1994). If $Bv<0$, then $(BS)(S^{-1}v)=Bv<0$ with $S^{-1}v>0$, so $BS$ is Hurwitz; the converse is symmetric. For a Metzler matrix with all diagonal entries above $-1$, $\bar A=I+B\ge0$ and $\rho(\bar A)=1+\alpha(B)$, where $\alpha$ denotes the spectral abscissa. Rescaling scores therefore cannot move the criterion from one side of the threshold to the other. $\square$

# Appendix B. Data Construction

## B.1 Benchmarks and Capabilities

Table B1 lists the 56 benchmarks and the capability to which each is assigned, with the number of model results for each. Scores are normalized between the random-guessing baseline and the ceiling recorded in Epoch AI's benchmark metadata. When a model has several results on the same benchmark (for example, with different scaffolds), we keep the best one, as Epoch AI does.

**Table B1.** Assignment of benchmarks to capabilities (number of model results in parentheses)

| Capability | Benchmarks |
|---|---|
| Coding (13) | WeirdML (170), Aider polyglot (71), Terminal-Bench (59), MirrorCode (52), FrontierCode (46), METR time horizons (45), GSO-Bench (42), SWE-bench Verified (33), FrontierSWE (27), WeirdML v3 (27), PostTrainBench (25), Cybench (22), ExploitBench (9) |
| Mathematics (9) | OTIS Mock AIME 2024–2025 (325), FrontierMath Tiers 1–3 v2 (134), MATH level 5 (108), FrontierMath 2025-02-28 (101), FrontierMath Tier 4 v2 (90), GSM8K (85), ProofBench (83), FrontierMath Tier 4 2025-07-01 (72), Surface Evolver Bench (29) |
| Knowledge and scientific reasoning (18) | GPQA Diamond (347), DTBench (256), MMLU (135), SimpleBench (130), SimpleQA Verified (113), Winogrande (80), ARC AI2 (76), HellaSwag (70), Fiction.LiveBench (61), PIQA (59), BBH (50), OpenBookQA (42), TriviaQA (38), LAMBADA (26), CL-bench (22), CL-bench Life (16), ANLI (11), SuperGLUE (1) |
| Agentic task execution (10) | Mystery Game Puzzles (155), APEX-Agents (72), DeepResearch Bench (41), Balrog (40), Remote Labor Index (21), SpireClimb (18), OSWorld 2.0 (14), The Agent Company (14), GDPval (11), OSWorld (9) |
| Visual-spatial reasoning (6) | ARC-AGI (305), ARC-AGI-2 (293), GeoBench (49), Furniture Assembly (48), VPCT (38), CadEval (14) |

*Notes.* Counts are results over all 943 models, before restricting to the ten developers and the 2024–2026 window.

The assignment follows a simple rule: a benchmark belongs to the capability that its tasks are designed to measure. Most cases are clear, but a few lie near the boundary between coding and agentic capability. SWE-bench Verified, Terminal-Bench, and METR time horizons ask models to complete software tasks over many steps in a realistic environment, so they measure both. We assign them to coding because the task outcome, a working piece of software, is a coding outcome, and because METR's time-horizon suite consists mainly of software and machine-learning engineering tasks. Conversely, the agentic capability includes game and puzzle environments (Balrog, SpireClimb, Mystery Game Puzzles) and research tasks (DeepResearch Bench) in addition to computer use and economically valuable work. Since H1 concerns precisely the link between coding and agentic capability, Appendix C.4 checks whether the H1 result depends on these choices.

The latent measurement model is fitted by alternating least squares, with a ridge penalty on $\vartheta$ and each capability standardized over the models observed in it. Frontier series exist for all five capabilities from August 2024 to November 2026, which gives 28 monthly observations and 25 usable three-month differences per equation.

## B.2 Developer Compute

*Training runs.* For each developer we take the $\log_{10}$ training compute (in FLOP) of every model in Epoch AI's notable-models database published between January 2024 and November 2026. The numbers of records are OpenAI 5, Anthropic 2, Google DeepMind 34, Alibaba 53, DeepSeek 25, Meta 18, xAI 4, Mistral AI 3, Moonshot 6, and Z.ai 9. The "running-maximum" compute series used in the main text is the largest run published by each month. For months before a developer's first record, we carry the first record backward to the start of the window.

*Capacity.* From the Frontier Data Centers hub we take each site's dated series of operational capacity in H100-equivalents, treated as a step function, and the companies listed as its users. A site's capacity in a month is split equally among its users and summed by developer. Users are recorded as of the retrieval date, so we hand-code two assignments that change over time, using the sources cited in the data set. xAI is the sole user of Colossus 1 and Colossus 2 until June 2026. From then on, Colossus 1 is assigned to Anthropic, and Colossus 2 is shared among xAI, Anthropic, and two smaller users. The June 2026 switch date for Colossus 1 is our assumption, chosen to match the documented date for Colossus 2. The index covers 35 months for OpenAI, Google DeepMind, and Meta, 28 for xAI, 18 for Anthropic, 15 for Alibaba, 6 for Mistral AI, and none for DeepSeek, Moonshot, or Z.ai.

*Latent compute model.* Latent log compute follows
$$\begin{aligned}&k_{l,t+1}=k_{l,t}+r_l+s_\nu\nu_{l,t},\\&\text{cap}_{l,t}\sim N(k_{l,t},s_{\text{cap}}^2),\qquad\text{run}_j\sim N\big(k_{l(j),t(j)}+o_{\text{run}},\,s_{\text{run}}^2\big),\end{aligned}$$
with priors $r_l\sim N(\bar r,s_r^2)$, $\bar r\sim N(0.04,0.04^2)$, $s_r\sim\text{HalfNormal}(0.03)$, $s_\nu\sim\text{HalfNormal}(0.05)$, $k_{l,0}\sim N(0,1)$ after centering, $s_{\text{cap}}=0.05+\text{HalfNormal}(0.2)$, $o_{\text{run}}\sim N(0,1)$, and $s_{\text{run}}\sim\text{HalfNormal}(0.7)$. The floor on $s_{\text{cap}}$ is needed because the capacity index moves in discrete steps. Without the floor, the error scale collapses toward zero and the sampler produces divergent transitions (221 in an initial run, none with the floor).

# Appendix C. Additional Estimates

## C.1 Industry-Frontier PPML

All own coefficients are negative, ranging from $-0.07$ to $-0.37$. Besides the coding-to-agentic coefficient, agentic growth loads on mathematics (0.16; 90% interval 0.05–0.36) and visual-spatial capability (0.20; 0.11–0.48), and coding growth loads on the levels of mathematics, knowledge, and agentic capability. The estimated trends are 0.197, $-0.053$, 0.098, 0.197, and 0.082 per year for coding, mathematics, knowledge, agentic, and visual-spatial capability. Uncertainty comes from a moving-block bootstrap with six-month blocks and 1,000 replications. Table C1 shows how the dominant eigenvalue responds to changes in the specification. It stays above one in most specifications, but, as Appendix D.1 shows, this is also what a world without complementarities would produce.

**Table C1.** Dominant eigenvalue of $I+\hat B$ under alternative frontier specifications

| Specification | $\rho$ | 90% interval | Share $>1$ |
|---|---:|---:|---:|
| Baseline (non-negative spillovers, trend, $h=3$, ridge 1) | 1.24 | 0.99–1.30 | 0.92 |
| No trend | 1.30 | 1.00–1.38 | 0.94 |
| Unconstrained spillovers | 1.19 | 0.92–1.24 | 0.63 |
| Adding log frontier training compute | 1.23 | — | — |
| $h=1$; ridge 0.3 / 1 / 3 | 0.97 / 1.07 / 1.11 | — | — |
| $h=6$; ridge 0.3 / 1 / 3 | 1.12 / 1.17 / 1.19 | — | — |

*Notes.* $h$ is the forecast horizon in months.

## C.2 Hierarchical Bayesian Models

*Specification.* Each logit score is $y_{mb}\sim N(a_b\vartheta_{m,d(b)}+c_b,\sigma^2_{d(b)})$. Benchmark parameters have informative priors centered on the first-stage estimates (log-scale standard deviation 0.25 for $a_b$ and standard deviation 0.5 for $c_b$), which fixes the units of each capability. The gap between a released model and its developer's capability stock, $\delta_{m,d}$, is exponentially distributed with a mean specific to each capability. Monthly innovations, the initial state, and the gap scale are parameterized in non-centered form, which improves sampling. In the panel model, month effects follow a Gaussian random walk for each capability, and developer effects are partially pooled, $\gamma_{l,i}\sim N(0,s_\gamma^2)$. We run four chains with 1,000 warm-up and 1,000 retained draws each, a target acceptance rate of 0.9, and initialization at the prior median. The industry model uses 3,824 observations on 847 models, and the panel model uses 3,544 observations on 743 models.

**Table C2.** Hierarchical Bayesian estimates under the neutral and diffuse priors

| Model | Prior | Prior $P(\rho>1)$ | $\rho$ | $P(\rho>1)$ | c→a | $P(\text{c→a}>0.05)$ |
|---|---|---:|---:|---:|---:|---:|
| Industry | Neutral | 0.48 | 1.17 (0.88–1.47) | 0.83 | 0.10 (0.01–0.38) | 0.71 |
| Industry | Diffuse | 1.00 | 1.59 (1.29–1.93) | 1.00 | 0.22 (0.03–0.58) | 0.90 |
| Developer panel | Neutral | 0.48 | 0.98 (0.75–1.20) | 0.45 | 0.51 (0.10–0.97) | 0.98 |
| Developer panel | Diffuse | 1.00 | 1.10 (0.90–1.29) | 0.80 | 0.42 (0.09–0.81) | 0.98 |
| Developer panel, latent compute | Neutral | 0.48 | 0.90 (0.66–1.13) | 0.24 | 0.50 (0.14–0.91) | 0.99 |

*Notes.* Posterior medians with 90% credible intervals. Under the diffuse prior, the prior median of $\rho$ is 2.09 and its prior 90% interval is 1.62–2.59.

*Diagnostics.* Industry models: $\hat R\le1.04$, a minimum effective sample size of 266 for any entry of $B$, and 10 (neutral) and 37 (diffuse) divergent transitions out of 4,000. Developer panel with running-maximum compute: no divergences, $\hat R\le1.01$, and a minimum effective sample size of 562. Latent compute: no divergences, $\hat R\le1.03$, and a minimum effective sample size of 62.

*Developer panel coefficients.* With running-maximum compute, every off-diagonal coefficient lies between 0.19 and 0.51, with posterior probabilities of exceeding 0.05 between 0.87 and 0.98. Own coefficients are near $-1.2$. The own-compute coefficients are close to zero, with 90% intervals within $-0.20$ to $0.40$. With latent compute, their medians are 0.13, 0.02, 0.17, 0.12, and 0.31 for coding, mathematics, knowledge, agentic, and visual-spatial capability; only the visual-spatial interval excludes zero. The estimated parameters of the latent-compute model are $s_{\text{cap}}=0.054$, $s_{\text{run}}=1.41$, and $\bar r=0.032$ $\log_{10}$ units per month.

## C.3 Two-Way Fixed-Effects PPML

Estimating the panel analogue of (4) by PPML with developer and month fixed effects uses 114 developer-month rows for the seven developers observed in all five capabilities long enough to form running-maximum frontiers. Own coefficients range from $-1.0$ to $-2.4$, the dominant eigenvalue is $-0.06$ (block-bootstrap interval $-0.39$ to $0.84$), and the coding-to-agentic coefficient is at its lower bound of zero (0–0.39). As Appendix D.2 shows, this estimator is biased downward at this sample length and has little power.

## C.4 Sensitivity to the Assignment of Benchmarks

A natural concern about H1 is that the result might reflect where we drew the line between coding and agentic capability. If benchmarks that measure agentic skill were classified as coding, for instance, the estimated link from coding to agentic capability could partly reflect agentic capability predicting its own growth. We address this concern by repeating the main specification of Study 1, the Bayesian developer panel with latent compute, under six alternative assignments. For each assignment we refit both the first-stage measurement model and the full Bayesian panel with the same priors, compute data, and sampler settings as in the main text.

The six alternatives fall into three groups. The first group moves boundary benchmarks from coding to agentic capability: SWE-bench Verified alone, METR time horizons alone, and SWE-bench Verified, METR time horizons, and Terminal-Bench together. These are the benchmarks most often described as "agentic coding." The second group drops these three benchmarks altogether, so that neither capability is measured by them. The third group narrows each capability to its core. The narrow agentic capability excludes game, puzzle, and research benchmarks (Balrog, SpireClimb, Mystery Game Puzzles, and DeepResearch Bench) and keeps only computer use and economically valuable work. The narrow coding capability excludes cybersecurity and machine-learning research benchmarks (Cybench, ExploitBench, PostTrainBench, WeirdML, and WeirdML v3) and keeps only software engineering.

**Table C3.** Sensitivity of the H1 coefficient to the assignment of benchmarks (developer panel, latent compute)

| Assignment | Coding / agentic benchmarks | c→a (90% interval) | $P(\text{c→a}>0.05)$ | $P(\rho>1)$ |
|:-----------------------------------|---------:|---------------------:|-----------:|---------:|
| Baseline (Table B1) | 13 / 10 | 0.50 (0.14–0.91) | 0.99 | 0.24 |
| SWE-bench Verified moved to agentic | 12 / 11 | 0.49 (0.12–0.94) | 0.98 | 0.22 |
| METR time horizons moved to agentic | 12 / 11 | 0.49 (0.13–0.93) | 0.99 | 0.23 |
| SWE-bench Verified, METR, Terminal-Bench moved to agentic | 10 / 13 | 0.53 (0.14–0.97) | 0.99 | 0.23 |
| SWE-bench Verified, METR, Terminal-Bench dropped | 10 / 10 | 0.49 (0.11–0.92) | 0.99 | 0.21 |
| Agentic restricted to computer use and work tasks | 13 / 6 | 0.39 (0.09–0.76) | 0.98 | 0.18 |
| Coding restricted to software engineering | 8 / 10 | 0.41 (0.09–0.83) | 0.98 | 0.25 |

*Notes.* Bayesian developer panel with latent compute and the eigenvalue-neutral prior; posterior medians and 90% credible intervals. Each row refits the first-stage measurement model and the full panel. All fits have $\hat R\le1.02$ for every entry of $B$; the two narrowed assignments have 3 divergent transitions out of 4,000 draws, the others none.

The H1 result does not depend on these choices. Across the six alternatives, the posterior median of the coding-to-agentic coefficient ranges from 0.39 to 0.53, against 0.50 in the baseline, and the posterior probability that it exceeds 0.05 stays between 0.98 and 0.99. Moving the boundary benchmarks to the agentic capability, or dropping them, changes the coefficient by less than 0.04. Narrowing either capability to its core lowers the median to about 0.4 and widens the interval, as expected when a capability is measured by fewer benchmarks, but the lower end of the 90% interval stays above 0.08. If the H1 estimate reflected agentic content misclassified as coding, moving the agentic-coding benchmarks out of the coding capability should have weakened it; it does not. The evidence against unbounded returns is equally stable: $P(\rho>1)$ lies between 0.18 and 0.25 in every alternative.

# Appendix D. Simulation Studies

The simulation studies answer a practical question: would our estimators find complementarities, or unbounded returns, in a world where none exist? Each study generates synthetic data with known parameters and the same gaps and noise as the real data, applies the estimator, and records how often it reaches the right conclusion.

## D.1 Frontier Monte Carlo

We simulate the continuous-time system (3). Each month brings Poisson(12) model releases. Each release lags the true path by an exponentially distributed amount (mean 0.5), carries Gaussian noise (standard deviation 0.25), and is observed in each capability with probability 0.5. We rebuild running-maximum frontiers and apply the frontier estimator of Section 4.2. We consider three worlds. In world S the truth is the no-trend point estimate ($\rho=1.30$). In world M the spillovers are the same, but the diagonal is shifted so that $\rho=0.97$. In world N there are no spillovers, only own effects and a common exogenous acceleration that stands in for compute growth.

At 28 months, the length of our real sample, the estimator reports $\rho>1$ in 100% of S samples, 97% of N samples, and 23% of M samples. In other words, with this strong acceleration it almost always reports unbounded returns in a world that has no complementarities at all. Under N, the false-positive rate for the eigenvalue falls to 13% at 60 months and to zero at 120 months. The false-positive rate for the coding-to-agentic coefficient (exceeding 0.05) under N is 68%, 39%, and 1% at 28, 60, and 120 months, and at 120 months detection under M is 100%. Explosive paths under S reach the simulator's numerical cap beyond 28 months and are not reported.

These rates depend on the strength of the common acceleration. In world N, log growth rises by $k=0.06$ per month in every capability. To see how much this matters, we vary $k$ from 0 to 0.075 at 28 months, in world N and in world M with the same acceleration added (200 replications per value). We then measure $k$ in the real data from the month effects $\tau_{t,i}$ of the developer panel with latent compute, which capture the growth component shared by all developers: the average slope across capabilities is 0.025 per month (90% interval 0.010–0.042), with 0.040 for coding, 0.022 for agentic capability, and 0.056 for visual-spatial capability. Table D0 reports the results at representative values.

**Table D0.** Frontier regression at 28 months: error rates by the strength of the common acceleration

| Common acceleration $k$ (per month) | World N: $\hat\rho>1$ | World N: c→a $>0.05$ | World M: $\hat\rho>1$ | World M: $\hat\rho\ge1.24$ |
|:------------------------------------|------:|------:|------:|------:|
| 0 | 0.04 | 0.32 | 0.24 | 0.00 |
| 0.010 (lower end of measured interval) | 0.09 | 0.40 | 0.50 | 0.00 |
| 0.025 (measured) | 0.27 | 0.50 | 0.83 | 0.03 |
| 0.042 (upper end of measured interval) | 0.69 | 0.63 | 0.98 | 0.20 |
| 0.060 (world N of the simulation studies) | 0.95 | 0.68 | 1.00 | 0.56 |

*Notes.* Share of 200 synthetic samples. World M has stable complementarities ($\rho=0.97$). The last column is the share of samples whose estimate is at least as large as the real-data estimate of 1.24.

Three conclusions follow. First, at the measured acceleration the frontier regression reports unbounded returns in most samples from a world whose complementarities are stable, so a frontier estimate above one is weak evidence for H2. Second, the coding-to-agentic coefficient exceeds 0.05 in a third of samples from world N even without any acceleration, so the frontier regression cannot establish H1 on its own. Third, the real-data estimate of 1.24 lies in the upper tail of world M at the measured acceleration, so the frontier series are not uninformative; they suggest that complementarities exist, which the developer panel confirms, but they cannot tell stable from explosive dynamics. The value $k=0.06$ used in the panel simulations below is more than twice the measured value, so the false-positive rates reported there for the panel designs are conservative.

![**Figure D1.** Frontier Monte Carlo: share of samples in which the estimated eigenvalue exceeds one (left) and in which the coding-to-agentic coefficient exceeds 0.05 (right), by world and sample length.](figs/fig3_power.png)

## D.2 Panel Monte Carlo

The panel simulation has ten developers with developer-specific compute paths, the same release-and-measurement process, and a common accelerating trend under N (40 replications per cell). The two-way fixed-effects estimator reports $\rho>1$ in only 25% of S samples at 35 months, and its mean estimate under M is $-0.02$. It never produces a false explosion under N, but it rarely detects a true one. For the coding-to-agentic coefficient, the two-way design reduces false positives relative to the pooled estimator: under N, from 0.60 to 0.40 at 35 months and from 0.40 to 0.15 at 60 months. Detection under M is 0.53 at 35 months and 0.95 at 120 months. At 120 months the common-trend paths of N reach the simulator's numerical cap, so that cell is excluded. These results explain why we do not rely on the frequentist panel estimator in the main text.

![**Figure D2.** Panel Monte Carlo: pooled frontier estimator versus two-way fixed-effects developer-panel estimator.](figs/fig5_panel_mc.png)

## D.3 Bayesian Simulation Check

Before the full calibration study, we refit both Bayesian models to one synthetic benchmark-level data set per world. The synthetic data reproduce the real developers' release counts and the real benchmarks' loadings, with logit noise of standard deviation 0.5. In the cell "N, unrelated compute," the panel model is given the real developers' compute series, which bear no relation to the synthetic capability paths.

**Table D1.** Bayesian simulation check (one synthetic data set per world, neutral prior)

| World | Model | $\rho$ | $P(\rho>1)$ | c→a | $P(\text{c→a}>0.05)$ |
|---|---|---:|---:|---:|---:|
| N | Industry | 1.01 (0.84–1.20) | 0.52 | 0.08 (0.01–0.27) | 0.64 |
| N | Developer panel | 1.09 (0.97–1.20) | 0.91 | 0.12 (0.03–0.25) | 0.87 |
| N, unrelated compute | Developer panel | 1.15 (1.02–1.26) | 0.97 | 0.15 (0.04–0.30) | 0.92 |
| M | Industry | 0.93 (0.74–1.15) | 0.29 | 0.08 (0.01–0.34) | 0.65 |
| M | Developer panel | 0.98 (0.88–1.07) | 0.33 | 0.35 (0.15–0.58) | 1.00 |
| S | Industry | 1.79 (1.65–2.02)$^\dagger$ | 1.00 | 0.13 (0.04–0.32) | 0.92 |
| S | Developer panel | 1.90 (1.80–2.08)$^\dagger$ | 1.00 | 0.54 (0.23–0.82) | 1.00 |

*Notes.* Posterior medians and 90% intervals. Truth: N has no spillovers ($\rho=0.93$, c→a $=0$); M is stable ($\rho=0.97$, c→a $=0.47$); S is explosive ($\rho=1.30$, c→a $=0.47$). $^\dagger$Chains did not converge ($\hat R$ of 2.0 and 3.1); only the direction of these entries is meaningful.

This check shaped the rest of the design. The panel model recovers a real coupling under M, but it is not immune to false positives under N: acceleration specific to a developer that the compute term does not capture loads onto the non-negative couplings. Giving the model an unrelated compute series makes the bias worse. We therefore invested in better compute measurement (Appendix B.2) and in a full calibration study.

## D.4 Calibration Study

World N sets $B$ to the diagonal of the frontier estimate and adds a common accelerating trend (rate parameter 0.06). Worlds M and S shift the diagonal of the frontier estimate so that $\rho=0.97$ and $\rho=1.10$. All worlds have an own-compute effect of 0.3 per $\log_{10}$ unit and developer-specific compute growth. Synthetic capacity is observed wherever the real index is observed, with a developer-specific offset (standard deviation 0.3) and noise (standard deviation 0.1). Synthetic training runs are placed at the developer-months of the real records, with value $k+0.5-\text{Exponential}(0.5)+N(0,0.3^2)$, so that they sit near or below the compute frontier. The running-maximum series is built from the synthetic runs exactly as in the real data. Each data set is fitted with two chains of 500 warm-up and 500 retained draws. Fits with $\hat R\ge1.1$ for any entry of $B$ are excluded from Table 3 of the main text. Across converged fits in world N, posterior medians of the coding-to-agentic coefficient range from 0.04 to 0.14, well below the real-data estimate of 0.50.

# Appendix E. Replication

A single script produces every number, table, and figure. It runs the following steps in order: downloading the Epoch AI data; fitting the measurement model; building the frontier series and running PPML with the bootstrap; the frontier Monte Carlo; the developer panel and two-way fixed-effects PPML; the hierarchical Bayesian models (industry and panel, neutral and diffuse priors); the panel Monte Carlo and the Bayesian simulation check; building the developer compute data and fitting the latent-compute model; the calibration study; the sensitivity analysis of Appendix C.4; collecting the platform statistics and estimating the Study 2 regressions; and the figures. The software is Python 3 with NumPy, pandas, SciPy, and Matplotlib, plus JAX and NumPyro for the Bayesian models. The frequentist steps take about two minutes. Each Bayesian fit takes 3–20 minutes on four CPU cores, the Monte Carlo studies take about two hours, the calibration study about two hours, and the sensitivity analysis about one hour. Collecting the platform statistics takes about 30 minutes. Because the platform reports only the most recent 30 days, the raw platform files collected for this study will be included in the replication package, which will be deposited upon acceptance.

# Appendix F. Study 2 Details

## F.1 Data Collection

OpenRouter's public model pages show, for each listed model, daily usage over the most recent 30 days and the five applications that use the model most. We retrieved these statistics, together with the public model catalog (prices, context length, open-weights status, and listing date), for all 361 listed models on December 5, 2026, covering November 5 to December 5, 2026. Requests were spaced out to limit the load on the service. Daily records report requests, prompt and completion tokens, and tool calls. Application records report tokens and requests over the window and the categories the platform assigns to each application. Among the top applications of all models, the most common categories are CLI agents, personal agents, role-play, general chat, programming tools, IDE extensions, games, and cloud agents; many applications are uncategorized. We classify CLI agents, personal agents, cloud agents, IDE extensions, and programming tools as agentic applications. Uncategorized applications are counted as non-agentic, which makes the agentic application share a conservative measure.

## F.2 Matching to Capability Estimates

Benchmark records in Study 1 often cover several reasoning settings of the same model (for example, low, high, and maximum effort). We collapse them to base models, taking the highest capability score across settings in each capability. We match platform listings to base models by normalized name: lowercase, alphanumeric characters only, with trailing date stamps and variant suffixes removed. Free, batch, and other variants of the same listing are dropped as duplicates. Dated and undated aliases that map to the same base model are pooled, summing usage and taking a token-weighted average of the agentic application share. We keep models with at least 1,000 requests in the window. Of the 316 paid models with usage, 140 match a base model, and 78 of these have coding, agentic, and knowledge scores. The blended price is $0.75$ times the input price plus $0.25$ times the output price per million tokens, reflecting the typical mix of input and output tokens.

## F.3 Additional Results

With standard errors clustered by developer (13 clusters), the coding coefficient for adoption is 1.78 (0.39); the coding and agentic coefficients for agentic use intensity are 0.071 (0.037) and 0.080 (0.028); the coding × agentic interaction is 0.036 (0.011); and the agentic coefficient for the agentic application share is 0.194 (0.041). With so few clusters, these standard errors should be read with caution, which is why the main text reports heteroskedasticity-robust standard errors. Table F1 reports estimates in two subsamples. The first keeps only models whose capability scores rest on at least two benchmark results per capability, which reduces measurement error. The second keeps only recently listed models, whose usage is least affected by the time they have had to build a user base.

**Table F1.** Study 2: Subsample estimates (developer effects and controls included)

| Sample | $N$ | Log tokens: coding | Tool use: coding | Tool use: agentic | Tool use: coding × agentic | App share: agentic |
|---|---:|---:|---:|---:|---:|---:|
| Full sample | 78 | 1.784 (0.431) | 0.071 (0.034) | 0.080 (0.029) | 0.036 (0.015) | 0.194 (0.062) |
| At least two results per capability | 55 | 1.831 (0.508) | 0.051 (0.039) | 0.104 (0.037) | 0.034 (0.021) | 0.262 (0.091) |
| Listed in the last 12 months | 61 | 1.305 (0.373) | 0.034 (0.028) | 0.029 (0.030) | 0.018 (0.015) | 0.078 (0.074) |

*Notes.* Heteroskedasticity-robust standard errors in parentheses. The interaction column is from the specification with the interaction term; other columns are from the main specification. Capabilities are standardized within each sample.
