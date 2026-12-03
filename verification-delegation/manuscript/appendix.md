---
title: "Online Appendix to *Cheap to Write, Costly to Trust: AI Coding Agents, Automated Testing, and the Erosion of Maintenance Expertise*"
---

# Appendix A. Notation

| Symbol | Meaning |
|---|---|
| $\theta\in[0,1]$ | Share of a task's correctness requirements that are tacit; density $f(\theta)>0$, mean $\bar\theta$ |
| $a\in[0,1]$ | Test coverage: share of tacit requirements enforced by automated checks; cost $C(a)$, $C'>0$, $C''>0$, $C(0)=0$ |
| $K\ge 0$ | Engineers' knowledge of the system |
| $H(K)=w\,h(K)$ | Cost of authoring one unit of tacit requirements; $H'(K)<0$ |
| $\lambda\in[0,1)$ | Share of an author's effort on a checked requirement that fast test feedback saves |
| $q,\ \pi$ | Probability that an in-house author, respectively the AI agent, satisfies a tacit requirement |
| $\eta(K)$ | Probability that a reviewer detects a violation; $\eta'(K)\ge 0$ |
| $\chi$ | Extra review effort for code the reviewer did not write |
| $D$ | Cost of a defect that reaches production |
| $b$ | Technical debt a delegated change adds per unit of tacit requirements |
| $G$ | Saving on the explicit part of a task when it is delegated (net of prompting and inference cost) |
| $m$ | Delegate's cost of satisfying one checked tacit requirement ($m\approx 0$ for an agent) |
| $\Phi(K)$ | Review burden per unchecked tacit requirement, $\Phi=\varphi H+\Delta_e D$, with $\varphi=1+\chi+(1-\pi)\eta$ and $\Delta_e=(1-\pi)(1-\eta)-(1-q)$ |
| $c(K)$ | Authoring cost saved per unit of tacit requirements, net of debt: $c=H-b$ |
| $\Gamma(K)$ | $\Phi-\lambda H-m$: how much a unit of coverage raises the value of delegating a unit of tacit requirements |
| $\Lambda(a,K)$ | $(\Phi-c)-\Gamma a$: slope of the value of delegation in $\theta$ |
| $s\in[0,1]$ | Share of tasks delegated |
| $g,\ d,\ \ell$ | Knowledge gained per hands-on task, depreciation rate, knowledge gained from reviewing relative to writing |
| $\varrho$ | Discount factor |

Standing assumptions: $\Phi>0$, $c>0$, $\Gamma>0$ for all $K$. The last holds whenever $\varphi\ge 1$, $\Delta_e\ge0$ and $m\le(1-\lambda)H$. Unless stated otherwise, $\ell=0$ and $m=0$.

# Appendix B. Proofs

## B.1 Lemma 1 (value of delegating a task)

**Statement.** $\Delta V(\theta)\equiv c_U(\theta)-c_A(\theta)=G-\Lambda(a,K)\,\theta$ with $\Lambda=(\Phi-c)-\Gamma a$.

**Proof.** The unaided cost of task $\theta$ is
$$c_U(\theta)=wh_0+H(1-\lambda a)\theta+(1-q)(1-a)\theta D.$$
The first term is the explicit work. The second is authoring effort on tacit requirements: $(1-a)\theta$ of them are unchecked and cost $H$ each, and $a\theta$ are checked and cost $(1-\lambda)H$ each, which sums to $H(1-\lambda a)\theta$. The third is the expected cost of escaped defects: violations of checked requirements are caught by the tests, and each of the $(1-a)\theta$ unchecked ones escapes with probability $1-q$.

The delegated cost is
$$c_A(\theta)=(wh_0-G)+(1-a)\theta\big[\varphi H+(1-\pi)(1-\eta)D\big]+m a\theta+b\theta .$$
Here $wh_0-G$ is the cost of prompting, steering and inference. On each unchecked requirement the reviewer spends $(1+\chi)H$ reading and checking, finds a violation (probability $(1-\pi)\eta$) and repairs it at cost $H$, which gives $\varphi H$ with $\varphi=1+\chi+(1-\pi)\eta$. An undetected violation (probability $(1-\pi)(1-\eta)$) costs $D$. On checked requirements the delegate iterates until the tests pass, at cost $m$ each.

Subtracting,
$$\Delta V(\theta)=G-\theta\Big[(1-a)\big(\varphi H+(1-\pi)(1-\eta)D-(1-q)D\big)-H+\lambda aH+ma+b\Big].$$
The term in the inner parentheses is $\Phi$. Collecting terms in $a$,
$$\Delta V(\theta)=G-\theta\big[(\Phi-(H-b))-(\Phi-\lambda H-m)a\big]=G-\theta\big[(\Phi-c)-\Gamma a\big].\qquad\blacksquare$$

## B.2 Proposition 1 (which tasks to delegate)

Let $a^\dagger=(\Phi-c)/\Gamma$ and $a_1=(\Phi-c-G)/\Gamma$.

**(i) Ranking.** Because $\Gamma>0$, $\Lambda$ is strictly decreasing in $a$ and vanishes at $a=a^\dagger$. For $a<a^\dagger$, $\Lambda>0$ and $\Delta V$ falls with $\theta$; for $a>a^\dagger$ it rises with $\theta$; at $a=a^\dagger$ every task has value $G$.

**(ii) Existence and comparative statics.** $a^\dagger<1\iff\Phi-c<\Phi-\lambda H-m\iff m+b<(1-\lambda)H$. Differentiating $a^\dagger=(\Phi-c)/(\Phi-\lambda H-m)$:
$$\frac{\partial a^\dagger}{\partial\Phi}=\frac{\Gamma-(\Phi-c)}{\Gamma^2}=\frac{c-\lambda H-m}{\Gamma^2}>0,\qquad \frac{\partial a^\dagger}{\partial\lambda}=\frac{\partial a^\dagger}{\partial m}\cdot H=\frac{(\Phi-c)H}{\Gamma^2}>0 \text{ when } \Phi>c,$$
where the sign of the first uses (ii). Since $\partial\Phi/\partial\pi=-H\eta-D(1-\eta)<0$ and $\partial\Phi/\partial\chi=H>0$, the threshold falls as the agent becomes more reliable and rises with the review premium.

**(iii) Short-horizon organization.** A short-horizon organization delegates task $\theta$ if and only if $\Delta V(\theta)\ge0$. All tasks are delegated iff $\min_\theta\Delta V(\theta)=G-\max\{\Lambda,0\}\ge0$, that is, iff $\Lambda\le G$, that is, iff $a\ge a_1$. Since $G>0$, $a_1<a^\dagger$. For any $a\ge a^\dagger$, $\Delta V(\theta)\ge G>0$ for every $\theta$, so $s=1$ and the order in which tasks would be delegated has no bearing on the decision.

**(iv) Long-horizon organization.** Fix $K$ and $a$. The organization chooses a measurable set $\mathcal D$ of delegated tasks to maximize
$$\int_{\mathcal D}\Delta V(\theta)f(\theta)\,d\theta+\varrho V\Big((1-d)K+g\big(1-\textstyle\int_{\mathcal D}f\big)\Big).$$
*Step 1.* The continuation value depends on $\mathcal D$ only through its measure $s$. For given $s$ the integral is therefore maximized by the $s$ tasks with the highest $\Delta V$ (a standard rearrangement argument: swapping a delegated task for an undelegated one with higher $\Delta V$ raises the integral and leaves $s$ unchanged).

*Step 2.* Write $\theta_m(s)$ for the marginal task. Where $V$ is differentiable at $K'$, the derivative of the objective in $s$ is $\Delta V(\theta_m(s))-\omega$ with $\omega=\varrho gV'(K')$. At an interior optimum $\Delta V(\theta_m)=\omega$; by Step 1 every delegated task has $\Delta V\ge\omega$ and every task kept in house has $\Delta V\le\omega$.

*Step 3.* If $a>a^\dagger$, $\Delta V$ is increasing in $\theta$, so the tasks kept in house are $\theta<\theta_f\equiv(\omega-G)/|\Lambda|$, the least tacit ones. Delegation is partial ($0<\theta_f<1$) iff $G<\omega<G+|\Lambda|$. A short-horizon organization has $\omega=0$ and never satisfies the first inequality, which recovers (iii).

*Remarks.* (a) If $V$ has a kink at $K'$, replace $V'$ by any element of $[V'_+(K'),V'_-(K')]$; the argument is unchanged. (b) With learning from review, the knowledge lost per delegated task is $g[1-\ell(1-a)]$, which is the same for all tasks, so $\omega=\varrho g[1-\ell(1-a)]V'(K')$ and Steps 1 to 3 go through. (c) If instead hands-on learning were proportional to $\theta$, the effective slope would be $\Lambda+\omega$ and the ranking would flip only at the higher threshold where $\Lambda+\omega=0$. $\blacksquare$

## B.3 Proposition 2 (what depends on the delegate being an AI agent)

A delegate is described by its explicit-work saving $G$ and its cost $m$ of satisfying a checked requirement.

**(i)** Immediate from Proposition 1(ii): the ranking flips at some $a<1$ iff $m<(1-\lambda)H-b$.

**(ii)** Since $\Lambda$ is decreasing in $a$, $\min_{a\in[0,1]}\Lambda=\Lambda(1)=m+\lambda H-c$. A short-horizon organization delegates every task at some coverage level iff $\Lambda(1)\le G$, i.e., iff $m\le G+(1-\lambda)H-b$.

**(iii)** Consider an unfamiliar human developer paid at least the in-house wage, with $h_d\ge h(K)$. Satisfying a checked requirement still requires understanding it, so $m=(1-\lambda)w_dh_d\ge(1-\lambda)H$. Doing the explicit work costs the delegate at least what it costs in-house staff, so $G\le0$. Then $m\ge(1-\lambda)H>(1-\lambda)H-b$ rules out the flip, and $m>G+(1-\lambda)H-b$ whenever $b>0$ or $G<0$, which rules out full delegation. Proposition 4 requires full delegation, so no ratchet arises.

**(iv)** The proof of Proposition 3 uses only $\partial\Delta V/\partial a=\Gamma\theta\ge0$ and that delegation lowers next-period knowledge. Both hold for any delegate with $\Gamma>0$. $\blacksquare$

## B.4 Proposition 3 (horizons)

**Step 1 ($V$ is nondecreasing).** For fixed $(a,\mathcal D)$, total cost $\int_{\mathcal D}c_Af+\int_{\mathcal D^c}c_Uf+C(a)$ is nonincreasing in $K$: $c_U$ depends on $K$ through $H$, and $c_A$ through $(1-a)\theta[\Phi+(1-q)D]$, both nonincreasing by assumption. Thus $U(a,s;K)=\max_{|\mathcal D|=s}\{\cdot\}$, as a maximum of nondecreasing functions, is nondecreasing in $K$. Next-period knowledge is increasing in $K$. The Bellman operator therefore maps nondecreasing functions into nondecreasing functions, and since it is a contraction (Stokey et al. 1989, Thm. 4.6) its fixed point $V$ is nondecreasing.

**Step 2 ($U$ is supermodular in $(a,s)$).** Terms of $U$ other than the first depend on $a$ alone and are modular. For $s_1<s_2$, let $I(a)=\int_{\mathcal D(s_2)\setminus\mathcal D(s_1)}\Delta V f$. For $a<a^\dagger$ the increment is a fixed set of low-$\theta$ tasks, and for $a>a^\dagger$ a fixed set of high-$\theta$ tasks. Within each region $I$ is nondecreasing because $\partial\Delta V/\partial a=\Gamma\theta\ge0$. Across $a^\dagger$: $\Delta V\le G$ pointwise for $a\le a^\dagger$ and $\Delta V\ge G$ for $a\ge a^\dagger$, so $I(a)\le G(s_2-s_1)\le I(a')$ for $a\le a^\dagger\le a'$. Hence $I$ is nondecreasing on $[0,1]$, which is supermodularity.

**Step 3 (ordering).** Let $F(a,s;t)=U(a,s;K)+t\varrho V(K'(s))$ with $t\in\{0,1\}$ and $K'(s)=(1-d)K+g(1-s)$ (here $\ell=0$). $F$ is supermodular in $(a,s)$ for each $t$, because the second term depends on $s$ alone. It has decreasing differences in $((a,s),t)$, because $V(K'(s))$ is nonincreasing in $s$ (Step 1) and independent of $a$. By Topkis's theorem (Topkis 1998, Thm. 2.8.1; Milgrom and Shannon 1994, Thm. 4), $\arg\max F(\cdot;1)\le\arg\max F(\cdot;0)$ in the strong set order on the lattice $[0,1]^2$. In particular the greatest (and least) maximizers satisfy $a_L(K)\le a_S(K)$ and $s_L(K)\le s_S(K)$.

**Step 4 (learning from review).** If $\ell>0$, $K'=(1-d)K+g[1-s+\ell(1-a)s]$ depends on $a$, and $V(K'(a,s))$ need not be supermodular, so the joint ordering does not follow from Topkis. Two partial results remain. For fixed $s$, $V(K'(a,s))$ is nonincreasing in $a$, so the long-horizon choice of $a$ is lower; for fixed $a$, it is nonincreasing in $s$, so the long-horizon choice of $s$ is lower. Section 6 of the paper reports the joint ordering numerically for $\ell\in\{0,0.5\}$.

**Step 5 (managerial tenure).** A manager who receives $U$ each period in the role and stays with probability $p$ solves $W(K)=\max\{U+\varrho pW(K')\}$; what successors do does not enter the manager's payoff. The equilibrium policy is the long-horizon policy at discount factor $\varrho p$. When $p=0$, or when knowledge is unobserved and treated as fixed, the policy is the short-horizon one, and Step 3 applies. $\blacksquare$

## B.5 Proposition 4 (the automation ratchet)

Uniform tasks, short-horizon organization.

**(i) Coverage under full delegation.** With $s=1$,
$$U(a,1;K)=G-\tfrac12\Lambda(a)-\tfrac12(1-\lambda a)H-\tfrac12(1-q)(1-a)D-C(a).$$
Using $\partial\Lambda/\partial a=-\Gamma=-(\Phi-\lambda H)$,
$$\frac{\partial U(a,1;K)}{\partial a}=\tfrac12(\Phi-\lambda H)+\tfrac12\lambda H+\tfrac12(1-q)D-C'(a)=\tfrac12R(K)-C'(a),\qquad R\equiv\Phi+(1-q)D.$$
$U(\cdot,1;K)$ is strictly concave, so the full-delegation coverage is $a^{\mathrm{sat}}(K)=\min\{1,(C')^{-1}(R(K)/2)\}$, nonincreasing in $K$ when $\Phi$ is.

**(ii) When the organization keeps delegating everything.** Let
$$W(K)=\max_{a:\Lambda(a,K)\le G}U(a,1;K)-\max_{a:\Lambda(a,K)>G}U\big(a,G/\Lambda(a,K);K\big).$$
The first term is the best payoff with full delegation, the second the best payoff with partial delegation (for $\Lambda>G$ the optimal share is $s=G/\Lambda$). The short-horizon organization delegates every task at $K$ iff $W(K)\ge0$.

**(iii) Dynamics.** Suppose $W(K)\ge0$ on $[K_\infty,K_0]$, where $K_0=g/d$ is the pre-adoption steady state and $K_\infty$ is defined below. Under full delegation, $K_{t+1}=T(K_t)\equiv(1-d)K_t+g\ell\,(1-a^{\mathrm{sat}}(K_t))$. $T$ is continuous and nondecreasing, since $1-a^{\mathrm{sat}}$ is nondecreasing in $K$. $T(K_0)=K_0-g+g\ell(1-a^{\mathrm{sat}}(K_0))<K_0$ because $\ell(1-a^{\mathrm{sat}})<1$. A nondecreasing map started above its largest fixed point below $K_0$ decreases monotonically to that fixed point, which we call $K_\infty$. Coverage $a_t=a^{\mathrm{sat}}(K_t)$ is then nondecreasing in $t$.

**(iv) Learning from review.** If $\ell=0$, $T(K)=(1-d)K$ and $K_\infty=0$. If $\ell>0$ and $a^{\mathrm{sat}}(0)<1$, then $T(0)=g\ell(1-a^{\mathrm{sat}}(0))>0$, so $0$ is not a fixed point and $K_\infty>0$. If $a^{\mathrm{sat}}(K)=1$ on $[0,K_0]$, then $T(K)=(1-d)K$ and $K_\infty=0$ whatever $\ell$ is. Because $T$ is nondecreasing in $\ell$, the largest fixed point below $K_0$ is nondecreasing in $\ell$ (Milgrom and Roberts 1994, Thm. 1). Every fixed point satisfies $K_\infty=g\ell(1-a^{\mathrm{sat}}(K_\infty))/d$, so the knowledge floor shrinks as coverage rises.

**(v) A sufficient condition for $W\ge0$.** Take the labor-only case ($D$ terms zero, $b=0$, $\eta$ constant, $\lambda=0$) and $C(a)=c_aa^2/2$. Then $\Lambda(a)=H[(\varphi-1)-\varphi a]$, $\Gamma=\varphi H$, and with $\hat a=\varphi H/(2c_a)$ and $\bar a=\min\{1,\hat a\}$, $U(a,1;K)=M-\tfrac12c_a(a-\hat a)^2$ for a constant $M$. For partial delegation,
$$U(a,G/\Lambda;K)=U(a,1;K)+\frac{(\Lambda(a)-G)^2}{2\Lambda(a)},$$
which follows from $G^2/(2\Lambda)-(G-\Lambda/2)=(\Lambda-G)^2/(2\Lambda)$. Suppose $\bar a\ge a_1$. For $a<a_1$, write $x=a_1-a$, so that $\Lambda(a)-G=\varphi Hx$ and $\Lambda(a)=G+\varphi Hx>\varphi Hx$. Then
$$U(\bar a,1)-U(a,G/\Lambda)\ \ge\ \tfrac12c_a\big[(\hat a-a)^2-(\hat a-\bar a)^2\big]-\tfrac12\varphi Hx\ \ge\ \tfrac12c_a(\bar a-a)^2-\tfrac12\varphi Hx,$$
using $(\hat a-a)^2-(\hat a-\bar a)^2=(\bar a-a)(2\hat a-\bar a-a)\ge(\bar a-a)^2$. With $\delta=\bar a-a_1$, the bound is nonnegative for all $x>0$ if $c_a(x+\delta)^2\ge\varphi Hx$; since $\min_{x>0}(x+\delta)^2/x=4\delta$, this holds whenever
$$\varphi H\le4c_a\big(\bar a-a_1\big).$$
In words: the organization keeps delegating everything when the coverage it would choose under full delegation exceeds the coverage needed for full delegation by a margin of $\varphi H/(4c_a)$. The condition is sufficient, not necessary. In the full model we compute $W(K)$ directly (Figure 3). $\blacksquare$

## B.6 Proposition A1 (coverage and model capability; uniform tasks)

With interior delegation, $\Pi^*(a)=G^2/(2\Lambda)$ is the value of delegation and $\partial\Pi^*/\partial a=G^2\Gamma/(2\Lambda^2)$, which increases in $G$. Using $\partial\Lambda/\partial\Phi=1-a$ and $\partial\Gamma/\partial\Phi=1$,
$$\frac{\partial^2\Pi^*}{\partial a\,\partial\Phi}=\frac{G^2\big[\Lambda-2(1-a)\Gamma\big]}{2\Lambda^3}=-\frac{G^2\big[(1-a)\Gamma+c-\lambda H-m\big]}{2\Lambda^3}<0$$
whenever the flip exists, so a more reliable agent (lower $\Phi$) raises the return to coverage. Under full delegation, $\Pi^*=G-\Lambda/2$ and $\partial\Pi^*/\partial a=\Gamma/2$, which does not depend on $G$ and rises with $\Phi$; a more reliable agent then lowers the return to coverage. The remaining terms of $\partial U/\partial a$, namely $\lambda H/2+(1-q)D/2-C'(a)$, do not depend on $\pi$ or $G$. $\blacksquare$

# Appendix C. Numerical methods

Knowledge lies on $[0,g/d]=[0,5]$ and is discretized on 251 points (501 for the fixed-coverage results); coverage and the delegated share on 101 points each. The value function is computed by value-function iteration with linear interpolation of $V$ in $K$, stopping when the sup-norm change falls below $10^{-9}$. The short-horizon policy uses the closed-form optimal share $s=\min\{1,G/\Lambda\}$ for each coverage level on a grid of 2,001 points. Long-run outcomes are averages over the last 20 of 400 simulated periods. Cost thresholds are found by bisection on $c_a\in[200,3000]$ (11 steps). Present values are computed over 300 periods at $\varrho$. The no-AI benchmark sets $s=0$ and chooses coverage optimally for human-authored work each period. Code: `model.py` and `analysis.py` in the replication package; every number in Section 6 is written to `results/main.json`.

The random-parameter exercise draws 40 parameter sets: $\chi\sim U[0.2,1]$, $\pi\sim U[0.4,0.8]$, $q\sim U[0.9,0.98]$, $\lambda\sim U[0,0.5]$, $D\sim U[2000,8000]$, $b\sim U[0,100]$, $G\sim U[50,200]$, $g\sim U[0.3,0.7]$ with $d=g/5$, and $\varrho\sim U[0.7,0.9]$.

# Appendices D–F

*[Carry over from the previous version: D (coverage as a durable stock, formerly C.4), E (tacitness tiers and the Jonckheere–Terpstra test on AIDev aggregates), F (construction of coverage from commit histories and selection into delegation). Add to F the newcomer comparison group of Section 8.3: pull requests by authors with no prior merged commit in the repository.]*
