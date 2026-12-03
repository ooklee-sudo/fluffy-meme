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

# Appendix D. Test Coverage as a Durable Stock

**Setup.** Coverage is now a stock $A$ that decays at rate $\delta_A=0.2$ per period unless rebuilt. Each period the organization chooses the coverage in use, $a'$. Raising it above $(1-\delta_A)A$ costs $c_b$ per unit, which is sunk; keeping the tests in use valid costs $c_aa'^2/2$, as in the baseline. The long-horizon organization solves a dynamic program in $(K,A)$. The short-horizon organization values the coverage stock correctly but treats knowledge as fixed: at each $K$ it solves the dynamic program in $A$ alone. Both start from pre-adoption knowledge ($K_0=5$) and from the coverage an organization that does not use AI would hold in the long run. Grids: 51 points for $K$, $A$, $a'$ and $s$. Code: `durable.py`; output: `results/durable.json`.

**Table D1. Durable coverage: cost thresholds for long-run full delegation and long-run outcomes**

| Build cost $c_b$ | Threshold, short horizon | Threshold, long horizon | $c_a=650$: short ($K$, $a$, $s$) | $c_a=650$: long ($K$, $a$, $s$) | $c_a=1000$: short | $c_a=1000$: long |
|---|---|---|---|---|---|---|
| 0 | 684 | 575 | 0.00, 1.00, 1.00 | 3.40, 0.28, 0.32 | 3.05, 0.20, 0.40 | 3.60, 0.18, 0.28 |
| 100 | 602 | 509 | 2.90, 0.26, 0.42 | 3.55, 0.22, 0.30 | 3.15, 0.16, 0.38 | 3.70, 0.14, 0.26 |
| 300 | 438 | 372 | 3.25, 0.12, 0.36 | 3.70, 0.10, 0.26 | 3.30, 0.08, 0.34 | 3.80, 0.06, 0.24 |
| 600 | none | none | 3.45, 0.00, 0.32 | 3.85, 0.00, 0.24 | 3.45, 0.00, 0.32 | 3.85, 0.00, 0.24 |
| 1,000 | none | none | 3.45, 0.00, 0.32 | 3.85, 0.00, 0.24 | 3.45, 0.00, 0.32 | 3.85, 0.00, 0.24 |

*Notes.* "None": no full delegation in the long run for any $c_a\ge200$. With $c_b=0$ the model reduces to the baseline (thresholds 685 and 571 on the finer grid of Section 7).

**Findings.** In every case, the long-horizon organization ends with no more coverage, less delegation, and more knowledge than the short-horizon organization, so the ordering of Proposition 3 survives the extra reason a long-horizon organization has to build durable tests. A region in which only the short-horizon organization ends in full delegation remains at build costs up to 300; its width shrinks from 109 to 66 as the build cost rises. At build costs of 600 or more, neither organization builds coverage, which removes the ratchet along with the gains from delegation that coverage would make possible.

# Appendix E. Pull-Request Evidence (Section 8.2)

**Data.** AIDev-pop, release v3 (Li et al. 2026; https://huggingface.co/datasets/hao-li/AIDev, tag `v3`): 33,596 agent-authored pull requests from five agents in 2,807 repositories with more than 100 stars, the 6,618 human-authored pull requests from the same repositories, the task-type labels (`pr_task_type`, `human_pr_task_type`), and the commit file lists (`pr_commit_details`). We keep closed pull requests and drop the types *revert* and *other*. This leaves 31,240 agent and 6,041 human pull requests. Merged means a non-missing merge timestamp.

**Tiers.** Low: *docs*, *style*. Middle: *test*, *build*, *ci*, *chore*. High: *feat*, *fix*, *refactor*, *perf*. The tiers were assigned on the theoretical grounds given in Section 8.2, but after the category-level merge rates had been published and inspected, so they are not a blind assignment.

**Table E1. Merge rates (percent) by author and tier, closed pull requests (n in parentheses)**

| Author | Low | Middle | High |
|---|---|---|---|
| OpenAI Codex | 94.0 (2,637) | 87.0 (3,018) | 84.1 (15,326) |
| Cursor | 81.1 (206) | 77.3 (128) | 73.2 (1,005) |
| Claude Code | 75.0 (32) | 82.8 (29) | 69.9 (319) |
| Devin | 72.5 (633) | 56.8 (512) | 52.3 (3,519) |
| GitHub Copilot | 68.8 (413) | 51.8 (421) | 53.7 (3,042) |
| All agents | 87.0 (3,921) | 79.3 (4,108) | 74.7 (23,211) |
| Human authors | 87.2 (516) | 79.0 (1,682) | 84.3 (3,843) |

**Estimation.** Linear probability models of the merge indicator, standard errors clustered by repository.

| Specification | Coefficient | Estimate | s.e. | $p$ | N (repositories) |
|---|---|---|---|---|---|
| Agents; agent FE, log lines changed | Tier | −0.048 | 0.010 | <0.001 | 30,811 (2,323) |
| Agents; + repository FE | Tier | −0.029 | 0.011 | 0.006 | 30,811 (2,323) |
| Agents and humans, same repositories; repository FE | Agent × Tier | −0.073 | 0.019 | <0.001 | 14,771 (764) |
| Agents; agent FE, log lines; proxy centered | Tier × Proxy | 0.065 | 0.041 | 0.117 | 29,959 (1,471) |
| Agents; + repository FE | Tier × Proxy | −0.003 | 0.027 | 0.903 | 29,959 (1,471) |
| Agents and humans; repository FE | Agent × Tier × Proxy | 0.049 | 0.066 | 0.454 | 14,538 (756) |

The test-infrastructure proxy is the share of the repository's *other* agent pull requests (leave-one-out) that modify an existing test file, identified by path (`test/`, `tests/`, `__tests__/`, `spec/`, `test_*`, `*_test.*`, `*.test.*`, `*.spec.*`, `*Test.java`, `*Tests.cs`) and file status `modified`. It has mean 0.34 and standard deviation 0.23. For human pull requests, the repository mean is used.

**Agent-level ordering test.** A one-sided Jonckheere–Terpstra test on the 15 agent-by-tier merge rates gives $S=19$ and a permutation $p$-value of 0.18. Differences in merge rates across agents are large relative to differences across tiers, so the cell-level test has little power. The pull-request-level regressions above, which absorb agent differences with fixed effects, are the relevant evidence.

**Limitations.** (1) Acceptance is not net value; a merged change can still carry escaped defects or debt. (2) Size controls are unavailable for human pull requests. (3) Which tasks are given to agents is itself a choice, which is the selection the model describes; the estimates are descriptive. (4) The proxy measures testing activity, not coverage. Code: `empirics/aidev_test.py`; output: `results/aidev_results.json`.

# Appendix F. A Design for Testing the Reversal and the Role of Cheap Iteration

**Coverage.** For each repository and month, reconstruct the test suite from the repository's history at the start of the month: the number of test files and test functions, the presence of continuous integration configuration that runs them, and, where a coverage report is committed or published by CI, line coverage. The preferred measure is line coverage of the files a pull request changes, which matches the model's $a$ more closely than repository-wide coverage. Because coverage is measured before the pull request, it is predetermined with respect to the pull request's outcome.

**Author groups.** Owners: the repository owner and members with merge rights. Established contributors: authors with at least one merged pull request in the repository in the preceding 12 months. Newcomers: authors with no earlier merged pull request in the repository. Agents: pull requests opened by agent accounts or labeled as agent-authored. Newcomers and agents both write code their reviewers did not write; they differ in the cost of iterating against failing checks.

**Prediction for iteration.** Within pull requests that fail CI at least once, agents should push more fix-up commits and are less likely to abandon the pull request than newcomers; the difference should be largest in the high tier and in repositories with high coverage. This is the mechanism behind $\beta_{2,\text{agent}}>\beta_{2,\text{new}}$.

**Selection.** Delegation is endogenous; the model predicts which tasks are delegated. Three refinements address this. First, condition on the issue that triggered the pull request (issue fixed effects where several authors attempt the same issue). Second, use variation in agent availability across repositories over time, such as a repository first enabling an agent integration, as an instrument for the agent share. Third, report bounds that allow selection on unobserved difficulty within tier.

# Appendix G. Calibration (Section 7.6)

Measure time in units of the explicit work $h_0$ and let $\rho=h(K)/h_0$. In the model's labor terms, the time for the unaided workflow is $1+\rho\theta(1-\lambda a)$ and the time for the delegated workflow is $\sigma+(1-a)\theta\varphi\rho$, where $\sigma$ is steering time relative to $h_0$.

*Peng et al. (2023).* A small new task with a supplied test suite has $\theta\approx0$, so the 56 percent speedup gives $\sigma=0.44$.

*Becker et al. (2025).* A time ratio of 1.19 gives
$$\varphi=\frac{1.19\,[1+\rho\theta(1-\lambda a)]-\sigma}{(1-a)\theta\rho}.$$
With $\lambda=0.3$ and $\theta\in[0.5,0.8]$, $a\in[0,0.3]$, $\rho\in[1,3]$ (a $7\times7\times9$ grid), the implied $\varphi$ ranges from 1.50 to 3.69 with median 2.08. At the midpoint ($\theta=0.65$, $a=0.15$, $\rho=2$), the baseline $\varphi=1.83$ predicts a time ratio of 1.10.

*Ratchet region across $\varphi$.* Raising the review premium $\chi$ raises $\varphi$ one for one. The cost thresholds below which each organization ends in full delegation (pre-adoption knowledge, coarse grid) are:

| $\chi$ | $\varphi$ | Short horizon | Long horizon | Width of region |
|---|---|---|---|---|
| 0.5 | 1.74–1.84 | 686 | 571 | 114 |
| 1.0 | 2.24–2.34 | 598 | 548 | 50 |
| 1.5 | 2.74–2.84 | 560 | 537 | 23 |
| 2.0 | 3.24–3.34 | 545 | 533 | 11 |
| 2.4 | 3.64–3.74 | 541 | 529 | 11 |

Code: `calibration.py`; output: `results/calibration.json`.

# References for the Online Appendix

Becker J, Rush N, Barnes E, Rein D (2025) Measuring the impact of early-2025 AI on experienced open-source developer productivity. Preprint, arXiv:2507.09089.

Jonckheere AR (1954) A distribution-free k-sample test against ordered alternatives. *Biometrika* 41(1/2):133–145.

Li H, Zhang H, Hassan AE (2026) AIDev: Studying AI coding agents on GitHub. *Proc. 23rd Internat. Conf. Mining Software Repositories*.

Milgrom P, Roberts J (1994) Comparing equilibria. *Amer. Econom. Rev.* 84(3):441–459.

Milgrom P, Shannon C (1994) Monotone comparative statics. *Econometrica* 62(1):157–180.

Peng S, Kalliamvakou E, Cihon P, Demirer M (2023) The impact of AI on developer productivity: Evidence from GitHub Copilot. Preprint, arXiv:2302.06590.

Stokey NL, Lucas RE Jr, Prescott EC (1989) *Recursive Methods in Economic Dynamics* (Harvard University Press, Cambridge, MA).

Topkis DM (1998) *Supermodularity and Complementarity* (Princeton University Press, Princeton, NJ).
