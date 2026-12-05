---
title: "Online Appendix"
subtitle: "When IT Produces Its Own Complement: Compute, AI Capability Spillovers, and the Limits of Recursive Self-Improvement"
---

This appendix contains the proofs (Appendix A), details of data construction for Study 1 (Appendix B), additional estimates for Study 1 (Appendix C), the simulation studies (Appendix D), replication instructions (Appendix E), and details of Study 2 (Appendix F). Equation numbers without a prefix refer to the main text.

# Appendix A. Proofs

**Lemma A1 (CES regimes).** *Fix $K>0$ and $L_0>0$, and drop the index $i$. There are constants $0<m\le M<\infty$ such that, for all $L\ge L_0$: (a) if $\sigma<1$, then $m\le F(K,L)\le M$; (b) if $\sigma=1$, then $F(K,L)=K^\gamma L^{1-\gamma}$; (c) if $\sigma>1$, then $mL\le F(K,L)\le ML$. Moreover, $F(K,x_1K)=K\,F(1,x_1)$.*

*Proof.* (a) With $\rho<0$, $\gamma K^\rho+(1-\gamma)L^\rho>\gamma K^\rho$, and raising both sides to the power $1/\rho<0$ reverses the inequality, so $F<\gamma^{1/\rho}K=:M$. Monotonicity in $L$ gives $F\ge F(K,L_0)=:m>0$. (c) With $\rho>0$, $F\ge(1-\gamma)^{1/\rho}L$. For $L\ge L_0$, $K^\rho\le(K/L_0)^\rho L^\rho$, so $F\le(\gamma(K/L_0)^\rho+1-\gamma)^{1/\rho}L$. Part (b) and the homogeneity statement are immediate. $\square$

Because every $\dot x_i>0$, $x_1$ is non-decreasing along solutions, so Lemma A1 applies with $L_0=x_1(0)K$. Substituting into (1) yields (3) with $\psi_i(t)\in[m_i,M_i]$.

**Proof of Theorem 1.** Choose units so that $x(0)\ge\mathbf 1$. (i) Normalize the left Perron vector $w>0$ so that $\sum_iw_i=1$ and $w^\top\bar A=\rho w^\top$, and set $v=w\cdot u$. By (3) and Jensen's inequality for the convex exponential,
$$\dot v=\sum_iw_i\theta_i\psi_iK^{\lambda_i}e^{((\bar A-I)u)_i}\ \ge\ c\,\exp\Big(\sum_iw_i((\bar A-I)u)_i\Big)=c\,e^{(\rho-1)v},$$
with $c=\min_i\theta_im_iK^{\lambda_i}$. Comparison with $\dot y=c\,e^{(\rho-1)y}$, $y(0)=v(0)$, shows that $v$ diverges no later than $t^*=e^{-(\rho-1)v(0)}/(c(\rho-1))$.

(ii) Let $r>0$ be the right Perron vector, $\bar Ar=\rho r$, and let $\mu(t)=\max_iu_i(t)/r_i\ge0$. At an index $i$ attaining the maximum, $u\le\mu r$ and $\bar A\ge0$ give $((\bar A-I)u)_i\le\mu\rho r_i-\mu r_i=-(1-\rho)\mu r_i$. Hence the upper Dini derivative satisfies $D^+\mu\le Ce^{-k\mu}$, with $C=\max_i\theta_iM_iK^{\lambda_i}/r_i$ and $k=(1-\rho)\min_ir_i>0$. Integrating, $e^{k\mu(t)}\le e^{k\mu(0)}+kCt$, so $u_i\le r_i\mu=O(\ln t)$ and $x_i=O(t^{r_i/k})$. $\square$

For irreducible systems without the labor channel, Davidson et al. (2026, Proposition 1) show that every component diverges at the same finite time and that the boundary case $\rho=1$ is bounded by double-exponential growth. Our proof of part (i) is shorter but delivers divergence of the weighted mean only.

**Corollary A1 (the case $d=1$).** *For $d=1$, $\bar A=\phi+s\lambda$, so explosion requires $\phi>1$ if $\sigma<1$, $\phi+(1-\gamma)\lambda>1$ if $\sigma=1$, and $\phi+\lambda>1$ if $\sigma>1$. These are the conditions of Whitfill and Wu (2025).*

**Proof of Proposition 2.** Let $b=\lambda\circ s\ge0$. By the matrix determinant lemma, $\det(I-A-\tau be_1^\top)=\det(I-A)(1-\tau\Gamma)$, and $\det(I-A)>0$ because $I-A$ is a nonsingular M-matrix (Berman and Plemmons 1994). The map $\tau\mapsto\rho(A+\tau be_1^\top)$ is continuous and non-decreasing on $[0,1]$ and starts below one. Because the spectral radius of a non-negative matrix is an eigenvalue, it can reach one only where the determinant vanishes, that is, at $\tau=1/\Gamma$. If $\Gamma<1$, this point lies outside $[0,1]$, so $\rho(\bar A)<1$. If $\Gamma>1$, then $\rho=1$ at $\tau=1/\Gamma<1$, and strict monotonicity of the spectral radius for irreducible matrices gives $\rho(\bar A)>1$. $\square$

**Remark A1 (relation to Davidson et al. 2026).** With exogenous labor ($b=0$), the normalized matrix of Davidson et al. (2026) is $F=D^{-1}(A-\operatorname{diag}A)$ with $D=\operatorname{diag}(1-\phi_i)$. For $\phi_i<1$, the regular splitting $I-A=D-(A-\operatorname{diag}A)$ gives $\rho(A)<1\iff\rho(F)<1$ (Varga 2000, regular-splitting theorem). The two criteria therefore coincide.

**Proof of Theorem 3 (sketch).** Along a balanced growth path the exponent in (3), $((\bar A-I)u)_i+\lambda_i\kappa t$, must be constant. For $u=u_0+gt$ this holds exactly when $(\bar A-I)g+\lambda\kappa=0$, so $g=(I-\bar A)^{-1}\lambda\kappa$, and $(I-\bar A)^{-1}=\sum_k\bar A^k\ge0$ when $\rho(\bar A)<1$. For the power cap, $\ln K(t)\le\ln P_{\max}+\ln\eta(t)$, so $\limsup_tt^{-1}\ln K(t)\le g_\eta$. Monotonicity of (3) in $\kappa$ and the comparison principle carry the bound to $u$. Convergence of every solution to the path follows as in Davidson et al. (2026, Proposition 1). For $d=1$ and $\sigma<1$, the growth rate reduces to the familiar $\lambda\kappa/(1-\phi)$. $\square$

**Proof of Theorem 4.** Assume $\mathcal F$ is continuous and monotone (componentwise order-preserving), with $\mathcal F(x_0)\ge x_0$, and require in the definition of a partial trap that $c_J\ge x_{0,J}$.

*A trap implies never.* If $x_{n,J}\le c_J$, then $x_{n+1,J}=\mathcal F_J(x_{n,J},x_{n,-J})\le\mathcal F_J(c_J,x_{n,-J})\le c_J$. By induction, $x_{n,i}\le c_i\le h_i$ for all $n$.

*Never implies a trap.* By monotonicity and $\mathcal F(x_0)\ge x_0$, the sequence $x_n$ is non-decreasing and has a limit $x_\infty\in(0,\infty]^d$. Let $J$ be the set of coordinates with a finite limit, and let $c_J=x_{\infty,J}$. If $x_n>h$ never holds, some coordinate satisfies $x_{\infty,i}\le h_i$ and belongs to $J$. Fix any $y_{-J}$. Since $x_{n,-J}\to\infty$, eventually $x_{n,-J}\ge y_{-J}$, and then $\mathcal F_J(x_{n,J},y_{-J})\le\mathcal F_J(x_n)=x_{n+1,J}\le c_J$. Letting $n\to\infty$ and using continuity gives $\mathcal F_J(c_J,y_{-J})\le c_J$.

*Finite time.* If no trap exists, every coordinate's limit exceeds $h_i$, so each crosses at a finite $n_i$; take $\max_in_i$. If, in addition, $\mathcal F_i(x)-x_i\ge\delta>0$ for all $i$ and all $x\in[x_0,h]$, applying the scalar argument coordinatewise to $\min(x_n,h)$ gives $n\le\max_i\lceil(h_i-x_{0,i})/\delta\rceil$. On the balanced growth path of Theorem 3, the time to exceed $h$ in every dimension is asymptotically $\max_i(h_i-u_i(0))/g_i$. $\square$

**Proof of Proposition 5.** Part (a) follows from taking logs of (3), with $\varepsilon_i=\ln(\psi_i/\bar\psi_i)$ bounded; under exponential compute growth, $\lambda_i\ln K(t)=\lambda_i\ln K_0+\lambda_i\kappa t$. When $\sigma_i<1$, or once $x_1$ is large, $\psi_i$ is asymptotically constant. For (b), write $\vartheta_j=(u_j-o_j)/\varsigma_j$. Then (4) holds in $\vartheta$ with slope matrix $(\bar A-I)S$, $S=\operatorname{diag}(\varsigma)$, and offsets absorbed in the intercepts. A Metzler matrix $B$ is Hurwitz if and only if there exists $v>0$ with $Bv<0$ (Berman and Plemmons 1994). If $Bv<0$, then $(BS)(S^{-1}v)=Bv<0$ with $S^{-1}v>0$, so $BS$ is Hurwitz; the converse is symmetric. For a Metzler matrix with all diagonal entries above $-1$, $\bar A=I+B\ge0$ and $\rho(\bar A)=1+\alpha(B)$, where $\alpha$ denotes the spectral abscissa. $\square$

# Appendix B. Data Construction

## B.1 Benchmarks and Dimensions

The five dimensions and their benchmarks are: coding (13 benchmarks, e.g., SWE-bench Verified, Terminal-Bench, Cybench, METR time horizons); mathematics (9; GSM8K, MATH level 5, OTIS mock AIME, FrontierMath variants, ProofBench); knowledge and scientific reasoning (18; GPQA Diamond, MMLU, SimpleQA, BBH, and others); agentic task execution (10; OSWorld, The Agent Company, APEX-Agents, Remote Labor Index, GDPval); and visual-spatial reasoning (6; VPCT, GeoBench, CadEval, Furniture Assembly, ARC-AGI 1 and 2). Scores are normalized by the random baseline and ceiling recorded in Epoch's metadata.

The latent measurement model is fitted by alternating least squares, with a ridge penalty on $\vartheta$ and each dimension standardized over the models observed in it. Frontier series exist for all five dimensions from August 2024 to November 2026, which gives 28 monthly observations and 25 usable three-month differences per equation.

## B.2 Lab Compute

*Training runs.* For each lab we take the $\log_{10}$ training compute (FLOP) of every model in Epoch AI's notable-models database published between January 2024 and November 2026. The numbers of records are OpenAI 5, Anthropic 2, Google DeepMind 34, Alibaba 53, DeepSeek 25, Meta 18, xAI 4, Mistral AI 3, Moonshot 6, and Z.ai 9. The "running-maximum" compute series used in the main text is the largest run published by each month, carried backward to the start of the window for months before the first record.

*Capacity.* From the Frontier Data Centers hub we take each site's dated series of operational capacity in H100-equivalents, treated as a step function, and its listed users. A site's capacity in a month is split equally among its users and summed by lab. Users are recorded as of the retrieval date, so we hand-code two time-varying assignments from the sources cited in the data set. xAI is the sole user of Colossus 1 and Colossus 2 until June 2026. From then on, Colossus 1 is assigned to Anthropic, and Colossus 2 is shared among xAI, Anthropic, and two smaller users. The June 2026 switch date for Colossus 1 is our assumption, aligned with the documented date for Colossus 2. The index has 35 months of coverage for OpenAI, Google DeepMind, and Meta, 28 for xAI, 18 for Anthropic, 15 for Alibaba, and 6 for Mistral AI, and none for DeepSeek, Moonshot, or Z.ai.

*Latent compute model.* Latent log compute follows
$$\begin{aligned}&k_{l,t+1}=k_{l,t}+r_l+s_\nu\nu_{l,t},\\&\text{cap}_{l,t}\sim N(k_{l,t},s_{\text{cap}}^2),\qquad\text{run}_j\sim N\big(k_{l(j),t(j)}+o_{\text{run}},\,s_{\text{run}}^2\big),\end{aligned}$$
with priors $r_l\sim N(\bar r,s_r^2)$, $\bar r\sim N(0.04,0.04^2)$, $s_r\sim\text{HalfNormal}(0.03)$, $s_\nu\sim\text{HalfNormal}(0.05)$, $k_{l,0}\sim N(0,1)$ after centering, $s_{\text{cap}}=0.05+\text{HalfNormal}(0.2)$, $o_{\text{run}}\sim N(0,1)$, and $s_{\text{run}}\sim\text{HalfNormal}(0.7)$. The floor on $s_{\text{cap}}$ is needed because the capacity index is a step function; without it the error scale collapses toward zero and the sampler produces divergent transitions (221 in an initial run, none with the floor).

# Appendix C. Additional Estimates

## C.1 Industry-Frontier PPML

All own coefficients are negative, ranging from $-0.07$ to $-0.37$. Besides the coding-to-agentic coefficient, agentic growth loads on mathematics (0.16; 90% interval 0.05–0.36) and visual-spatial capability (0.20; 0.11–0.48), and coding growth loads on mathematics, knowledge, and agentic levels. Estimated trends are 0.197, $-0.053$, 0.098, 0.197, and 0.082 per year for coding, mathematics, knowledge, agentic, and visual-spatial capability. Uncertainty is from a moving-block bootstrap with six-month blocks and 1,000 replications. Table C1 reports alternative specifications.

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

*Specification.* Each logit score is $y_{mb}\sim N(a_b\vartheta_{m,d(b)}+c_b,\sigma^2_{d(b)})$. Benchmark parameters have informative priors centered on the first-stage estimates (log-scale standard deviation 0.25 for $a_b$ and standard deviation 0.5 for $c_b$). Model gaps are $\delta_{m,d}\sim\text{Exponential}$ with dimension-specific means. Monthly innovations, the initial state, and the gap scale are non-centered. In the panel model, month effects follow a Gaussian random walk per dimension, and lab effects are partially pooled, $\gamma_{l,i}\sim N(0,s_\gamma^2)$. We run four chains with 1,000 warm-up and 1,000 retained draws each, a target acceptance rate of 0.9, and initialization at the prior median. The industry model uses 3,824 observations on 847 models and the panel model 3,544 observations on 743 models.

**Table C2.** Hierarchical Bayesian estimates under the neutral and diffuse priors

| Model | Prior | Prior $P(\rho>1)$ | $\rho$ | $P(\rho>1)$ | c→a | $P(\text{c→a}>0.05)$ |
|---|---|---:|---:|---:|---:|---:|
| Industry | Neutral | 0.48 | 1.17 (0.88–1.47) | 0.83 | 0.10 (0.01–0.38) | 0.71 |
| Industry | Diffuse | 1.00 | 1.59 (1.29–1.93) | 1.00 | 0.22 (0.03–0.58) | 0.90 |
| Lab panel | Neutral | 0.48 | 0.98 (0.75–1.20) | 0.45 | 0.51 (0.10–0.97) | 0.98 |
| Lab panel | Diffuse | 1.00 | 1.10 (0.90–1.29) | 0.80 | 0.42 (0.09–0.81) | 0.98 |
| Lab panel, latent compute | Neutral | 0.48 | 0.90 (0.66–1.13) | 0.24 | 0.50 (0.14–0.91) | 0.99 |

*Notes.* Posterior medians with 90% credible intervals. Under the diffuse prior, the prior median of $\rho$ is 2.09 and its prior 90% interval is 1.62–2.59.

*Diagnostics.* Industry models: $\hat R\le1.04$, minimum effective sample size 266 for any entry of $B$, and 10 (neutral) and 37 (diffuse) divergent transitions out of 4,000. Lab panel (running-maximum compute): no divergences, $\hat R\le1.01$, minimum effective sample size 562. Latent compute: no divergences, $\hat R\le1.03$, minimum effective sample size 62.

*Lab panel coefficients.* With running-maximum compute, every off-diagonal coefficient lies between 0.19 and 0.51, with posterior probabilities of exceeding 0.05 between 0.87 and 0.98. Own coefficients are near $-1.2$. The own-compute coefficients are close to zero, with 90% intervals within $-0.20$ to $0.40$. With latent compute, their medians are 0.13, 0.02, 0.17, 0.12, and 0.31 for coding, mathematics, knowledge, agentic, and visual-spatial capability; only the visual-spatial interval excludes zero. The estimated latent-compute parameters are $s_{\text{cap}}=0.054$, $s_{\text{run}}=1.41$, and $\bar r=0.032$ $\log_{10}$ units per month.

## C.3 Two-Way Fixed-Effects PPML

Estimating the panel analogue of (4) by PPML with lab and month fixed effects uses 114 lab-month rows for the seven labs observed in all five dimensions long enough to form running-maximum frontiers. Own coefficients range from $-1.0$ to $-2.4$, the dominant eigenvalue is $-0.06$ (block-bootstrap interval $-0.39$ to $0.84$), and the coding-to-agentic coefficient is at the bound of zero (0–0.39).

# Appendix D. Simulation Studies

## D.1 Frontier Monte Carlo

We simulate the continuous-time system (3). Each month brings Poisson(12) model releases. Each release lags the true path by an exponential amount (mean 0.5), carries Gaussian noise (standard deviation 0.25), and is observed in each dimension with probability 0.5. We rebuild running-maximum frontiers and apply the estimator of Section 5.1. In world S the truth is the no-trend point estimate ($\rho=1.30$). In world M spillovers are the same, but the diagonal is shifted so that $\rho=0.97$. In world N there are no spillovers, only own effects and a common exogenous acceleration standing in for compute growth.

At 28 months the estimator reports $\rho>1$ in 100% of S samples, 97% of N samples, and 23% of M samples. Under N, the eigenvalue false-positive rate falls to 13% at 60 months and zero at 120 months. The false-positive rate for the coding-to-agentic coefficient (exceeding 0.05) under N is 68%, 39%, and 1% at 28, 60, and 120 months, and at 120 months detection under M is 100%. Explosive paths under S reach the simulator's numerical cap beyond 28 months and are not reported.


![**Figure D1.** Frontier Monte Carlo: share of samples in which the estimated eigenvalue exceeds one (left) and in which the coding-to-agentic coefficient exceeds 0.05 (right), by world and sample length.](figs/fig3_power.png)

## D.2 Panel Monte Carlo

The panel simulation has ten labs with lab-specific compute paths, the same release-and-measurement process, and a common accelerating trend under N (40 replications per cell). The two-way fixed-effects estimator reports $\rho>1$ in only 25% of S samples at 35 months, and its mean estimate under M is $-0.02$. It never produces a false explosion under N, but it rarely detects a true one. For the coding-to-agentic coefficient, the two-way design reduces false positives relative to the pooled estimator: under N, from 0.60 to 0.40 at 35 months and from 0.40 to 0.15 at 60 months. Detection under M is 0.53 at 35 months and 0.95 at 120 months. At 120 months the common-trend paths of N reach the simulator's numerical cap, so that cell is excluded.

![**Figure D2.** Panel Monte Carlo: pooled frontier estimator versus two-way fixed-effects lab-panel estimator.](figs/fig5_panel_mc.png)

## D.3 Bayesian Simulation Check

Before the full calibration study, we refit both Bayesian models to one synthetic benchmark-level data set per world. The synthetic data reproduce the real labs' release counts and the real benchmarks' loadings, with logit noise of standard deviation 0.5. In cell "N, unrelated compute" the panel model is given the real labs' compute series, which are unrelated to the synthetic paths.

**Table D1.** Bayesian simulation check (one synthetic data set per world, neutral prior)

| World | Model | $\rho$ | $P(\rho>1)$ | c→a | $P(\text{c→a}>0.05)$ |
|---|---|---:|---:|---:|---:|
| N | Industry | 1.01 (0.84–1.20) | 0.52 | 0.08 (0.01–0.27) | 0.64 |
| N | Lab panel | 1.09 (0.97–1.20) | 0.91 | 0.12 (0.03–0.25) | 0.87 |
| N, unrelated compute | Lab panel | 1.15 (1.02–1.26) | 0.97 | 0.15 (0.04–0.30) | 0.92 |
| M | Industry | 0.93 (0.74–1.15) | 0.29 | 0.08 (0.01–0.34) | 0.65 |
| M | Lab panel | 0.98 (0.88–1.07) | 0.33 | 0.35 (0.15–0.58) | 1.00 |
| S | Industry | 1.79 (1.65–2.02)$^\dagger$ | 1.00 | 0.13 (0.04–0.32) | 0.92 |
| S | Lab panel | 1.90 (1.80–2.08)$^\dagger$ | 1.00 | 0.54 (0.23–0.82) | 1.00 |

*Notes.* Posterior medians and 90% intervals. Truth: N has no spillovers ($\rho=0.93$, c→a $=0$); M is stable ($\rho=0.97$, c→a $=0.47$); S is explosive ($\rho=1.30$, c→a $=0.47$). $^\dagger$Chains did not converge ($\hat R$ of 2.0 and 3.1); only the direction of these entries is meaningful.

The check motivated the calibration study and the compute work. The panel model recovers a real coupling under M, but it is not immune to false positives under N: lab-specific acceleration not captured by the compute term loads onto the non-negative couplings. Giving the model an unrelated compute series makes the bias worse.

## D.4 Calibration Study

World N sets $B$ to the diagonal of the frontier estimate, with a common accelerating trend (rate parameter 0.06). Worlds M and S shift the diagonal of the frontier estimate so that $\rho=0.97$ and $\rho=1.10$. All worlds have an own-compute effect of 0.3 per $\log_{10}$ unit and lab-specific compute growth. Synthetic capacity is observed where the real index is, with a lab-specific offset (standard deviation 0.3) and noise (standard deviation 0.1). Synthetic training runs are placed at the real records' lab-months with value $k+0.5-\text{Exponential}(0.5)+N(0,0.3^2)$, so they sit near or below the compute frontier. The running-maximum series is built from the synthetic runs exactly as in the real data. Each data set is fitted with two chains of 500 warm-up and 500 retained draws. Fits with $\hat R\ge1.1$ for any entry of $B$ are excluded from Table 3 of the main text. Across converged fits in world N, posterior medians of the coding-to-agentic coefficient range from 0.04 to 0.14.

# Appendix E. Replication

All numbers, tables, and figures are produced by a single script that runs the following steps: downloading the Epoch AI data; fitting the measurement model; building frontier series and running PPML with the bootstrap; the frontier Monte Carlo; the developer panel and two-way fixed-effects PPML; the hierarchical Bayesian models (industry and panel, neutral and diffuse priors); the panel Monte Carlo and Bayesian simulation check; building the lab compute data and fitting the latent-compute model; the calibration study; collecting the platform statistics and estimating the Study 2 regressions; and the figures. The software is Python 3 with NumPy, pandas, SciPy, and Matplotlib, plus JAX and NumPyro for the Bayesian models. The frequentist steps take about two minutes. Each Bayesian fit takes 3–10 minutes on four CPU cores, the Monte Carlo studies about two hours, and the calibration study about two hours on four cores. Collecting the platform statistics takes about 30 minutes. Because the platform reports only the most recent 30 days, the raw platform files collected for this study will be included in the replication package, which will be deposited upon acceptance.

# Appendix F. Study 2 Details

## F.1 Data Collection

OpenRouter's public model pages display, for each listed model, daily usage over the most recent 30 days and the top five applications using the model. We retrieved these statistics, together with the public model catalog (prices, context length, open-weights status, and listing date), for all 361 listed models on December 5, 2026, covering November 5 to December 5, 2026. Requests were spaced out to limit load on the service. Daily records report requests, prompt and completion tokens, and tool calls. Application records report tokens and requests over the window and the application's categories, which are assigned by the platform. Among the top applications of all models, the most common categories are CLI agents, personal agents, role-play, general chat, programming tools, IDE extensions, games, and cloud agents; many applications are uncategorized. We classify CLI agents, personal agents, cloud agents, IDE extensions, and programming tools as agentic applications. Uncategorized applications are counted as non-agentic, which makes the agentic application share conservative.

## F.2 Matching to Capability Estimates

Benchmark records in Study 1 often appear in several reasoning settings (for example, low, high, and maximum effort). We collapse them to base models, taking the highest capability score across settings in each dimension. We match platform listings to base models by normalized name (lowercase, alphanumeric characters only, with trailing date stamps and variant suffixes removed). Free, batch, and other variants of the same listing are dropped as duplicates, and dated and undated aliases that map to the same base model are pooled, summing usage and taking a token-weighted average of the agentic application share. We keep models with at least 1,000 requests in the window. Of the 316 paid models with usage, 140 match a base model, and 78 of these have coding, agentic, and knowledge scores. The blended price is $0.75\times$ the input price plus $0.25\times$ the output price per million tokens.

## F.3 Additional Results

With standard errors clustered by developer (13 clusters), the coding coefficient for adoption is 1.78 (0.39), the coding and agentic coefficients for agentic use intensity are 0.071 (0.037) and 0.080 (0.028), the coding × agentic interaction is 0.036 (0.011), and the agentic coefficient for the agentic application share is 0.194 (0.041). With so few clusters, these standard errors should be read with caution, and the main text reports heteroskedasticity-robust standard errors. Table F1 reports estimates in two subsamples.

**Table F1.** Study 2: Subsample estimates (developer effects and controls included)

| Sample | $N$ | Log tokens: coding | Tool use: coding | Tool use: agentic | Tool use: coding × agentic | App share: agentic |
|---|---:|---:|---:|---:|---:|---:|
| Full sample | 78 | 1.784 (0.431) | 0.071 (0.034) | 0.080 (0.029) | 0.036 (0.015) | 0.194 (0.062) |
| At least two results per capability | 55 | 1.831 (0.508) | 0.051 (0.039) | 0.104 (0.037) | 0.034 (0.021) | 0.262 (0.091) |
| Listed in the last 12 months | 61 | 1.305 (0.373) | 0.034 (0.028) | 0.029 (0.030) | 0.018 (0.015) | 0.078 (0.074) |

*Notes.* Heteroskedasticity-robust standard errors in parentheses. The interaction column is from the specification with the interaction term; other columns are from the main specification. Capabilities are standardized within each sample.
