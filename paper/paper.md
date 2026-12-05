---
title: "Coupled Capability Growth, Compute Bottlenecks, and Surpassing Human Level in Every Dimension: Theory and a First Estimate of the Cross-Capability Coupling Matrix"
author: "[Author name and affiliation]"
date: "Working draft, December 2026"
---

**Abstract.** We study recursive self-improvement of AI as a *vector* of capabilities whose growth rates depend on each other, on compute, and on AI research labour that itself scales with AI capability. The model nests the one-dimensional compute-bottleneck conditions of Whitfill and Wu (2025) and the network growth results of Davidson, Halperin, Houlden and Korinek (2026). We make four theoretical points. (i) With compute fixed, finite-time explosion is governed by the spectral radius of an *effective* coupling matrix $\bar A = A + (\lambda\circ s)\,e_1^\top$, where the rank-one term carries AI research labour into the network only for capability dimensions in which compute and labour are substitutes ($\sigma_i>1$). When the spillover network alone is subcritical, explosion holds if and only if a scalar *AI-labour feedback multiplier* $\Gamma = e_1^\top (I-A)^{-1}(\lambda\circ s)$ exceeds one. (ii) With compute growing at rate $\kappa$, and in particular after a power cap when $\kappa$ equals the growth of chip energy efficiency, capabilities follow growth vector $(I-\bar A)^{-1}\lambda\kappa$. (iii) Surpassing human level in *all* dimensions has an exact necessary and sufficient condition: the absence of a *partial trap*, a subset of dimensions that stays at or below human level however large the other dimensions become. (iv) The model yields an estimating equation, $\ln \dot u_i = c_i + \big((\bar A - I)u\big)_i + \lambda_i\kappa t$, whose explosion criterion is invariant to the unknown, dimension-specific units of benchmark-based capability measures whenever spillovers are non-negative. We take the equation to the Epoch AI Benchmarking Hub (56 benchmarks, 943 models). We fit a dimension-restricted latent capability model with five dimensions (coding, mathematics, knowledge, agentic, visual-spatial), build monthly frontier series for August 2024 to November 2026, and estimate the coupling matrix by constrained Poisson pseudo-maximum likelihood. The point estimate of the dominant eigenvalue of $\bar A$ is 1.24 (90% block-bootstrap interval 0.99–1.30). The clearest spillover runs from coding to agentic capability (0.44; 0.02–0.53). A Monte Carlo study, however, shows that with 28 months of data the estimator cannot distinguish explosive spillovers from a common exogenous acceleration such as compute growth. Separating the two requires roughly five to ten years of frontier data. The present estimates are therefore a demonstration of the method and a power analysis, not evidence of an intelligence explosion.

**국문 초록.** 본 연구는 AI의 재귀적 자기개선을 서로의 성장률에 영향을 주는 능력 *벡터*의 동역학으로 모형화한다. 이 모형에서 각 능력의 성장은 연산량과, AI 능력에 비례해 커지는 AI 연구 노동에 의존한다. 이론 기여는 네 가지다. (i) 연산량이 고정되어 있을 때 유한시간 폭발 여부는 유효 결합 행렬 $\bar A = A + (\lambda\circ s)e_1^\top$의 스펙트럼 반경이 결정한다. 여기서 랭크-1 항은 연산량과 노동이 대체재($\sigma_i>1$)인 차원에서만 AI 연구 노동을 연결망 안으로 끌어들인다. 파급 연결망 자체가 임계 미만이면, 폭발할 필요충분조건은 스칼라 승수 $\Gamma = e_1^\top (I-A)^{-1}(\lambda\circ s)$가 1보다 큰 것이다. (ii) 연산량이 연간 $\kappa$로 늘면, 특히 전력 상한에 닿은 뒤 $\kappa$가 칩 에너지 효율 증가율과 같아지면, 각 능력은 성장률 벡터 $(I-\bar A)^{-1}\lambda\kappa$로 성장한다. (iii) 모든 차원에서 인간 수준을 넘을 필요충분조건은 *부분 함정*이 없는 것이다. 부분 함정이란 다른 차원이 아무리 커져도 인간 수준을 넘지 못하는 차원 부분집합을 말한다. (iv) 모형에서 추정식이 도출되며, 파급 효과가 음이 아니면 이 추정식의 폭발 판정은 벤치마크 측정 단위와 무관하다. Epoch AI 벤치마크 자료(벤치마크 56개, 모델 943개)로 다섯 차원(코딩, 수학, 지식, 에이전트, 시각·공간)의 프런티어 시계열(2024년 8월–2026년 11월)을 구성하고 결합 행렬을 추정했다. $\bar A$의 지배 고윳값 추정치는 1.24(90% 구간 0.99–1.30)이고, 가장 뚜렷한 파급은 코딩에서 에이전트 능력으로 가는 경로(0.44; 0.02–0.53)다. 그러나 몬테카를로 실험 결과, 28개월 자료로는 폭발적 파급과 공통 외생 가속(예: 연산량 증가)을 구분할 수 없고, 둘을 구분하려면 5–10년치 자료가 필요하다. 따라서 이번 추정은 방법론 시연이자 검정력 분석이며, 지능 폭발의 증거가 아니다.

*Disclosure.* The analysis, code and first draft were produced with the assistance of an AI system (Claude). The author is responsible for verifying every derivation, number and citation before submission.

# 1. Introduction

Whether automating AI research produces explosive growth is now usually studied with one-dimensional models of "software" or "algorithmic efficiency". Examples are the semi-endogenous returns-to-research models of Erdil, Besiroglu and Ho (2024), Davidson and Houlden (2025) and Whitfill and Wu (2025), and the compute-centric framework of Davidson (2023). Davidson (2023) notes explicitly that a one-dimensional model ignores comparative advantage across tasks. Two questions follow that a scalar model cannot pose:

1. AI capabilities improve at different speeds: coding, mathematics, agentic computer use and visual-spatial reasoning do not move together. Is an explosion in AI research ability enough to drag every other capability past human level, or can one slow dimension block "human level in everything"?
2. Compute is an input to research experiments and the substrate on which AI researchers run. How do compute bottlenecks (Whitfill and Wu, 2025) interact with spillovers across capabilities?

Davidson, Halperin, Houlden and Korinek (2026, henceforth DHHK) give the closest existing answer. They study a network of idea-production equations with exogenous research effort. They show that the spectral radius of a normalised spillover matrix separates balanced growth from finite-time explosion, and they analyse CES bottlenecks across sectors. Aghion, Jones and Jones (2019) give the two-equation ancestor of that condition and the Baumol logic of growth being limited by "what is essential but hard to improve".

This paper makes three contributions relative to that literature.

**Theory.** We make AI research labour endogenous: labour equals AI research ability times inference compute. Each capability dimension combines compute and labour through its own CES aggregate with elasticity $\sigma_i$. The resulting explosion criterion (Theorem 1) is the spectral radius of $\bar A = A + (\lambda\circ s)e_1^\top$. Here $A$ is the spillover/diminishing-returns matrix and $s_i\in\{0,1-\gamma_i,1\}$ records whether dimension $i$ treats compute and labour as complements, Cobb–Douglas, or substitutes. For $d=1$ this is exactly the Whitfill–Wu condition. For exogenous labour it reduces to the DHHK condition. Proposition 2 turns the rank-one structure into a scalar test, $\Gamma = e_1^\top(I-A)^{-1}(\lambda\circ s) > 1$. Theorem 3 adds growing compute and a power cap: once power is capped, the long-run growth vector is $(I-\bar A)^{-1}\lambda g_\eta$, with $g_\eta$ the growth rate of chip energy efficiency. Theorem 4 characterises exactly when every dimension surpasses a human threshold. It rules out *partial traps*, sets of dimensions that stay at or below human level even if all other capabilities become arbitrarily large. As far as we can tell this human-threshold and partial-trap characterisation is new; DHHK and Aghion et al. treat bottlenecks qualitatively or through CES output aggregation.

**Measurement and identification.** Proposition 5 derives an estimating equation, linear in log growth rates, from the model. It shows that the sign of the dominant eigenvalue of $\bar A - I$, which is the explosion criterion, is invariant to the arbitrary, dimension-specific units of latent capability scales. The condition is that spillovers are non-negative, i.e. $\bar A - I$ is a Metzler matrix. This lets us use benchmark-based latent capabilities, whose units are not orders of magnitude of anything, to test a criterion stated in orders of magnitude.

**Empirics.** To our knowledge we give the first estimate of a *dynamic* cross-capability coupling matrix from benchmark data. Existing work on the structure of language-model capabilities is cross-sectional: principal components (Ruan, Maddison and Hashimoto, 2024), factor analysis (Burnell et al., 2023), unidimensional item-response models such as the Epoch Capabilities Index (Ho et al., 2025), or multidimensional item-response models with per-axis trend extrapolation. We also show, by simulation, that current data are too short to identify the explosion criterion. That negative result is as important as the point estimates.

# 2. Related literature

*Growth theory with AI.* Aghion, Jones and Jones (2019) analyse automation in task-based growth models. They show that Baumol effects can prevent singularities unless all essential tasks are automated, and give a two-equation condition for a Type II singularity (corrected proof in Jones, 2026). Trammell and Korinek (2023) survey growth under transformative AI. Erdil and Besiroglu (2023) review arguments for and against explosive growth. Liu and Ma (2021) show that the spectral radius of an innovation-network matrix separates endogenous from semi-endogenous growth. DHHK (2026) extend this to finite-time explosion in innovation networks with automated research. Our Theorem 1(i) and Theorem 3 are close relatives of DHHK's Proposition 1: our $\bar A$ is their spillover matrix augmented by an endogenous labour channel, and their Jacobi normalisation $F_{ij}=p_{ij}/b_i$ has spectral radius below one exactly when ours does (Remark 1).

*Compute bottlenecks.* Whitfill and Wu (2025) prove the one-dimensional conditions: explosion requires $\phi>1$ if $\sigma<1$, $\phi+(1-\gamma)\lambda>1$ if $\sigma=1$, and $\phi+\lambda>1$ if $\sigma>1$. They estimate $\sigma$ from four AI labs. Their estimate is 2.58 in a baseline specification and about 0 when frontier experiments are controlled for. Davidson (2025) argues that economy-wide CES estimates transfer poorly to AI research.

*Takeoff models.* Davidson (2023), Davidson and Houlden (2025) and the AI Futures Project model a single software state or a sequence of milestones (coding automation, then research taste). They do not model a coupled capability vector.

*Structure of capabilities.* Ruan et al. (2024) find that three principal components explain about 97% of benchmark variance across 77 base models. Burnell et al. (2023) find three factors. Ho et al. (2025) build a unidimensional item-response index across 38 benchmarks. METR (2025) compares time-horizon growth across nine domains and finds similar doubling times but large level differences. None estimates how the *level* of one capability affects the *growth* of another.

# 3. Model

Capabilities are $x(t)\in\mathbb R^d_{>0}$ with logs $u=\ln x$. Dimension 1 is AI research ability, the capability that lets AI systems do the research that improves AI. Compute is $K(t)$. AI research labour is
$$L(t) = x_1(t)\,K(t),$$
AI research ability times the compute on which AI researchers run (cf. Whitfill and Wu's $A\cdot K_{\inf}/c$, with human labour dropped as negligible after automation). Each dimension evolves as
$$\dot x_i = \theta_i\, x_i^{\phi_i}\prod_{j\neq i} x_j^{a_{ij}}\; F_i(K,L)^{\lambda_i},\qquad
F_i(K,L)=\big(\gamma_i K^{\rho_i}+(1-\gamma_i)L^{\rho_i}\big)^{1/\rho_i},\quad \rho_i=\tfrac{\sigma_i-1}{\sigma_i}, \tag{1}$$
with the Cobb–Douglas limit $F_i=K^{\gamma_i}L^{1-\gamma_i}$ at $\sigma_i=1$. Collect $A=(a_{ij})$ with $a_{ii}=\phi_i$. Throughout we assume $A\ge 0$ entrywise: spillovers are non-negative and own-returns $\phi_i\in[0,1)$ are typical. We also assume $\theta_i>0$, $\lambda_i\in(0,1]$, $\gamma_i\in(0,1)$.

Define the CES regime indicator
$$s_i=\begin{cases}0 & \sigma_i<1 \text{ (complements)}\\ 1-\gamma_i & \sigma_i=1\\ 1 & \sigma_i>1 \text{ (substitutes)}\end{cases}$$
and the effective coupling matrix
$$\bar A = A + (\lambda\circ s)\,e_1^\top, \tag{2}$$
which adds $s_i\lambda_i$ to column 1, the channel through which AI research ability supplies research labour to dimension $i$.

# 4. Theory

**Lemma 1 (CES regimes).** Fix $K>0$ and $L_0>0$. There are constants $0<m\le M<\infty$ such that for all $L\ge L_0$:
(a) if $\sigma<1$, then $m\le F(K,L)\le M$;
(b) if $\sigma=1$, then $F(K,L)=K^\gamma L^{1-\gamma}$;
(c) if $\sigma>1$, then $mL\le F(K,L)\le ML$.
Moreover $F(K,x_1K)=K\,F(1,x_1)$ by homogeneity of degree one.

*Proof.* (a) With $\rho<0$, $\gamma K^\rho+(1-\gamma)L^\rho>\gamma K^\rho$, and raising to $1/\rho<0$ reverses the inequality, so $F<\gamma^{1/\rho}K=:M$. Monotonicity in $L$ gives $F\ge F(K,L_0)=:m>0$. (c) With $\rho>0$, $F\ge (1-\gamma)^{1/\rho}L$. For $L\ge L_0$, $K^\rho\le (K/L_0)^\rho L^\rho$, so $F\le (\gamma (K/L_0)^\rho+1-\gamma)^{1/\rho}L$. (b) and homogeneity are immediate. $\square$

Because every $\dot x_i>0$, $x_1$ is non-decreasing, so Lemma 1 applies along solutions with $L_0=x_1(0)K$. Substituting into (1), there are bounded positive functions $\psi_i(t)\in[m_i,M_i]$ such that
$$\dot u_i=\theta_i\,\psi_i(t)\,K^{\lambda_i}\exp\!\Big(\big((\bar A-I)u\big)_i\Big). \tag{3}$$
The CES aggregate thus enters the exponent matrix only through $s_i$. Complementary dimensions get no feedback from AI labour (their research input is capped by compute), and substitutable dimensions get the full exponent $\lambda_i$.

## 4.1 Fixed compute: explosion

**Theorem 1.** Let $K$ be constant and $\bar A\ge0$ irreducible, and choose units so that $x(0)\ge \mathbf 1$.
(i) If $\rho(\bar A)>1$, the weighted geometric mean $\prod_i x_i^{w_i}$, with $w$ the left Perron vector of $\bar A$, diverges in finite time, at or before $t^*=e^{-(\rho-1)w\cdot u(0)}/\big(c(\rho-1)\big)$ with $c=\min_i\theta_i m_iK^{\lambda_i}$.
(ii) If $\rho(\bar A)<1$, the solution exists for all $t\ge0$ and every $x_i(t)$ is bounded by a polynomial in $t$.

*Proof.* (i) Normalise $w>0$ with $\sum_i w_i=1$ and $w^\top\bar A=\rho w^\top$, and set $v=w\cdot u$. By (3) and Jensen's inequality for the convex exponential,
$$\dot v=\sum_i w_i\theta_i\psi_iK^{\lambda_i}e^{((\bar A-I)u)_i}\ \ge\ c\,\exp\Big(\sum_i w_i((\bar A-I)u)_i\Big)=c\,e^{(\rho-1)v}.$$
Comparison with $\dot y=c\,e^{(\rho-1)y}$, $y(0)=v(0)$, gives divergence of $v$ no later than $t^*$.
(ii) Let $r>0$ be the right Perron vector, $\bar Ar=\rho r$, and $\mu(t)=\max_i u_i(t)/r_i\ge0$. At an index $i$ attaining the maximum, $u\le\mu r$ and $\bar A\ge0$ give $((\bar A-I)u)_i\le \mu\rho r_i-\mu r_i=-(1-\rho)\mu r_i$. Hence the upper Dini derivative satisfies $D^+\mu\le C e^{-k\mu}$ with $C=\max_i\theta_iM_iK^{\lambda_i}/r_i$ and $k=(1-\rho)\min_i r_i>0$. Integrating, $e^{k\mu(t)}\le e^{k\mu(0)}+kCt$, so $u_i\le r_i\mu=O(\ln t)$ and $x_i=O(t^{r_i/k})$. $\square$

With irreducibility, DHHK (2026, Proposition 1) show that every component diverges at the same finite time, and that the boundary case $\rho=1$ is bounded by double-exponential growth. Our proof of (i) is shorter but delivers divergence of the weighted mean only.

**Corollary 1 (Whitfill–Wu as the case $d=1$).** For $d=1$, $\bar A=\phi+s\lambda$. Explosion therefore requires $\phi>1$ if $\sigma<1$, $\phi+(1-\gamma)\lambda>1$ if $\sigma=1$, and $\phi+\lambda>1$ if $\sigma>1$, which are the conditions of Whitfill and Wu (2025).

**Proposition 2 (AI-labour feedback multiplier).** Suppose $A\ge0$ with $\rho(A)<1$, let $b=\lambda\circ s\ge0$, and suppose $\bar A$ is irreducible. Define $\Gamma=e_1^\top(I-A)^{-1}b$. Then $\rho(\bar A)<1$ if $\Gamma<1$, and $\rho(\bar A)>1$ if $\Gamma>1$.

*Proof.* By the matrix determinant lemma, $\det(I-A-\tau be_1^\top)=\det(I-A)\,(1-\tau\Gamma)$, and $\det(I-A)>0$ because $I-A$ is a nonsingular M-matrix. The map $\tau\mapsto\rho(A+\tau be_1^\top)$ is continuous and non-decreasing on $[0,1]$, and starts below one. Since $\rho$ of a non-negative matrix is an eigenvalue, $\rho$ can reach one only where the determinant vanishes, i.e. at $\tau=1/\Gamma$. If $\Gamma<1$ this point lies outside $[0,1]$, so $\rho(\bar A)<1$. If $\Gamma>1$, then $\rho=1$ at $\tau=1/\Gamma<1$, and strict monotonicity for irreducible matrices gives $\rho(\bar A)>1$. $\square$

$\Gamma$ has a direct reading. $(I-A)^{-1}b$ is the long-run response of every capability to a unit increase in AI research labour, propagated through the spillover network. Its first component is the resulting feedback on AI research ability itself. Explosion with fixed hardware occurs when that loop gain exceeds one. Complementary dimensions ($s_i=0$) contribute to $\Gamma$ only indirectly, as conduits through $A$.

*Remark 1 (relation to DHHK).* With exogenous labour ($b=0$), DHHK's normalised matrix is $F=D^{-1}(A-\operatorname{diag}A)$ with $D=\operatorname{diag}(1-\phi_i)$. For $\phi_i<1$ the regular splitting $I-A=D-(A-\operatorname{diag}A)$ gives $\rho(A)<1\iff\rho(F)<1$ (regular-splitting theorem; Varga, 2000). The criteria therefore coincide.

## 4.2 Growing compute and the power cap

**Theorem 3.** Let $K(t)=K_0e^{\kappa t}$. If $\rho(\bar A)<1$, system (3) admits a balanced growth path along which
$$\dot u = g = (I-\bar A)^{-1}\lambda\,\kappa \ \ (\ge 0). \tag{4}$$
If compute is the product of power and energy efficiency, $K=P\eta$, and power is bounded, $P\le P_{\max}$, then the long-run compute growth rate is at most $g_\eta$. The long-run capability growth vector is then at most $(I-\bar A)^{-1}\lambda g_\eta$.

*Proof (sketch).* Along a balanced growth path the exponent in (3), $((\bar A-I)u)_i+\lambda_i\kappa t$, must be constant. That holds for $u=u_0+gt$ exactly when $(\bar A-I)g+\lambda\kappa=0$, which is (4); $(I-\bar A)^{-1}=\sum_k\bar A^k\ge0$ when $\rho(\bar A)<1$. For the cap, $\ln K(t)\le\ln P_{\max}+\ln\eta(t)$, so $\limsup_t t^{-1}\ln K(t)\le g_\eta$. Monotonicity of (3) in $\kappa$ and the comparison principle carry the bound to $u$. $\square$

Convergence of every solution to the path follows as in DHHK (2026, Prop. 1). For $d=1$ and $\sigma<1$, (4) is the familiar $\lambda\kappa/(1-\phi)$. The theorem formalises a practical point: building more data centres raises $P$, but once $P$ is capped, *only chip design* (through $g_\eta$) and the network multiplier $(I-\bar A)^{-1}$ set the long-run pace.

## 4.3 Surpassing human level in every dimension

Let $h\in\mathbb R^d$ be human level and work with a generation map $x_{n+1}=\mathcal F(x_n)$. The flow map of (1) over a fixed interval is one example; discrete self-improvement cycles are another. Assume $\mathcal F$ is continuous and monotone (componentwise order-preserving), and that $\mathcal F(x_0)\ge x_0$.

**Definition.** A *partial trap* is a non-empty index set $J$ and a vector $c_J\ge x_{0,J}$ with $c_i\le h_i$ for some $i\in J$, such that $\mathcal F_J(c_J,y_{-J})\le c_J$ for **every** $y_{-J}$.

**Theorem 4.** The sequence $x_n$ satisfies $x_n>h$ (all dimensions strictly above human level) for some finite $n$ if and only if no partial trap exists. If moreover $\mathcal F_i(x)-x_i\ge\delta>0$ for all $i$ and all $x\in[x_0,h]$, then $n\le\max_i\lceil(h_i-x_{0,i})/\delta\rceil$.

*Proof.* (Trap $\Rightarrow$ never.) If $x_{n,J}\le c_J$, then $x_{n+1,J}=\mathcal F_J(x_{n,J},x_{n,-J})\le\mathcal F_J(c_J,x_{n,-J})\le c_J$, so by induction $x_{n,i}\le c_i\le h_i$ for all $n$.
(Never $\Rightarrow$ trap.) By monotonicity and $\mathcal F(x_0)\ge x_0$, $x_n$ is non-decreasing and has a limit $x_\infty\in(0,\infty]^d$. Let $J$ be the set of coordinates with finite limit and $c_J=x_{\infty,J}$. If $x_n>h$ never holds, some coordinate satisfies $x_{\infty,i}\le h_i$ and belongs to $J$. Fix any $y_{-J}$. Since $x_{n,-J}\to\infty$, eventually $x_{n,-J}\ge y_{-J}$, and then $\mathcal F_J(x_{n,J},y_{-J})\le\mathcal F_J(x_n)=x_{n+1,J}\le c_J$. Letting $n\to\infty$ and using continuity gives $\mathcal F_J(c_J,y_{-J})\le c_J$.
(Finite time.) If no trap exists, every coordinate's limit exceeds $h_i$, so each crosses at a finite $n_i$; take $\max_i n_i$. The bound follows by applying the scalar argument to $\min(x_n,h)$ coordinatewise. $\square$

The theorem replaces the scalar notion of a fixed point with a *bottleneck that survives infinite capability elsewhere*. An explosion in AI research ability guarantees human-level performance everywhere only if no dimension (for example physical manipulation limited by real-world experimentation) is capped below $h$ independently of the others. On the balanced growth path of Theorem 3 the time to dominate every dimension is asymptotically $\max_i (h_i-u_i(0))/g_i$. This is a "slowest-dimension" rule, which also explains why the first dimension to pass human level carries little information about the last.

## 4.4 From the model to data

**Proposition 5 (estimating equation and unit invariance).** (a) Taking logs of (3),
$$\ln\dot u_i(t)=c_i+\big((\bar A-I)u(t)\big)_i+\lambda_i\kappa\,t+\varepsilon_i(t),\tag{5}$$
with $\varepsilon_i=\ln(\psi_i/\bar\psi_i)$ bounded. When $\sigma_i<1$, or once $x_1$ is large, $\psi_i$ is asymptotically constant.
(b) Suppose capabilities are observed only up to dimension-specific affine transformations, $\vartheta_j=(u_j-o_j)/\varsigma_j$ with unknown $\varsigma_j>0$. Then (5) holds in $\vartheta$ with slope matrix $B_\vartheta=(\bar A-I)\,S$, $S=\operatorname{diag}(\varsigma)$, and offsets absorbed into intercepts. If $B=\bar A-I$ is Metzler (non-negative off-diagonal), then $B$ and $BS$ have spectral abscissae of the same sign. Hence the explosion criterion $\rho(\bar A)\gtrless1$ is identified from data on latent scales of arbitrary units.

*Proof.* (a) is immediate. For (b), a Metzler matrix $B$ is Hurwitz iff there is $v>0$ with $Bv<0$ (Berman and Plemmons, 1994). If $Bv<0$, then $(BS)(S^{-1}v)=Bv<0$ with $S^{-1}v>0$, so $BS$ is Hurwitz, and the converse is symmetric. For a Metzler matrix with all diagonal entries above $-1$, $\bar A=I+B\ge0$ and $\rho(\bar A)=1+\alpha(B)$, where $\alpha$ is the spectral abscissa. $\square$

Proposition 5 has two practical implications. First, the intercept-plus-trend structure of (5) is part of the theory: the term $\lambda_i\kappa t$ is the compute channel. Omitting it attributes common compute-driven acceleration to spillovers. Section 8 shows how severe this confound is. Second, imposing $B_{ij}\ge0$ for $i\ne j$ is not only a prior: it is what makes the eigenvalue sign meaningful on benchmark scales.

# 5. Data and measurement

We use the Epoch AI Benchmarking Hub (retrieved December 2026, CC BY 4.0). We keep the 56 benchmarks whose content we could assign to one of five dimensions and drop three of unclear content. The dimensions are: **coding** (13 benchmarks, e.g. SWE-bench Verified, Terminal-Bench, Cybench, METR time horizons); **mathematics** (9; GSM8K, MATH level 5, OTIS mock AIME, FrontierMath variants, ProofBench); **knowledge** (18; GPQA Diamond, MMLU, SimpleQA, BBH and others); **agentic** (10; OSWorld, The Agent Company, APEX-Agents, Remote Labor Index, GDPval); and **visual-spatial** (6; VPCT, GeoBench, CadEval, Furniture Assembly, ARC-AGI 1–2). For each model and benchmark we take the best reported setting. We normalise scores by the random baseline and ceiling in Epoch's metadata, clip to $[0.01,0.99]$, and take logits. The result is 4,330 model–benchmark observations on 943 models.

**Latent capabilities.** We fit a dimension-restricted two-parameter model,
$$\operatorname{logit}p_{mb}=a_b\,\vartheta_{m,d(b)}+c_b+e_{mb},$$
by alternating least squares, with a ridge penalty on $\vartheta$ and each dimension standardised over the models observed in it. The fit has a logit RMSE of 0.36 and $R^2=0.965$. This is the multidimensional analogue of the unidimensional index of Ho et al. (2025), with the factor structure fixed by benchmark content instead of estimated.

**Frontier series.** For each dimension and month we take the maximum $\vartheta$ among models released by that month that have at least two benchmark results in the dimension. All five series exist from August 2024 to November 2026, giving 28 monthly observations (Figure 1).

![Frontier latent capability by dimension.](figs/fig1_frontier.png)

# 6. Estimation

Equation (5) is estimated on the monthly grid with a three-month forward difference:
$$\mathbb E\big[\vartheta_i(t+3)-\vartheta_i(t)\,\big|\,\vartheta(t)\big]=\exp\Big(c_i+\sum_j B_{ij}\vartheta_j(t)+\tau_i t\Big).$$
Running-maximum frontiers produce many zero increments. Poisson pseudo-maximum likelihood (PPML) handles these consistently, needing only the conditional mean to be correct. We estimate each equation by PPML with an $L_2$ penalty (weight 1) on slopes and the Metzler constraint $B_{ij}\ge0$ for $i\ne j$ (Proposition 5b). Uncertainty comes from a moving-block bootstrap (block length 6 months, 1,000 replications). With 25 usable observations per equation and seven parameters, the penalty and the constraint are both essential. We report how much each matters.

# 7. Results

Figure 2 reports $\hat B$. All own-level coefficients are negative (diminishing returns within a dimension; $\hat B_{ii}$ from $-0.07$ to $-0.37$). The off-diagonal pattern is economically sensible. The largest and most precisely estimated spillover is from **coding to agentic** capability ($0.44$; 90% interval $0.02$–$0.53$). Agentic growth also loads on mathematics ($0.16$; $0.05$–$0.36$) and visual-spatial capability ($0.20$; $0.11$–$0.48$). Coding growth loads on mathematics, knowledge and agentic levels. The estimated time trends are positive for four of five dimensions, and largest for coding and agentic ($0.20$ per year).

![Estimated coupling matrix.](figs/fig2_B.png)

The dominant eigenvalue of $\hat{\bar A}=I+\hat B$ is **1.24** (90% interval 0.99–1.30). It exceeds one in 92% of bootstrap replications. Table 1 shows that this is robust to the compute regressor but sensitive to the specification. Dropping the trend raises it to 1.30. Dropping the Metzler constraint lowers it to 1.19, and the share of replications above one falls to 63%. One-month differences give values between 0.97 and 1.11.

**Table 1.** Dominant eigenvalue of $\hat{\bar A}$ under alternative specifications.

| Specification | $\rho(\hat{\bar A})$ | 90% interval | share > 1 |
|---|---:|---:|---:|
| Baseline (Metzler, trend, $h=3$, ridge 1) | 1.24 | 0.99–1.30 | 0.92 |
| No trend | 1.30 | 1.00–1.38 | 0.94 |
| Unconstrained (no Metzler) | 1.19 | 0.92–1.24 | 0.63 |
| + log frontier training compute | 1.23 | — | — |
| $h=1$, ridge 0.3 / 1 / 3 | 0.97 / 1.07 / 1.11 | — | — |
| $h=6$, ridge 0.3 / 1 / 3 | 1.12 / 1.17 / 1.19 | — | — |

Read at face value, these numbers say the capability network was supercritical over 2024–2026, with coding as the hub. Section 8 shows that this reading is not warranted.

# 8. Identification: what 28 months can and cannot tell us

We simulate the continuous-time system (3), generate noisy model releases around the true path, rebuild running-maximum frontiers, and apply the estimator. Each month brings Poisson(12) releases. Each release lags the true path by an exponential (mean 0.5) and carries Gaussian noise (s.d. 0.25), and is observed in each dimension with probability 0.5. There are three data-generating processes. In **S** the truth is the no-trend point estimate, explosive with $\rho=1.30$. In **M** spillovers are the same but the diagonal is shifted so that $\rho=0.97$ (stable). In **N** there are *no spillovers*; only own effects operate, plus a common exogenous acceleration standing in for compute growth.

![Monte Carlo identification study.](figs/fig3_power.png)

Figure 3 gives the central result. With the current sample length (28 months), the estimator reports an eigenvalue above one in 100% of S samples and in **97% of N samples**: it cannot tell explosive spillovers from a common trend. It does reject the stable-spillover world M most of the time (23% false positives). The coding→agentic coefficient exceeds 0.05 in 68% of N samples although its true value is zero. Identification improves quickly with length. At 60 months the false-positive rate for the eigenvalue under N falls to 13%, and at 120 months it falls to 0%. At 120 months the coding→agentic false-positive rate is 1% while detection under M is 100%. (Explosive paths under S hit the simulator's numerical cap beyond 28 months and are not reported.)

The empirical eigenvalue of 1.24 is therefore what one would expect *either* from a supercritical capability network *or* from five dimensions that do not interact but share an accelerating input. The data are informative against a stable network with sizeable spillovers, and little else. The positive coding→agentic coefficient is suggestive, but its false-positive rate at this sample length is too high to treat it as evidence.

# 9. Discussion and limitations

*What the theory says about policy-relevant claims.* (1) "Hardware is the binding constraint" corresponds to $s_i=0$ for the dimensions that matter and $\Gamma<1$. It is a statement about the network, not about any single elasticity. A single dimension with $\sigma_i>1$ and a strong path back to AI research ability can make $\Gamma>1$. (2) Data centres and chip design play different roles: until power binds, $\kappa$ can exceed $g_\eta$; afterwards, Theorem 3 makes $g_\eta$ and $(I-\bar A)^{-1}$ the only levers. (3) Human-level performance in all dimensions is a partial-trap question. Explosive growth in the coding/research block is neither necessary nor sufficient for it.

*Measurement.* Latent units are standard deviations of cross-model spread. Proposition 5(b) protects only the *sign* of the explosion criterion. Magnitudes, including the time to human level, require anchoring the scales to orders of magnitude of effective compute, which we do not attempt. The assignment of benchmarks to dimensions is a modelling choice. Benchmark saturation and selection (benchmarks are created where models are about to improve) bias frontier growth in ways our model does not capture.

*Estimation.* Twenty-five observations per equation are few. The Metzler constraint and ridge penalty shape the estimates, and the bootstrap understates uncertainty from the latent-measurement step. A Bayesian joint model of measurement and dynamics, using all model releases rather than the frontier, with lab-level panels and shared hyperpriors on $B$, is the natural next step.

*Identification.* The decisive problem is the confound between spillovers and common inputs. Two strategies could help before ten years of data accumulate. One is exploiting cross-lab variation in compute (lab-level $K$ in place of a common trend). The other is natural experiments in which one capability jumps for idiosyncratic reasons, such as a domain-specific dataset or tool release, followed by tracking of the others.

# 10. Conclusion

A vector view of recursive self-improvement changes the questions one can ask. Explosion depends on a network quantity, the spectral radius of $\bar A$ or equivalently the AI-labour loop gain $\Gamma$. Compute bottlenecks act dimension by dimension through the CES regime. Hardware enters the long run through chip energy efficiency once power is capped. Human-level performance everywhere is governed by partial traps, not by the fastest dimension. The theory delivers an estimating equation with a unit-free explosion test. Applied to current benchmark data it gives a supercritical point estimate centred on a coding-to-agentic spillover. Our own simulations show this estimate is not yet distinguishable from common compute-driven acceleration. With five to ten years of frontier data, or lab-level compute variation, the same equation should be able to settle the question.

# References

- Aghion, P., Jones, B. F. and Jones, C. I. (2019). Artificial intelligence and economic growth. In A. Agrawal, J. Gans and A. Goldfarb (eds.), *The Economics of Artificial Intelligence: An Agenda*. University of Chicago Press. (NBER WP 23928.)
- Berman, A. and Plemmons, R. J. (1994). *Nonnegative Matrices in the Mathematical Sciences*. SIAM.
- Burnell, R., Hao, H., Conway, A. R. A. and Hernández-Orallo, J. (2023). Revealing the structure of language model capabilities. arXiv:2306.10062.
- Davidson, T. (2023). What a compute-centric framework says about takeoff speeds. Open Philanthropy report.
- Davidson, T. (2025). Will compute bottlenecks prevent a software intelligence explosion? Forethought.
- Davidson, T. and Houlden, T. (2025). How quick and big would a software intelligence explosion be? Forethought.
- Davidson, T., Halperin, B., Houlden, T. and Korinek, A. (2026). When does automating AI research produce explosive growth? Feedback loops in innovation networks. NBER WP 35155.
- Epoch AI (2026). Capabilities & benchmarking (Benchmarking Hub data). https://epoch.ai/benchmarks.
- Erdil, E., Besiroglu, T. and Ho, A. (2024). Do the returns to software R&D point towards a singularity? Epoch AI.
- Erdil, E. and Besiroglu, T. (2023). Explosive growth from AI automation: A review of the arguments. arXiv:2309.11690.
- Ho et al. (2025). A Rosetta Stone for AI benchmarks. arXiv:2512.00193.
- Jones, C. I. (1995). R&D-based models of economic growth. *Journal of Political Economy* 103(4).
- Jones, C. I. (2026). A.I., automation, and explosive growth: A condition for finite-time blow-up. Research note, Stanford.
- Liu, E. and Ma, S. (2021). Innovation networks and R&D allocation. NBER WP 29607.
- METR (2025). How does time horizon vary across domains? metr.org blog, 14 July 2025.
- Ruan, Y., Maddison, C. J. and Hashimoto, T. (2024). Observational scaling laws and the predictability of language model performance. NeurIPS 2024; arXiv:2405.10938.
- Trammell, P. and Korinek, A. (2023). Economic growth under transformative AI. NBER WP 31815.
- Varga, R. S. (2000). *Matrix Iterative Analysis*, 2nd ed. Springer.
- Whitfill, P. and Wu, C. (2025). Will compute bottlenecks prevent an intelligence explosion? arXiv:2507.23181.

# Appendix: replication

All numbers and figures are produced by `code/run_all.sh`:

1. `fetch_data.sh` downloads the Epoch data.
2. `latent.py` fits the measurement model.
3. `estimate.py` builds the frontier series and runs the PPML and bootstrap.
4. `synth.py` runs the Monte Carlo study.
5. `figs.py` draws the figures.

Intermediate outputs are in `data/`: `latent_capability.csv`, `frontier_monthly.csv`, `estimates.json` and `synthetic.json`. The software is Python 3 with NumPy, pandas, SciPy and Matplotlib. Runtime is under one minute.
