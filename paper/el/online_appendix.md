---
title: "Online Appendix: Proofs"
subtitle: "Are Returns to AI Compute Self-Sustaining? A Calibrated Test with Benchmark Data"
---

Equation numbers without a prefix refer to the letter. In the law of motion, the own-capability exponent $a_{ii}$ is written $\phi_i$ below.

The proofs rely on one preliminary result. Lemma A1 shows that, in each of the three substitution regimes, the research input $F_i(K,L)$ behaves like a simple power of $L$ up to bounded factors. This is what allows the law of motion to be written in the near-linear form (S1).

**Lemma A1 (CES regimes).** *Fix $K>0$ and $L_0>0$, and drop the index $i$. There are constants $0<m\le M<\infty$ such that, for all $L\ge L_0$: (a) if $\sigma<1$, then $m\le F(K,L)\le M$; (b) if $\sigma=1$, then $F(K,L)=K^\gamma L^{1-\gamma}$; (c) if $\sigma>1$, then $mL\le F(K,L)\le ML$. Moreover, $F(K,x_1K)=K\,F(1,x_1)$.*

*Proof.* (a) With $\rho<0$, $\gamma K^\rho+(1-\gamma)L^\rho>\gamma K^\rho$, and raising both sides to the power $1/\rho<0$ reverses the inequality, so $F<\gamma^{1/\rho}K=:M$. Monotonicity in $L$ gives $F\ge F(K,L_0)=:m>0$. (c) With $\rho>0$, $F\ge(1-\gamma)^{1/\rho}L$. For $L\ge L_0$, $K^\rho\le(K/L_0)^\rho L^\rho$, so $F\le(\gamma(K/L_0)^\rho+1-\gamma)^{1/\rho}L$. Part (b) and the homogeneity statement are immediate. $\square$

In words, when compute and labor are complements, extra labor eventually adds nothing (case a); when they are substitutes, the research input grows in proportion to labor (case c); the Cobb–Douglas case lies in between. Because every $\dot x_i>0$, $x_1$ never decreases along a solution, so Lemma A1 applies with $L_0=x_1(0)K$. Substituting into the law of motion $\dot x_i=\theta_i\prod_jx_j^{a_{ij}}F_i(K,L)^{\lambda_i}$ gives
$$\dot u_i=\theta_i\,\psi_i(t)\,K^{\lambda_i}\exp\big(((\bar A-I)u)_i\big),\tag{S1}$$
with $\psi_i(t)\in[m_i,M_i]$.

**Proof of Proposition 1(i).** The idea is to follow a single summary of the capability vector, a weighted average of log capabilities, and to show that it satisfies a scalar inequality whose solution either explodes or grows only logarithmically. Choose units so that $x(0)\ge\mathbf 1$.

(i) Normalize the left Perron vector $w>0$ so that $\sum_iw_i=1$ and $w^\top\bar A=\rho w^\top$, and set $v=w\cdot u$. By (S1) and Jensen's inequality for the convex exponential,
$$\dot v=\sum_iw_i\theta_i\psi_iK^{\lambda_i}e^{((\bar A-I)u)_i}\ \ge\ c\,\exp\Big(\sum_iw_i((\bar A-I)u)_i\Big)=c\,e^{(\rho-1)v},$$
with $c=\min_i\theta_im_iK^{\lambda_i}$. Comparison with $\dot y=c\,e^{(\rho-1)y}$, $y(0)=v(0)$, shows that $v$ diverges no later than $t^*=e^{-(\rho-1)v(0)}/(c(\rho-1))$.

(ii) Let $r>0$ be the right Perron vector, $\bar Ar=\rho r$, and let $\mu(t)=\max_iu_i(t)/r_i\ge0$. At an index $i$ attaining the maximum, $u\le\mu r$ and $\bar A\ge0$ give $((\bar A-I)u)_i\le\mu\rho r_i-\mu r_i=-(1-\rho)\mu r_i$. Hence the upper Dini derivative satisfies $D^+\mu\le Ce^{-k\mu}$, with $C=\max_i\theta_iM_iK^{\lambda_i}/r_i$ and $k=(1-\rho)\min_ir_i>0$. Integrating, $e^{k\mu(t)}\le e^{k\mu(0)}+kCt$, so $u_i\le r_i\mu=O(\ln t)$ and $x_i=O(t^{r_i/k})$. $\square$

For irreducible systems without the labor channel, Davidson et al. (2026, Proposition 1) show that every component diverges at the same finite time and that the boundary case $\rho=1$ is bounded by double-exponential growth. Our proof of part (i) is shorter but establishes divergence of the weighted mean only.

**Proof of Proposition 1(ii).** The idea is to switch on the labor channel gradually, multiplying it by $\tau\in[0,1]$, and to locate the value of $\tau$ at which the spectral radius crosses one. Let $b=\lambda\circ s\ge0$. By the matrix determinant lemma, $\det(I-A-\tau be_1^\top)=\det(I-A)(1-\tau\Gamma)$, and $\det(I-A)>0$ because $I-A$ is a nonsingular M-matrix (Berman and Plemmons 1994). The map $\tau\mapsto\rho(A+\tau be_1^\top)$ is continuous and non-decreasing on $[0,1]$ and starts below one. Because the spectral radius of a non-negative matrix is an eigenvalue, it can reach one only where the determinant vanishes, that is, at $\tau=1/\Gamma$. If $\Gamma<1$, this point lies outside $[0,1]$, so $\rho(\bar A)<1$. If $\Gamma>1$, then $\rho=1$ at $\tau=1/\Gamma<1$, and strict monotonicity of the spectral radius for irreducible matrices gives $\rho(\bar A)>1$. $\square$

**Remark A1 (relation to Davidson et al. 2026).** With exogenous labor ($b=0$), the normalized matrix of Davidson et al. (2026) is $F=D^{-1}(A-\operatorname{diag}A)$ with $D=\operatorname{diag}(1-\phi_i)$. For $\phi_i<1$, the regular splitting $I-A=D-(A-\operatorname{diag}A)$ gives $\rho(A)<1\iff\rho(F)<1$ (Varga 2000, regular-splitting theorem). The two criteria therefore coincide, and our framework reduces to theirs when the artifact does not supply its own labor.

**Proof of Proposition 1(iii).** Equation (1) follows from taking logs of (S1), with $\varepsilon_i=\ln(\psi_i/\bar\psi_i)$ bounded; under exponential compute growth, $\lambda_i\ln K(t)=\lambda_i\ln K_0+\lambda_i\kappa t$. When $\sigma_i<1$, or once $x_1$ is large, $\psi_i$ is asymptotically constant. For the invariance statement, write the observed score as $\vartheta_j=(u_j-o_j)/\varsigma_j$, with an unknown offset $o_j$ and scale $\varsigma_j>0$. Then (1) holds in $\vartheta$ with slope matrix $(\bar A-I)S$, $S=\operatorname{diag}(\varsigma)$, and the offsets are absorbed in the intercepts. A Metzler matrix $B$ is Hurwitz if and only if there exists $v>0$ with $Bv<0$ (Berman and Plemmons 1994). If $Bv<0$, then $(BS)(S^{-1}v)=Bv<0$ with $S^{-1}v>0$, so $BS$ is Hurwitz; the converse is symmetric. For a Metzler matrix with all diagonal entries above $-1$, $\bar A=I+B\ge0$ and $\rho(\bar A)=1+\alpha(B)$, where $\alpha$ denotes the spectral abscissa. Rescaling scores therefore cannot move the criterion from one side of the threshold to the other. $\square$

# References

Berman, A., Plemmons, R.J., 1994. Nonnegative Matrices in the Mathematical Sciences. SIAM, Philadelphia.

Davidson, T., Halperin, B., Houlden, T., Korinek, A., 2026. When does automating AI research produce explosive growth? Feedback loops in innovation networks. NBER Working Paper 35155.

Varga, R.S., 2000. Matrix Iterative Analysis, 2nd ed. Springer, Berlin.
