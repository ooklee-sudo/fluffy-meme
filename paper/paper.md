---
title: "Coupled Capability Growth, Compute Bottlenecks, and Surpassing Human Level in Every Dimension: Theory and a First Estimate of the Cross-Capability Coupling Matrix"
author: "[Author name and affiliation]"
date: "Working draft, December 2026"
---

**Abstract.** We study recursive self-improvement of AI as a *vector* of capabilities whose growth rates depend on each other, on compute, and on AI research labour that itself scales with AI capability. The model nests the one-dimensional compute-bottleneck conditions of Whitfill and Wu (2025) and the network growth results of Davidson, Halperin, Houlden and Korinek (2026). We make four theoretical points. (i) With compute fixed, finite-time explosion is governed by the spectral radius of an *effective* coupling matrix $\bar A = A + (\lambda\circ s)\,e_1^\top$, where the rank-one term carries AI research labour into the network only for capability dimensions in which compute and labour are substitutes ($\sigma_i>1$). When the spillover network alone is subcritical, explosion holds if and only if a scalar *AI-labour feedback multiplier* $\Gamma = e_1^\top (I-A)^{-1}(\lambda\circ s)$ exceeds one. (ii) With compute growing at rate $\kappa$, and in particular after a power cap when $\kappa$ equals the growth of chip energy efficiency, capabilities follow growth vector $(I-\bar A)^{-1}\lambda\kappa$. (iii) Surpassing human level in *all* dimensions has an exact necessary and sufficient condition: the absence of a *partial trap*, a subset of dimensions that stays at or below human level however large the other dimensions become. (iv) The model yields an estimating equation, $\ln \dot u_i = c_i + \big((\bar A - I)u\big)_i + \lambda_i\kappa t$, whose explosion criterion is invariant to the unknown, dimension-specific units of benchmark-based capability measures whenever spillovers are non-negative. We take the equation to the Epoch AI Benchmarking Hub (56 benchmarks, 943 models). We fit a dimension-restricted latent capability model with five dimensions (coding, mathematics, knowledge, agentic, visual-spatial), build monthly frontier series for August 2024 to November 2026, and estimate the coupling matrix by constrained Poisson pseudo-maximum likelihood. The point estimate of the dominant eigenvalue of $\bar A$ is 1.24 (90% block-bootstrap interval 0.99–1.30). The clearest spillover runs from coding to agentic capability (0.44; 0.02–0.53). A Monte Carlo study, however, shows that with 28 months of data the estimator cannot distinguish explosive spillovers from a common exogenous acceleration such as compute growth. Separating the two from frontier series alone requires roughly five to ten years of data. We then implement two remedies. First, a hierarchical Bayesian state-space model estimates measurement and dynamics jointly from all 3,824 observations. We show that an entry-wise diffuse prior on the coupling matrix puts 99.99% of its mass on explosion, and we use an eigenvalue-neutral prior instead. With it, the posterior probability that the dominant eigenvalue exceeds one is 0.83 at the industry level (prior 0.48). Second, a ten-lab panel with month effects absorbs any common trend and identifies the own-model feedback loop from cross-lab differences. In this panel the posterior for the explosion criterion stays at the prior (0.45). A positive coding→agentic coupling remains (0.51; 0.10–0.97). We then improve lab compute data by combining a satellite-based data-centre capacity index with training-run records in a latent-compute model, and calibrate the panel model on 32 synthetic economies with the real data's gaps. The calibrated coupling test has a false-positive rate near zero and power near one, and the real data pass it (coding→agentic 0.50; $P(>0.05)=0.99$). The explosion criterion is biased upward in every simulated world, so the real-data value, $P(\rho>1)=0.24$, weighs against an explosive own-model loop. The estimates are a demonstration of the method and an account of what current data can and cannot identify, not evidence of an intelligence explosion.

**국문 초록.** 본 연구는 AI의 재귀적 자기개선을 서로의 성장률에 영향을 주는 능력 *벡터*의 동역학으로 모형화한다. 이 모형에서 각 능력의 성장은 연산량과, AI 능력에 비례해 커지는 AI 연구 노동에 의존한다. 이론 기여는 네 가지다. (i) 연산량이 고정되어 있을 때 유한시간 폭발 여부는 유효 결합 행렬 $\bar A = A + (\lambda\circ s)e_1^\top$의 스펙트럼 반경이 결정한다. 여기서 랭크-1 항은 연산량과 노동이 대체재($\sigma_i>1$)인 차원에서만 AI 연구 노동을 연결망 안으로 끌어들인다. 파급 연결망 자체가 임계 미만이면, 폭발할 필요충분조건은 스칼라 승수 $\Gamma = e_1^\top (I-A)^{-1}(\lambda\circ s)$가 1보다 큰 것이다. (ii) 연산량이 연간 $\kappa$로 늘면, 특히 전력 상한에 닿은 뒤 $\kappa$가 칩 에너지 효율 증가율과 같아지면, 각 능력은 성장률 벡터 $(I-\bar A)^{-1}\lambda\kappa$로 성장한다. (iii) 모든 차원에서 인간 수준을 넘을 필요충분조건은 *부분 함정*이 없는 것이다. 부분 함정이란 다른 차원이 아무리 커져도 인간 수준을 넘지 못하는 차원 부분집합을 말한다. (iv) 모형에서 추정식이 도출되며, 파급 효과가 음이 아니면 이 추정식의 폭발 판정은 벤치마크 측정 단위와 무관하다. Epoch AI 벤치마크 자료(벤치마크 56개, 모델 943개)로 다섯 차원(코딩, 수학, 지식, 에이전트, 시각·공간)의 프런티어 시계열(2024년 8월–2026년 11월)을 구성하고 결합 행렬을 추정했다. $\bar A$의 지배 고윳값 추정치는 1.24(90% 구간 0.99–1.30)이고, 가장 뚜렷한 파급은 코딩에서 에이전트 능력으로 가는 경로(0.44; 0.02–0.53)다. 그러나 몬테카를로 실험 결과, 28개월 자료로는 폭발적 파급과 공통 외생 가속(예: 연산량 증가)을 구분할 수 없고, 프런티어 시계열만으로 둘을 구분하려면 5–10년치 자료가 필요하다. 이를 보완하기 위해 두 가지 방법을 적용했다. 첫째, 측정과 동역학을 함께 추정하는 계층 베이지안 상태공간 모형에 관측치 3,824개 전부를 사용했다. 이때 결합 행렬의 원소별 산만(diffuse) 사전분포가 폭발에 99.99%의 사전확률을 부여한다는 점을 보이고, 고윳값 중립 사전분포를 대신 사용했다. 그 결과 산업 수준에서 지배 고윳값이 1을 넘을 사후확률은 0.83이다(사전 0.48). 둘째, 10개 연구소 패널에 월 고정효과를 넣어 모든 공통 추세를 흡수하고, 연구소 간 차이로 자기 모델 피드백을 식별했다. 이 경우 폭발 판정의 사후확률은 사전과 같은 0.45로 남는다. 코딩→에이전트 결합(0.51; 0.10–0.97)은 여전히 양이다. 이어서 위성 기반 데이터센터 용량 지표와 학습 실행 기록을 결합한 잠재 컴퓨트 모형으로 연구소 컴퓨트 자료를 개선했다. 또 실제 자료와 같은 결측 구조를 가진 가상 경제 32개로 패널 모형을 보정했다. 보정된 결합 검정은 거짓 양성률이 거의 0이고 검정력은 거의 1이며, 실제 자료는 이 검정을 통과한다(코딩→에이전트 0.50, $P(>0.05)=0.99$). 반면 폭발 판정은 모든 모의 세계에서 위쪽으로 치우쳐 있다. 따라서 실제 자료의 $P(\rho>1)=0.24$는 자기 모델 피드백이 폭발적이라는 가설에 불리한 증거다. 따라서 이번 추정은 방법론 시연이자 현재 자료로 무엇을 식별할 수 있고 없는지에 대한 분석이며, 지능 폭발의 증거가 아니다.

*Disclosure.* The analysis, code and first draft were produced with the assistance of an AI system (Claude). The author is responsible for verifying every derivation, number and citation before submission.

# 1. Introduction

Whether automating AI research produces explosive growth is now usually studied with one-dimensional models of "software" or "algorithmic efficiency". Examples are the semi-endogenous returns-to-research models of Erdil, Besiroglu and Ho (2024), Davidson and Houlden (2025) and Whitfill and Wu (2025), and the compute-centric framework of Davidson (2023). Davidson (2023) notes explicitly that a one-dimensional model ignores comparative advantage across tasks. Two questions follow that a scalar model cannot pose:

1. AI capabilities improve at different speeds: coding, mathematics, agentic computer use and visual-spatial reasoning do not move together. Is an explosion in AI research ability enough to drag every other capability past human level, or can one slow dimension block "human level in everything"?
2. Compute is an input to research experiments and the substrate on which AI researchers run. How do compute bottlenecks (Whitfill and Wu, 2025) interact with spillovers across capabilities?

Davidson, Halperin, Houlden and Korinek (2026, henceforth DHHK) give the closest existing answer. They study a network of idea-production equations with exogenous research effort. They show that the spectral radius of a normalised spillover matrix separates balanced growth from finite-time explosion, and they analyse CES bottlenecks across sectors. Aghion, Jones and Jones (2019) give the two-equation ancestor of that condition and the Baumol logic of growth being limited by "what is essential but hard to improve".

This paper makes three contributions relative to that literature.

**Theory.** We make AI research labour endogenous: labour equals AI research ability times inference compute. Each capability dimension combines compute and labour through its own CES aggregate with elasticity $\sigma_i$. The resulting explosion criterion (Theorem 1) is the spectral radius of $\bar A = A + (\lambda\circ s)e_1^\top$. Here $A$ is the spillover/diminishing-returns matrix and $s_i\in\{0,1-\gamma_i,1\}$ records whether dimension $i$ treats compute and labour as complements, Cobb–Douglas, or substitutes. For $d=1$ this is exactly the Whitfill–Wu condition. For exogenous labour it reduces to the DHHK condition. Proposition 2 turns the rank-one structure into a scalar test, $\Gamma = e_1^\top(I-A)^{-1}(\lambda\circ s) > 1$. Theorem 3 adds growing compute and a power cap: once power is capped, the long-run growth vector is $(I-\bar A)^{-1}\lambda g_\eta$, with $g_\eta$ the growth rate of chip energy efficiency. Theorem 4 characterises exactly when every dimension surpasses a human threshold. It rules out *partial traps*, sets of dimensions that stay at or below human level even if all other capabilities become arbitrarily large. As far as we can tell this human-threshold and partial-trap characterisation is new; DHHK and Aghion et al. treat bottlenecks qualitatively or through CES output aggregation.

**Measurement and identification.** Proposition 5 derives an estimating equation, linear in log growth rates, from the model. It shows that the sign of the dominant eigenvalue of $\bar A - I$, which is the explosion criterion, is invariant to the arbitrary, dimension-specific units of latent capability scales. The condition is that spillovers are non-negative, i.e. $\bar A - I$ is a Metzler matrix. This lets us use benchmark-based latent capabilities, whose units are not orders of magnitude of anything, to test a criterion stated in orders of magnitude.

**Empirics.** To our knowledge we give the first estimate of a *dynamic* cross-capability coupling matrix from benchmark data. Existing work on the structure of language-model capabilities is cross-sectional: principal components (Ruan, Maddison and Hashimoto, 2024), factor analysis (Burnell et al., 2023), unidimensional item-response models such as the Epoch Capabilities Index (Ho et al., 2025), or multidimensional item-response models with per-axis trend extrapolation. We also show, by simulation, that current frontier data are too short to identify the explosion criterion. That negative result is as important as the point estimates. We then take two steps toward identification. The first is a hierarchical Bayesian state-space model that uses every release and propagates measurement error (Section 9). Along the way we show that entry-wise diffuse priors on coupling matrices are strongly informative about their spectral radius. The second is a lab panel whose month effects absorb any common trend (Section 10). It comes with a latent-compute model that combines a data-centre capacity index with training-run records, and with a calibration study on synthetic economies.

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

The empirical eigenvalue of 1.24 is therefore what one would expect *either* from a supercritical capability network *or* from five dimensions that do not interact but share an accelerating input. The data are informative against a stable network with sizeable spillovers, and little else. The positive coding→agentic coefficient is suggestive, but its false-positive rate at this sample length is too high to treat it as evidence. Sections 9 and 10 take two steps toward identification without waiting a decade.

# 9. Remedy 1: a hierarchical Bayesian state-space model

The two-step estimator of Section 6 has three weaknesses. It discards every release that does not set a new frontier. Its running-maximum series are step functions with many zero increments. Its bootstrap treats the latent capabilities as data, so measurement error does not reach the interval for $B$. We therefore estimate measurement and dynamics jointly.

**Model.** Let $l$ index the producer of a model; in this section there is one producer, the industry. The latent *capability stock* $u_{l,t}\in\mathbb R^5$ is continuous and evolves monthly as the discrete-time analogue of (5),
$$u_{l,t+1}=u_{l,t}+g_{l,t},\qquad \ln g_{l,t,i}=c_i+\gamma_{l,i}+\tau_{t,i}+\sum_j B_{ij}u_{l,t,j}+\lambda_i k_{l,t}+s_i\varepsilon_{l,t,i},\tag{6}$$
with $\varepsilon\sim N(0,1)$. A model $m$ released by producer $l(m)$ in month $t(m)$ has capability $\vartheta_{m,d}=u_{l(m),t(m),d}-\delta_{m,d}$ with $\delta_{m,d}\sim\text{Exponential}$ (mean $\mu_d$). Released models therefore sit at or below the stock, and the stock is their upper envelope. Each observed logit score is
$$y_{mb}\sim N\big(a_b\,\vartheta_{m,d(b)}+c_b,\;\sigma^2_{d(b)}\big).$$
All 3,824 model–benchmark observations from January 2024 to November 2026 enter, not only frontier-setting ones. The benchmark parameters $a_b,c_b$ have informative priors centred on the first-stage estimates (log-scale s.d. 0.25 for $a_b$, s.d. 0.5 for $c_b$). These priors fix the units of $\vartheta$ to those of Section 5, which is harmless for the sign of the explosion criterion by Proposition 5(b). In the industry version, $\gamma\equiv0$, $k\equiv0$ and $\tau_{t,i}=\kappa_i t$, the linear trend of Section 6. We sample with the No-U-Turn sampler in NumPyro: four chains, 1,000 warm-up and 1,000 retained draws each. Monthly innovations, the initial state and the gap scale are non-centred.

**A lesson about priors.** A prior that is diffuse entry by entry is not diffuse about the explosion criterion. Take $B_{ii}\sim N(0,0.5^2)$ and $B_{ij}\sim\text{HalfNormal}(0.3)$ for $i\ne j$, a natural "weakly informative" Metzler prior. In five dimensions it implies $P(\rho>1)=0.9999$, with a prior 90% interval for $\rho$ of 1.62–2.59. The reason is that the Perron root of a non-negative matrix rises with every off-diagonal entry. With 20 non-negative couplings, even small ones add up. Our baseline is therefore an *eigenvalue-neutral* hierarchical prior:
$$B_{ii}=m+0.15\,z_i,\quad m\sim N(-0.33,0.3^2);\qquad B_{ij}=s_{\text{off}}\,|z_{ij}|,\quad s_{\text{off}}\sim\text{HalfNormal}(0.1).$$
It implies $P(\rho>1)=0.48$ (90% prior interval 0.43–1.58) and $P(B_{\text{agentic},\text{coding}}>0.05)=0.41$. The shared scale $s_{\text{off}}$ lets the data decide whether couplings are generally large or small. We report the diffuse prior as a sensitivity check. Throughout, "$\rho$" denotes $1+\alpha(B)$, the largest real eigenvalue of $I+B$. It equals $\rho(\bar A)$ whenever $B_{ii}>-1$ and has the right sign in all cases.

**Results.** Table 2 summarises the posterior. "Industry" is the industry-frontier model with a linear trend; "lab panel" is the model of Section 10.4, with month effects and own compute. Under the neutral prior, the industry-level posterior median of $\rho$ is 1.17 (90% credible interval 0.88–1.47). The data move $P(\rho>1)$ from 0.48 to 0.83. That is the same direction as the PPML estimate but weaker, because measurement uncertainty now propagates. The coding→agentic coupling is 0.10 (0.01–0.38), with $P(>0.05)=0.71$ against a prior 0.41. Under the diffuse prior the posterior is 1.59 (1.29–1.93). The data pull the eigenvalue down from the prior median of 2.09, but the prior still decides whether it exceeds one. All chains mix ($\hat R\le1.04$, minimum effective sample size 266 for any entry of $B$; 10 and 37 divergent transitions out of 4,000 under the neutral and diffuse priors).

**Table 2.** Hierarchical Bayesian estimates (posterior medians, 90% credible intervals; c→a = coding→agentic).

| Model | Prior | Prior $P(\rho>1)$ | $\rho$ | $P(\rho>1)$ | c→a | $P(\text{c→a}>0.05)$ |
|---|---|---:|---:|---:|---:|---:|
| Industry | neutral | 0.48 | 1.17 (0.88–1.47) | 0.83 | 0.10 (0.01–0.38) | 0.71 |
| Industry | diffuse | 1.00 | 1.59 (1.29–1.93) | 1.00 | 0.22 (0.03–0.58) | 0.90 |
| Lab panel | neutral | 0.48 | 0.98 (0.75–1.20) | 0.45 | 0.51 (0.10–0.97) | 0.98 |
| Lab panel | diffuse | 1.00 | 1.10 (0.90–1.29) | 0.80 | 0.42 (0.09–0.81) | 0.98 |

Taking the posterior at face value would be premature. Section 8 showed that, at this sample length, a common trend can masquerade as spillovers in the frontier data. The Bayesian model does not change what the data contain; it only propagates uncertainty correctly. Section 10.4 checks it on synthetic data.

# 10. Remedy 2: cross-lab variation

## 10.1 Identification

Recursive self-improvement, as modelled in Section 3, is a *within-producer* loop. A lab's research labour is $L_l=x_{1,l}K_l$: its *own* models running on its *own* compute. A common shock moves every lab in the same month. Examples are industry-wide compute growth, a published algorithmic advance, or the saturation of a benchmark. The panel analogue of (5) is
$$\ln\dot u_{l,i}(t)=\gamma_{l,i}+\tau_{i}(t)+\big((\bar A-I)u_l(t)\big)_i+\lambda_i\ln K_l(t).\tag{7}$$
The month-by-dimension effects $\tau_i(t)$ absorb *any* common path, linear or not, including diffusion of capability across labs. The lab effects $\gamma_{l,i}$ absorb permanent differences in research productivity, and own compute enters directly. $B=\bar A-I$ is then identified only from *cross-lab differences within a month*. If lab X is ahead of lab Y in coding this month, does X's agentic capability grow faster over the next months than Y's, holding their compute fixed? A pure common trend cannot produce that pattern; an own-model feedback loop does. The price is that cross-lab diffusion, which may be important, is absorbed into $\tau$ and not estimated. $B$ in (7) is the own-model channel, which is the one the RSI argument is about.

## 10.2 Data

We assign models to ten labs: OpenAI, Anthropic, Google DeepMind, Alibaba, DeepSeek, Meta AI, xAI, Mistral AI, Moonshot and Z.ai. The window is January 2024 to November 2026 (35 months). Lab compute $k_{l,t}$ is $\log_{10}$ of the largest training run the lab had published by month $t$, from Epoch's notable-models database. Coverage is uneven. For example, Anthropic's last estimated training run in the database is from February 2025, so its series is flat afterwards. Lab compute is therefore measured with substantial error, a point we return to below. In the frequentist version we use lab-level running-maximum frontiers. Only seven labs are observed in all five dimensions for long enough, which leaves 114 lab-month rows. The Bayesian version uses every release of the ten labs (3,544 observations on 743 models). It treats unobserved lab-dimension-months as latent.

## 10.3 Two-way fixed-effects PPML

Estimating (7) by PPML with lab and month fixed effects gives own coefficients from $-1.0$ to $-2.4$ and $\hat\rho=-0.06$ (block-bootstrap interval $-0.39$ to $0.84$). The coding→agentic coefficient is at the Metzler bound of zero (0–0.39). Taken literally, the network is far from explosive. The Monte Carlo study in Figure 5 shows why this is not informative either. The simulation has ten labs with lab-specific compute paths, a common accelerating trend under N, and the same release-and-measurement process as before. Fixed effects with lagged levels in a short panel are biased downward (the Nickell bias), and running-maximum frontiers make it worse. Under the explosive world S, the estimator reports $\rho>1$ in only 25% of samples at 35 months. Under the stable world M ($\rho=0.97$) its mean is $-0.02$. It never produces a false explosion under N, but it rarely detects a true one. For the coding→agentic coefficient the two-way design halves the false-positive rate relative to the pooled estimator: under N it falls from 0.60 to 0.40 at 35 months and from 0.40 to 0.15 at 60 months. Detection under M is 0.53 at 35 months and 0.95 at 120 months. (At 120 months the common-trend paths of N reach the simulator's numerical cap, so that cell is not reported.) The panel design attacks the right confound, but the frequentist estimator has too little power at current sample lengths.

![Monte Carlo: pooled versus lab-panel estimator.](figs/fig5_panel_mc.png)

## 10.4 Bayesian lab panel

The hierarchical model of Section 9 extends directly to (7). Each lab has its own capability stock and shares $B$, $c$ and month effects $\tau_{t,i}$, which follow a Gaussian random walk per dimension. Lab effects $\gamma_{l,i}\sim N(0,s_\gamma^2)$ are partially pooled. Because the latent stock is continuous, the model avoids both the running maximum and the requirement that every dimension be observed. Sampling is clean (no divergences, $\hat R\le1.01$, minimum effective sample size 562).

Once common month effects are removed, the posterior for the explosion criterion is essentially the prior (Figure 4): $\rho=0.98$ (0.75–1.20) and $P(\rho>1)=0.45$, against a prior 0.48. The industry-level evidence for $\rho>1$ therefore came from the common time path, which is exactly the source the identification argument says to distrust. The coupling pattern does change. Every off-diagonal coefficient is between 0.19 and 0.51 with posterior $P(>0.05)$ of 0.87–0.98, and own coefficients are near $-1.2$. The largest coupling is still coding→agentic (0.51; 0.10–0.97). Read literally, labs that are ahead in any dimension grow faster in all others, while strong own-dimension mean reversion keeps the network near critical. The own-compute coefficients $\lambda_i$ are all close to zero with wide intervals (90% intervals within $-0.20$ to $0.40$), consistent with the measurement problems in $k_{l,t}$.

![Prior and posterior of the explosion criterion.](figs/fig4_posterior.png)

**Simulation check.** We refit both Bayesian models to synthetic benchmark-level data. The synthetic data have the real labs' release counts, real benchmark loadings and logit noise of s.d. 0.5, and they are generated from the lab-level DGPs of Section 10.3. There is one data set per world, so this is a check of the whole pipeline, not a calibration study. Table 3 gives the results.

**Table 3.** Bayesian simulation check (one synthetic data set per world, neutral prior; posterior medians, 90% intervals; c→a = coding→agentic). Truth: N has no spillovers ($\rho=0.93$, c→a $=0$); M is stable ($\rho=0.97$, c→a $=0.47$); S is explosive ($\rho=1.30$, c→a $=0.47$).

| World | Model | $\rho$ | $P(\rho>1)$ | c→a | $P(\text{c→a}>0.05)$ |
|---|---|---:|---:|---:|---:|
| N | industry | 1.01 (0.84–1.20) | 0.52 | 0.08 (0.01–0.27) | 0.64 |
| N | lab panel | 1.09 (0.97–1.20) | 0.91 | 0.12 (0.03–0.25) | 0.87 |
| N, no compute | lab panel | 1.15 (1.02–1.26) | 0.97 | 0.15 (0.04–0.30) | 0.92 |
| M | industry | 0.93 (0.74–1.15) | 0.29 | 0.08 (0.01–0.34) | 0.65 |
| M | lab panel | 0.98 (0.88–1.07) | 0.33 | 0.35 (0.15–0.58) | 1.00 |
| S | industry | 1.79 (1.65–2.02)$^\dagger$ | 1.00 | 0.13 (0.04–0.32) | 0.92 |
| S | lab panel | 1.90 (1.80–2.08)$^\dagger$ | 1.00 | 0.54 (0.23–0.82) | 1.00 |

$^\dagger$ Chains did not converge ($\hat R$ of 2.0 and 3.1). Explosive synthetic paths create a difficult posterior geometry, so only the direction of these entries is meaningful.

Three findings stand out. First, the panel model recovers a real coupling: under M it puts the coding→agentic coefficient at 0.35 (true 0.47) and the eigenvalue at 0.98 (true 0.97). The industry model misses the coupling. Second, the panel model is *not* immune to false positives. In the no-spillover world N, labs' compute grows at different rates. Some of that lab-specific acceleration is not captured by $\lambda_i k_{l,t}$ and is absorbed by the couplings: $P(\rho>1)=0.91$, and the coding→agentic coefficient is 0.12 with $P(>0.05)=0.87$. When the model is given an unrelated compute series, the bias grows. The mechanism is one-sided. Under the Metzler restriction any unmodelled acceleration shared by a lab's dimensions can only load onto non-negative couplings, so the bias always points toward explosion. Third, the real data do not look like world N. In N the panel posterior for $\rho$ moved *up*, to $P(\rho>1)=0.91$; with real data it stayed at the prior (0.45), as in the stable-coupling world M (0.33). The real coding→agentic median (0.51) is also four times the false-positive magnitude in N (0.12). It is close to the values recovered in M and S, though its interval (0.10–0.97) overlaps N's (0.03–0.25).

## 10.5 Better compute data: capacity and a latent-compute model

The simulation check pointed to lab compute as the weak link. Our first series is built from training-run records, and it is sparse and stale. Some labs have only two or three records in the window, and the running maximum stays flat for a year or more. We add an independent source: Epoch AI's Frontier Data Centers hub. It reconstructs the build-out of large AI data centres from satellite imagery, permits and disclosures. For each site it gives a dated series of operational capacity in H100-equivalents and lists the site's users. We assign each site's capacity in equal shares to its users and sum over sites. Users are recorded as of today, so two time-varying assignments are hand-coded. xAI is the sole user of Colossus 1 and 2 until June 2026. From then on Colossus 1 goes to Anthropic, and Colossus 2 is shared among xAI, Anthropic and two smaller users, as the sources in the data set indicate. The June 2026 switch date for Colossus 1 is our assumption. The resulting capacity index (Figure 6, left) covers six of the ten labs: OpenAI, Google DeepMind, Meta and xAI for most of the window, Anthropic from mid-2025, Alibaba and Mistral briefly. It covers none of DeepSeek, Moonshot or Z.ai. It is also incomplete for the labs it does cover. Sites that rent capacity without naming a user are left out.

Neither source alone measures lab compute, so we treat compute as latent. The Bayesian panel gets a third layer:
$$k_{l,t+1}=k_{l,t}+r_l+s_\nu\nu_{l,t},\qquad \text{cap}_{l,t}\sim N(k_{l,t},s_{\text{cap}}^2),\qquad \text{run}_{j}\sim N\big(k_{l(j),t(j)}+o_{\text{run}},\,s_{\text{run}}^2\big).$$
Latent log compute $k$ follows a random walk with a lab-specific drift $r_l$, partially pooled. The capacity index measures it with small error, floored at 0.05 $\log_{10}$ units. A floor is needed because the index is a step function and without one the error scale collapses and the sampler diverges. Training runs measure it with a common offset and large error. Labs or months without capacity data borrow strength from training runs and from the drift. The dynamics use $\lambda_i k_{l,t}$ with the latent $k$, so compute measurement error now propagates into $B$.

**Result.** The latent model gives a sensible measurement structure: $s_{\text{cap}}=0.05$ (at the floor), $s_{\text{run}}=1.41$, and a median drift of 0.032 $\log_{10}$ per month (about 2.4× per year). Training-run records are a very noisy compute measure, which is why the running-maximum series misled. With better compute, the own-compute coefficients become more clearly positive: medians 0.13, 0.02, 0.17, 0.12 and 0.31 for the five dimensions, and the 90% interval for visual-spatial capability excludes zero. The explosion criterion moves further below one: $\rho=0.90$ (0.66–1.13) and $P(\rho>1)=0.24$, against a prior 0.48. The coding→agentic coupling hardly changes: 0.50 (0.14–0.91), $P(>0.05)=0.99$. Sampling has no divergences and $\hat R\le1.03$, but the smallest effective sample size for an entry of $B$ is only 62. The lab-specific drifts and the couplings trade off against each other.

![Lab compute.](figs/fig6_compute.png)

## 10.6 Calibration study

Table 3 used one synthetic data set per world. To calibrate the panel model properly, we repeat the exercise many times. We also give the synthetic compute data the same gaps as the real data. Each synthetic data set has ten labs with lab-specific compute growth and an own-compute effect $\lambda=0.3$. It has the real labs' release counts and the real benchmarks' loadings. The capacity index is observed exactly where the real one is, with a lab-specific coverage offset (s.d. 0.3) and noise (s.d. 0.1). Training-run records sit at the real records' lab-months, below the compute frontier by an exponential amount and with noise. We use three worlds: N has no spillovers (true $\rho=0.93$) and a common accelerating trend; M has stable spillovers ($\rho=0.97$, coding→agentic 0.47); S has mildly explosive spillovers ($\rho=1.10$). We draw 16, 10 and 6 data sets for N, M and S. Each is fitted twice, once with the stale running-maximum compute series and once with the latent-compute model, using two chains of 500 warm-up and 500 retained draws. Fits whose largest $\hat R$ for $B$ exceeds 1.1 are excluded. That leaves 16 and 13 fits for N (stale and latent compute), 8 and 9 for M, and 2 and 3 for S. Explosive synthetic paths remain hard to sample, so the S results are indicative only. Table 4 and Figure 7 report the results.

**Table 4.** Calibration of the Bayesian lab panel. Entries are means across converged fits. "Share" is the share of fits in which the posterior probability exceeds 0.9: $P(\rho>1)$ for the explosion test, $P(\text{c→a}>0.05)$ for the coupling test. c→a = coding→agentic.

| World | Compute | fits | $P(\rho>1)$ | share | c→a (truth) | share |
|---|---|---:|---:|---:|---:|---:|
| N ($\rho=0.93$) | stale | 16 | 0.91 | 0.50 | 0.07 (0) | 0.06 |
| N | latent | 13 | 0.78 | 0.38 | 0.07 (0) | 0.00 |
| M ($\rho=0.97$) | stale | 8 | 0.61 | 0.00 | 0.39 (0.47) | 1.00 |
| M | latent | 9 | 0.44 | 0.00 | 0.39 (0.47) | 1.00 |
| S ($\rho=1.10$) | stale | 2 | 1.00 | 1.00 | 0.44 (0.47) | 1.00 |
| S | latent | 3 | 1.00 | 1.00 | 0.45 (0.47) | 1.00 |

![Calibration study.](figs/fig7_calibration.png)

The study separates what the panel model can and cannot do at current sample sizes.

*The coupling decision rule is well calibrated.* Under N the posterior median of coding→agentic is small (0.04–0.14 across fits) but never zero. With the latent-compute model, the rule "declare a coupling if $P(\text{c→a}>0.05)>0.9$" fires in 0 of 13 no-spillover data sets, against 1 of 16 with the stale index. It fires in every data set from M and S. The point estimates in M and S are shrunk somewhat toward zero (0.39–0.45 against 0.47). The real-data posterior, $P(\text{c→a}>0.05)=0.99$ with median 0.50, therefore passes a rule whose false-positive rate is about zero and whose power is about one in our simulations.

*The explosion criterion is not.* Its posterior is biased upward in every world. Under N, where the truth is 0.93, the mean $P(\rho>1)$ is 0.91 with the stale index and 0.78 with latent compute. Better compute data help, but $P(\rho>1)>0.9$ still occurs in 38% of no-spillover data sets. Under M ($\rho=0.97$) the rule never fires, and the latent model brings the mean probability down to 0.44. Two implications follow. A high posterior probability of explosion from this model is not evidence of explosion. The real-data value of 0.24 is lower than the mean in both stable worlds we simulate, and since the calibrated bias points upward it is, if anything, an overstatement. The calibration therefore weighs against an explosive own-model loop in 2024–2026 rather than for one. It is not a proof, because the simulation covers three worlds, not the space of plausible ones.

*Better compute data matter most for the explosion criterion.* Replacing the stale index with latent compute lowers the false-positive tendency for $\rho$ under N, from a mean $P(\rho>1)$ of 0.91 to 0.78, and under M from 0.61 to 0.44. It also eliminates the residual false positives for the coupling. The largest remaining source of bias is lab-specific acceleration that neither compute measure captures.

# 11. Discussion and limitations

*What the theory says about policy-relevant claims.* (1) "Hardware is the binding constraint" corresponds to $s_i=0$ for the dimensions that matter and $\Gamma<1$. It is a statement about the network, not about any single elasticity. A single dimension with $\sigma_i>1$ and a strong path back to AI research ability can make $\Gamma>1$. (2) Data centres and chip design play different roles: until power binds, $\kappa$ can exceed $g_\eta$; afterwards, Theorem 3 makes $g_\eta$ and $(I-\bar A)^{-1}$ the only levers. (3) Human-level performance in all dimensions is a partial-trap question. Explosive growth in the coding/research block is neither necessary nor sufficient for it.

*Measurement.* Latent units are standard deviations of cross-model spread. Proposition 5(b) protects only the *sign* of the explosion criterion. Magnitudes, including the time to human level, require anchoring the scales to orders of magnitude of effective compute, which we do not attempt. The assignment of benchmarks to dimensions is a modelling choice. Benchmark saturation and selection (benchmarks are created where models are about to improve) bias frontier growth in ways our model does not capture. Benchmark coverage also differs by lab: smaller labs are evaluated on fewer and older benchmarks.

*Priors.* Section 9 shows that entry-wise diffuse priors on a coupling matrix are strongly informative about its spectral radius. Any Bayesian analysis of explosion conditions, in this setting or in innovation-network models generally, should report the prior-implied distribution of the criterion alongside the posterior.

*Identification.* Two strategies address the confound between spillovers and common inputs: longer series (Section 8) and cross-lab variation (Section 10). The second is only as good as lab-level compute data. With compute mismeasured, a lab whose compute grows faster looks like a lab whose capabilities feed each other. Section 10.5 combines a satellite-based capacity index with training-run records in a latent-compute model, which is a first step. The capacity index still misses rented capacity without named users and all three Chinese labs in our sample, and its user assignments are partly hand-coded. Chip-delivery records and announced cluster contracts could fill those gaps. A third strategy is natural experiments: one capability jumps for idiosyncratic reasons, such as a domain-specific dataset or tool release, and the others are tracked afterwards.

# 12. Conclusion

A vector view of recursive self-improvement changes the questions one can ask. Explosion depends on a network quantity, the spectral radius of $\bar A$ or equivalently the AI-labour loop gain $\Gamma$. Compute bottlenecks act dimension by dimension through the CES regime. Hardware enters the long run through chip energy efficiency once power is capped. Human-level performance everywhere is governed by partial traps, not by the fastest dimension. The theory delivers an estimating equation with a unit-free explosion test. Applied to the industry frontier it gives a supercritical point estimate centred on a coding-to-agentic spillover. Our simulations show that this estimate cannot yet be told apart from common compute-driven acceleration. A hierarchical Bayesian model that propagates measurement uncertainty weakens the evidence. A lab panel that removes common month effects leaves the explosion criterion where the prior put it. With a latent-compute model built on data-centre capacity, the calibrated evidence splits in two. A coding→agentic coupling passes a test whose simulated false-positive rate is near zero. The explosion criterion falls further (P = 0.24), and since its calibrated bias points upward, this weighs against an explosive own-model loop in 2024–2026. Both conclusions rest on three simulated worlds and on compute data that still miss rented capacity and Chinese labs. Settling the question needs several more years of data, better lab compute series, or both. The estimating equation and the code are ready for either.

# References

- Aghion, P., Jones, B. F. and Jones, C. I. (2019). Artificial intelligence and economic growth. In A. Agrawal, J. Gans and A. Goldfarb (eds.), *The Economics of Artificial Intelligence: An Agenda*. University of Chicago Press. (NBER WP 23928.)
- Berman, A. and Plemmons, R. J. (1994). *Nonnegative Matrices in the Mathematical Sciences*. SIAM.
- Burnell, R., Hao, H., Conway, A. R. A. and Hernández-Orallo, J. (2023). Revealing the structure of language model capabilities. arXiv:2306.10062.
- Davidson, T. (2023). What a compute-centric framework says about takeoff speeds. Open Philanthropy report.
- Davidson, T. (2025). Will compute bottlenecks prevent a software intelligence explosion? Forethought.
- Davidson, T. and Houlden, T. (2025). How quick and big would a software intelligence explosion be? Forethought.
- Davidson, T., Halperin, B., Houlden, T. and Korinek, A. (2026). When does automating AI research produce explosive growth? Feedback loops in innovation networks. NBER WP 35155.
- Epoch AI (2026). Capabilities & benchmarking (Benchmarking Hub data). https://epoch.ai/benchmarks.
- Epoch AI (2026). Frontier Data Centers hub. https://epoch.ai/data/data-centers.
- Erdil, E. and Besiroglu, T. (2023). Explosive growth from AI automation: A review of the arguments. arXiv:2309.11690.
- Erdil, E., Besiroglu, T. and Ho, A. (2024). Do the returns to software R&D point towards a singularity? Epoch AI.
- Ho et al. (2025). A Rosetta Stone for AI benchmarks. arXiv:2512.00193.
- Hoffman, M. D. and Gelman, A. (2014). The No-U-Turn sampler. *Journal of Machine Learning Research* 15.
- Jones, C. I. (1995). R&D-based models of economic growth. *Journal of Political Economy* 103(4).
- Jones, C. I. (2026). A.I., automation, and explosive growth: A condition for finite-time blow-up. Research note, Stanford.
- Liu, E. and Ma, S. (2021). Innovation networks and R&D allocation. NBER WP 29607.
- METR (2025). How does time horizon vary across domains? metr.org blog, 14 July 2025.
- Nickell, S. (1981). Biases in dynamic models with fixed effects. *Econometrica* 49(6).
- Phan, D., Pradhan, N. and Jankowiak, M. (2019). Composable effects for flexible and accelerated probabilistic programming in NumPyro. arXiv:1912.11554.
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
5. `panel.py` builds the lab panel and runs the two-way fixed-effects PPML.
6. `bayes.py` fits the hierarchical Bayesian models: `pooled` or `panel`, with `PRIOR=wide` for the diffuse prior.
7. `synth_panel.py` runs the panel Monte Carlo study, and `bayes_check.py` runs the Bayesian simulation check.
8. `compute_data.py` builds the lab capacity index and training-run records; `COMPUTE=latent python3 bayes.py panel 1000` fits the latent-compute model.
9. `run_calib.sh` runs the calibration study through `calib.py`. It is resumable, and takes about two hours on four cores.
10. `figs.py` draws the figures.

Intermediate outputs are in `data/`: `latent_capability.csv`, `frontier_monthly.csv`, `estimates.json`, `synthetic.json`, `panel_estimates.json`, `bayes_*.json`, `synthetic_panel.json` and `bayes_check.json`. The software is Python 3 with NumPy, pandas, SciPy and Matplotlib, plus JAX and NumPyro for the Bayesian models. Steps 1–5 take about two minutes. The Bayesian fits take 3–10 minutes each on four CPU cores, and the Monte Carlo studies about two hours in total.
