---
title: "Cheap to Write, Costly to Trust: AI Coding Agents, Automated Testing, and the Erosion of Maintenance Expertise"
---

**Abstract.** Studies of AI coding tools disagree on whether they make software maintenance cheaper. Controlled experiments report gains of 26 to 56 percent, while a randomized trial with experienced maintainers found a 19 percent slowdown. We develop a model built on one observation about authorship. A developer who writes a change satisfies most of the system's unwritten requirements while writing it, whereas a reviewer of agent-written code has to work out, after the fact, whether those requirements were met. Automated tests take over part of this work, and they take over more of it for an agent, which can rerun a failing test at almost no cost, than for a person, who has to understand what the test demands. Three results follow. First, test coverage reverses the usual advice about which tasks to give an agent, but the reversal only matters for organizations that keep some work in human hands to preserve expertise; an organization that maximizes current throughput hands over everything before the reversal occurs. Second, the reversal and a self-reinforcing slide into full automation both depend on the agent's near-zero cost of iterating against tests and on cheap code generation. Delegating work to human developers who do not know the codebase, at the in-house wage, erodes in-house knowledge too but produces neither. Third, an organization that values its future expertise should build less test coverage than one that maximizes current throughput, and when coverage is cheap, learning from code review cannot stop the slide. In data on 33,596 pull requests from five coding agents, acceptance of agent-written changes falls with tacitness, both absolutely and relative to human-written changes in the same repositories. We propose tests of the model's distinctive predictions, including a comparison of agent-authored and newcomer-authored pull requests.

**Keywords:** generative AI; AI coding agents; software maintenance; automated testing; human–AI delegation; deskilling; IT value; analytical modeling

# 1. Introduction

Most of what an information system costs is spent after it goes live. Maintenance has long been put at 50 to 80 percent of lifecycle cost (Boehm 1981; Lientz and Swanson 1980), and IS research has studied it as an economic problem shaped by complexity, scale, and accumulated design shortcuts (Banker et al. 1993; Banker and Slaughter 1997; Ramasubbu and Kemerer 2016). Large language models (LLMs) that write code could change these costs substantially. The evidence so far points in different directions. Developers using an AI pair programmer finished a small, well-specified task about 56 percent faster (Peng et al. 2023), and field experiments with 4,867 developers at three firms found 26 percent more completed tasks (Cui et al. 2025). Yet in a randomized trial with experienced open-source maintainers working in repositories they knew well, AI tools increased completion time by 19 percent, even though participants believed they had been sped up by 20 percent (Becker et al. 2025). Projects that adopted an AI coding agent gained velocity mostly in the first months, while code complexity kept rising (He et al. 2026).

These differences are usually described rather than explained. Work on the "jagged frontier" (Dell'Acqua et al. 2023) and on novices gaining most (Brynjolfsson et al. 2025) shows that effects vary, but it does not say which features of a task, a codebase, or an organization decide whether the effect is positive. It also does not address how today's delegation decisions shape the expertise that tomorrow's decisions rely on. This paper offers an account of both.

The account starts from a simple asymmetry. When engineers write a change themselves, they meet many requirements that appear nowhere in the ticket: behavioral contracts other components rely on, performance limits, security constraints, conventions learned from past incidents. They meet them because the same knowledge that produces the code also checks it. When an agent writes the change, this checking is separated from writing and has to be done by a reviewer, on code the reviewer did not write. Automated tests absorb part of that burden. They absorb more of it for an agent than for a person: an agent can rerun a failing test hundreds of times at the cost of inference, whereas an engineer still has to understand what the test is checking before the code will pass. We build a model of maintenance delegation around this asymmetry and add one dynamic element. Engineers learn the system mainly by working on it, and what they know determines how cheaply and reliably they can review.

An obvious objection is that some of this is familiar. That better tests make delegation more attractive is a complementarity argument, and that automation can erode the skills needed to supervise it goes back at least to Bainbridge (1983). We take the objection seriously and organize the paper around three results that, in our view, do not follow from either idea alone.

The first concerns which tasks to give an agent. The common advice is to delegate work whose success criteria are explicit and easy to check. The model confirms this advice for poorly tested systems and shows that it reverses once tests enforce enough of the unwritten requirements. At that point, the tasks that are hardest for a person to write correctly are the most valuable to delegate, because the agent can iterate against the tests. The reversal has a limited reach, however. An organization that judges delegation by current throughput delegates every task before the ranking reverses, so the reversal never changes what it does. The reversal matters only for an organization that keeps some maintenance in human hands because hands-on work builds expertise, and only when the value of that expertise per task exceeds the time the agent saves on routine work. For such an organization, the reversal implies that the work to keep in house in a well-tested system is the simple work, not the hard work. This is a prescription about apprenticeship, and the model says precisely when it applies.

The second result identifies what is specific to AI agents. Handing a change to a developer who does not know the codebase also separates checking from writing, and in-house knowledge erodes when work is outsourced (Chang and Gurbaxani 2012). We show that a delegate of this kind, paid at the in-house wage, produces neither the reversal nor the slide into full automation that we describe below. Both depend on two properties that human delegates lack: code generation that is cheap relative to in-house authoring, and a near-zero cost of satisfying a requirement once a test enforces it. The tendency of short-horizon organizations to over-delegate, by contrast, holds for any delegate. The comparison yields a test that does not rely on the model's functional forms. In the same repositories, the gap between agent-authored and owner-authored changes should depend on test coverage in a way that the gap between newcomer-authored and owner-authored changes does not.

The third result concerns investment in testing. The IT-value literature advises firms to build the complements that make a technology productive (Brynjolfsson and Hitt 2000; Brynjolfsson et al. 2021). In the model, test coverage is such a complement, but it is also what makes full delegation attractive, and full delegation stops the hands-on work through which engineers learn. An organization that values its future expertise therefore holds less test coverage, not more, than one that maximizes current throughput. When coverage is cheap, a short-horizon organization keeps raising it as knowledge declines, because less knowledgeable reviewers make review more expensive and coverage substitutes for review. We characterize when this ratchet occurs. Learning from reviewing agent-written code slows it, but because coverage also removes the review through which that learning happens, review-based learning cannot stop the ratchet when coverage is cheap enough to approach completeness.

The paper makes three contributions. To research on IT value and complementarity, it identifies a complement that a firm can rationally over-accumulate, and explains why the over-accumulation is the expected behavior of managers with short tenure. To research on maintenance economics, it shows how maintenance costs are determined once writing code is nearly free: by how much of a change's correctness is tacit, how much of it tests enforce, and what reviewers know. To research on human–AI delegation (Baird and Maruping 2021; Fügener et al. 2021), it pins down which consequences of delegation depend on the delegate being an AI agent.

Section 2 reviews related work. Section 3 presents the model. Section 4 studies which tasks to delegate, Section 5 compares agents with human delegates, and Section 6 analyzes horizons, test investment, and the ratchet. Section 7 reports magnitudes, Section 8 relates the results to evidence and proposes tests, and Section 9 discusses implications and limitations. Step-by-step proofs, numerical methods, and replication code are in the online appendix.

# 2. Related Literature

**Maintenance economics.** Swanson (1976) divided maintenance into corrective, adaptive, and perfective work. These categories differ in how precisely a correct result can be specified, which is the property at the center of our model. IS research has shown that maintenance effort rises with structural complexity (Banker et al. 1993; Kemerer 1995) and exhibits scale economies when similar changes are batched (Banker and Slaughter 1997). A related stream treats expedient design choices as technical debt that is repaid through higher future cost (Cunningham 1992; Kruchten et al. 2012; Ramasubbu and Kemerer 2016; Woodard et al. 2013). In this work, the cost of writing code is the main driver of maintenance cost. When writing becomes cheap, the cost of establishing that a change is correct takes its place.

**Delegation and complementarity.** Task-based models of automation hold that technologies substitute for labor in some tasks and complement it in others (Acemoglu and Restrepo 2019; Autor 2015). AI has been described as cheap prediction that raises the value of complementary judgment (Agrawal et al. 2019), and the allocation of decisions between people and AI depends on how human effort responds (Athey et al. 2020). The IT-value literature emphasizes that returns depend on complementary organizational investments (Brynjolfsson and Hitt 2000; Milgrom and Roberts 1990), and the productivity J-curve attributes delayed gains to intangibles that must first be built (Brynjolfsson et al. 2021). In IS, Baird and Maruping (2021) theorize delegation to agentic IS artifacts and argue that delegation depends on, and in turn reshapes, the endowments of both the artifact and the human. Empirically, people working with AI can lose distinctive knowledge (Fügener et al. 2021), professionals struggle to integrate opaque outputs into consequential judgments (Lebovitz et al. 2022), and generative AI produces large but uneven gains (Dell'Acqua et al. 2023; Noy and Zhang 2023).

**Automation, deskilling, and outsourcing.** Skills are acquired largely through practice (Arrow 1962), and automation that removes practice can erode the skills needed to supervise it (Bainbridge 1983). Recent experimental evidence documents this effect for AI-assisted coding, with the largest deficit in debugging (Shen and Tamkin 2026). When skills are portable, firms underinvest in training because they cannot capture its returns (Acemoglu and Pischke 1998; Becker 1964). The IT outsourcing literature shows that moving work to external developers raises coordination and knowledge-transfer costs that grow with the tacit, system-specific content of the work (Dibbern et al. 2008), and that the productivity effects of outsourcing depend on how knowledge is transferred (Chang and Gurbaxani 2012). We draw on this literature in Section 5, where we ask which of our results would also hold if the delegate were a human developer unfamiliar with the system.

Our model connects these streams. Delegation determines how much engineers practice, practice determines what reviewers know, and what reviewers know determines the cost of trusting delegated work. Testing infrastructure enters at each step.

# 3. Model

## 3.1 Tasks, tests, and knowledge

Each period an organization performs a unit mass of maintenance tasks. A task must satisfy a unit mass of correctness requirements, of which a share $\theta\in[0,1]$ is *tacit*: the requirement is not stated in the task description or visible in the code being changed. Examples include contracts other components depend on, performance expectations, and conventions that exist because of past incidents. The remaining requirements are explicit and cost little to meet whoever writes the code. Tasks are distributed with density $f(\theta)>0$ and mean $\bar\theta$.

The organization maintains *test coverage* $a\in[0,1]$, the share of tacit requirements enforced by automated checks such as tests, type systems, and continuous integration. A requirement that a test enforces is explicit to a machine, though it may remain tacit to a person reading the ticket. Maintaining coverage $a$ costs $C(a)$ per period, with $C(0)=0$, $C'>0$, and $C''>0$; most of this cost goes to keeping tests valid as the system changes. Online Appendix D treats coverage as a durable stock instead.

Engineers' knowledge of the system is $K\ge0$. Authoring one unit of tacit requirements costs $H(K)$, with $H'(K)<0$.

## 3.2 Writing a change versus delegating it

*Writing in house.* The engineer satisfies each tacit requirement with probability $q$. For requirements that tests enforce, fast feedback saves a share $\lambda<1$ of the effort; the saving is incomplete because the engineer still has to understand what a requirement demands to write code that passes. Violations of enforced requirements are caught by the tests. Each violation of an unenforced requirement reaches production and costs $D$.

*Delegating to an agent.* Delegation saves $G$ on the explicit part of the task, net of the time spent prompting and steering and of inference cost. The agent satisfies each tacit requirement with probability $\pi$. For requirements that tests enforce, it reruns until the tests pass, at cost $m$ per requirement; for an agent, $m$ is close to zero. For the $(1-a)\theta$ unenforced requirements, a reviewer has to work out how unfamiliar code handles each one. This costs $(1+\chi)H(K)$ per requirement, where $\chi\ge0$ captures the extra effort of reading code one did not write. The reviewer catches a violation with probability $\eta(K)$, which rises with knowledge, and repairs it at cost $H(K)$. Delegated changes also add technical debt $b$ per unit of tacit requirements.

Two composite terms summarize the comparison. The *review burden* per unenforced tacit requirement is
$$\Phi(K)=\big[1+\chi+(1-\pi)\eta(K)\big]H(K)+\big[(1-\pi)(1-\eta(K))-(1-q)\big]D, \qquad(1)$$
the review and repair effort plus the extra expected defect cost relative to writing the change in house. Delegation saves authoring effort $c(K)=H(K)-b$ per unit of tacit requirements, net of debt.

**Lemma 1.** *The value of delegating task $\theta$, relative to writing it in house, is*
$$\Delta V(\theta)=G-\Lambda\,\theta,\qquad \Lambda=(\Phi-c)-\Gamma a,\qquad \Gamma=\Phi-\lambda H-m. \qquad(2)$$

The intercept $G$ is the saving on routine work. The slope $\Lambda$ is the net cost of delegating tacit requirements. Without tests ($a=0$), it equals the review burden minus the authoring saving. Each unit of coverage lowers the slope by $\Gamma$: the review burden disappears on the newly enforced requirements, but the in-house author would also have saved $\lambda H$ there, and the delegate pays $m$. We assume $\Phi$, $c$, and $\Gamma$ are positive.

## 3.3 Dynamics and horizons

Each period the organization chooses coverage $a$ and a delegated share $s$. For any $s$ it delegates the $s$ tasks with the highest $\Delta V$. Writing $\mathcal D(s)$ for that set, its period payoff, up to a constant, is
$$U(a,s;K)=\int_{\mathcal D(s)}\Delta V(\theta)f(\theta)\,d\theta-(1-\lambda a)H\bar\theta-(1-q)(1-a)D\bar\theta-C(a). \qquad(3)$$
The first term is the value of delegation; the next two are the authoring and defect costs if every task were written in house.

Engineers learn by doing the work, and knowledge depreciates through turnover and system change:
$$K_{t+1}=(1-d)K_t+g\big[(1-s_t)+\ell(1-a_t)s_t\big]. \qquad(4)$$
Each task written in house adds $g$. Each delegated task adds $g\ell(1-a)$, because reviewers learn something from checking the requirements that tests do not enforce; $\ell\in[0,1]$ measures how much reviewing teaches relative to writing. The baseline sets $\ell=0$, and Section 6.3 studies $\ell>0$.

A *long-horizon* organization takes into account how delegation affects future knowledge and solves
$$V(K)=\max_{a,s}\big\{U(a,s;K)+\varrho V(K')\big\}. \qquad(5)$$
A *short-horizon* organization chooses $(a,s)$ to maximize $U$ given current knowledge, as when AI tools are evaluated by this quarter's output. Proposition 3 shows that this is how a manager who is rewarded on throughput and expects to move on will behave. Figure 1 summarizes the structure of the model.

![Figure 1. Structure of the model. Tacitness, coverage, and the agent's costs determine delegation; delegation reduces practice and therefore knowledge; lower knowledge raises the review burden, which raises both the net cost of delegating tacit work and the return to coverage.](../results/fig1_structure.png)

# 4. Which Tasks to Delegate

Because the slope in (2) falls linearly with coverage, it changes sign at most once. Define the *reversal point* and the *full-delegation point*
$$a^\dagger=\frac{\Phi-c}{\Gamma},\qquad a_1=\frac{\Phi-c-G}{\Gamma}. \qquad(6)$$

**Proposition 1 (which tasks to delegate).** *Suppose $\Phi>c$ and $G>0$.*
*(i) Below $a^\dagger$, the value of delegation falls with tacitness and an organization delegates the least tacit tasks first; above $a^\dagger$, the ranking reverses.*
*(ii) The reversal occurs at some $a<1$ if and only if $m+b<(1-\lambda)H$. The reversal point falls as the agent becomes more reliable and rises with the review premium $\chi$ and with the share $\lambda$ of authoring effort that tests save.*
*(iii) A short-horizon organization delegates every task once $a\ge a_1$, and $a_1<a^\dagger$. The reversal therefore never changes its decisions.*
*(iv) Let $\omega=\varrho g V'(K')$ be the value of the knowledge that one more task done in house creates. A long-horizon organization delegates task $\theta$ if and only if $\Delta V(\theta)\ge\omega$. Above $a^\dagger$ it keeps the least tacit tasks in house, and it keeps some tasks in house at all if and only if $\omega>G$.*

Part (i) recovers the familiar pattern in poorly tested systems and shows that it is a property of the test environment rather than of the technology. When tests enforce most tacit requirements, the tasks that cost a person the most to write correctly are the ones where an agent saves the most, because it can iterate against the tests. Part (ii) shows that this does not require tests to help only the agent; it requires only that tests help the agent more.

Parts (iii) and (iv) say who acts on the reversal. A short-horizon organization delegates a task whenever doing so saves money today. Since every task saves at least $G$ at the reversal point, all tasks are delegated before it is reached. In the baseline of Section 7, the reversal point is 0.67 when knowledge is exhausted and 0.78 at full knowledge, while the full-delegation point is 0.62 and 0.46. A long-horizon organization sets a positive price $\omega$ on each delegated task, the expertise it forgoes. If that price exceeds the saving on routine work, the organization keeps some tasks in house even beyond the reversal point, and the reversal tells it which ones: the simple tasks, where an agent's ability to iterate against tests saves the least.

This result narrows a common piece of routing advice. "Route by verifiability" is advice about which tasks to keep in house, not about which tasks to automate. It is relevant only to organizations that keep work in house for reasons current throughput does not capture, such as building expertise, limited review capacity, or a policy of reserving work for junior engineers. Section 7.1 shows that the condition $\omega>G$ holds in the baseline once coverage is high enough to put the organization past the reversal point. Section 7.1 also shows that an organization that sets coverage with delegation in mind does not choose to be in this region. The reversal is therefore most relevant when coverage is high for other reasons: an inherited test suite, safety or regulatory requirements, or tests built for human-authored work.

# 5. What Is Specific to AI Agents

Suppose a team hands a change to a human developer who does not know the codebase. Review then also has to reconstruct how the code handles the tacit requirements, and the team's own engineers also lose practice. What, then, depends on the delegate being an AI agent? In the model, a delegate is described by two numbers: the saving $G$ on routine work and the cost $m$ of satisfying a requirement that a test enforces.

**Proposition 2 (agents versus unfamiliar human developers).**
*(i) The ranking of tasks reverses at some coverage level if and only if $m<(1-\lambda)H-b$.*
*(ii) Some coverage level leads a short-horizon organization to delegate every task if and only if $m\le G+(1-\lambda)H-b$.*
*(iii) A human developer with no more knowledge of the system than the in-house engineers, paid at least the in-house wage, has $G\le0$ and $m\ge(1-\lambda)H$. Delegating to such a developer produces neither the reversal nor full delegation, and therefore no ratchet (Proposition 4).*
*(iv) The ordering in Proposition 3, under which short-horizon organizations delegate more and build more coverage, holds for any delegate.*

The proposition separates two properties of AI agents. Cheap generation makes $G$ large. Cheap iteration makes $m$ small, because the agent pays for rerunning a failing test with compute, whereas a person pays with the time it takes to understand the requirement the test encodes. Proposition 2 shows that cheap iteration alone produces the reversal, and that the two properties together make full delegation, and with it the ratchet, attainable.

The proposition also marks what is not new. That short-horizon decision makers over-delegate and run down in-house expertise holds for any delegate, as the outsourcing and training literatures would lead one to expect. What AI agents add is the escalation: once tests are good enough that the agent can be trusted with everything, eroding knowledge makes review more expensive, which raises the return to tests, which keeps everything delegated. A human contractor at the in-house wage never makes full delegation worthwhile in the first place.

Proposition 2 suggests a test that does not depend on the model's functional forms. In open-source repositories, changes are proposed by owners, by newcomers who do not know the codebase, and increasingly by agents. A newcomer whose change fails continuous integration must understand the failing check to fix it, and many give up; an agent reruns it. If our account is right, coverage should change how acceptance varies with tacitness for agent-authored changes, relative to owner-authored ones, but much less for newcomer-authored changes. Section 8.3 states the specification.

# 6. Horizons, Test Investment, and the Ratchet

## 6.1 Long-horizon organizations build less coverage

**Proposition 3 (horizons).** *Let $\ell=0$ and let $\Phi$ be nonincreasing in $K$. For any task distribution and convex cost of coverage, at every level of knowledge, the set of optimal choices $(a,s)$ of a long-horizon organization is lower in the strong set order than that of a short-horizon organization. In particular, it delegates less and builds less coverage. A manager who is rewarded on period payoffs and stays in the role with probability $p$ acts as a long-horizon organization with discount factor $\varrho p$; if $p=0$, or if knowledge is not measured, the manager acts as a short-horizon organization.*

The proof rests on two properties. Coverage raises the value of delegating every task by $\Gamma\theta$, including the marginal one, so coverage and delegation are complements in the period payoff. Delegation lowers future knowledge, which the long-horizon organization values. Monotone comparative statics (Milgrom and Shannon 1994; Topkis 1998) imply that taking the learning cost into account lowers both choices together. With learning from review ($\ell>0$), coverage also reduces future knowledge directly, and the joint ordering no longer follows from the lattice argument. Each choice is still lower when the other is held fixed, and Section 7.4 confirms the joint ordering numerically.

The common prescription is that organizations adopting AI should invest in tests and continuous integration so that agent-written changes can be trusted. The model agrees that tests raise the value of delegation. But tests are also what make full delegation attractive, so an organization that values its future expertise will build fewer of them than one that maximizes current output. The second part of the proposition explains why the short-horizon benchmark is realistic. Engineering managers rotate frequently and are evaluated on delivery, and knowledge, unlike throughput, is rarely measured (Brynjolfsson et al. 2021).

## 6.2 The ratchet

Why would an organization keep delegating everything while review becomes more expensive? Proposition 4 answers this in three steps: how coverage is set under full delegation, when full delegation remains optimal as knowledge falls, and where knowledge ends up.

**Proposition 4 (the automation ratchet).** *Let tasks be uniform and the organization short-horizon.*
*(i) Under full delegation, coverage solves $C'(a)=R(K)/2$, where $R=\Phi+(1-q)D$. Coverage rises as knowledge falls whenever the review burden does.*
*(ii) Let $W(K)$ be the best payoff with full delegation minus the best payoff with partial delegation. The organization delegates every task at knowledge $K$ if and only if $W(K)\ge0$.*
*(iii) If $W\ge0$ along the path, knowledge declines monotonically from its pre-adoption level to a floor $K_\infty$ and coverage rises monotonically. Without learning from review, $K_\infty=0$.*
*(iv) With learning from review, $K_\infty>0$ if full coverage is not chosen at zero knowledge, and $K_\infty$ rises with $\ell$. If coverage is cheap enough that full coverage is chosen along the path, $K_\infty=0$ whatever $\ell$ is.*
*(v) In the labor-cost case with quadratic cost $c_aa^2/2$, $W(K)\ge0$ whenever $\varphi H\le4c_a(\bar a-a_1)$, where $\varphi=1+\chi+(1-\pi)\eta$ and $\bar a$ is the coverage chosen under full delegation.*

The ratchet has two links. Full delegation stops hands-on learning, so knowledge depreciates. Lower knowledge raises the review burden, because review takes longer and less knowledgeable reviewers miss more violations, and this raises the return to coverage. Part (ii) gives the condition under which the organization responds by adding tests rather than by pulling work back in house. Both responses become more valuable as knowledge falls: pulling work back saves review effort that is now more expensive, while adding tests removes that effort entirely and, unlike pulling work back, also captures the agent's saving on routine work. The short-horizon organization compares only current payoffs. Part (v) gives a simple sufficient condition, and Figure 3 plots $W(K)$ in the full model. In the baseline, $W$ is positive below the pre-adoption knowledge level and grows as knowledge falls, so once the organization delegates everything it never pulls work back.

Part (iv) shows how the outcome depends on what engineers learn while reviewing. Learning from review puts a floor under knowledge, because reviewers still read the requirements that tests do not enforce. But coverage removes exactly that reading. Along the ratchet, the organization keeps raising coverage, and the review from which engineers could learn shrinks with it. The floor is positive only if coverage stays short of complete. Short-horizon organizations do not take this effect into account, because they ignore knowledge altogether. Tests therefore erode knowledge through a second channel as well, even holding delegation fixed: they reduce the review through which engineers would otherwise keep learning.

# 7. Numerical Analysis

The numerical analysis computes magnitudes in the full model, with defects, technical debt, knowledge-dependent detection, and tests that help human authors. The parameters in Table 1 are illustrative. They are chosen to be plausible given the evidence in Section 8 and are checked against two experiments (Section 7.6), but they are not estimated. Appendix C describes the methods; every number below is produced by the replication code.

**Table 1. Baseline parameters**

| Parameter | Value | Meaning |
|---|---|---|
| $w$, $h(K)$ | 100, $10/(1+K)$ | Wage (US\$/hour); hours per unit of tacit requirements, so $H(K)=1000/(1+K)$ |
| $\chi$, $\pi$, $q$ | 0.5, 0.6, 0.95 | Review premium; agent and in-house success rates on tacit requirements |
| $\eta(K)$ | $0.6+0.3K/(1+K)$ | Detection rises from 0.60 to 0.85 over $K\in[0,5]$ |
| $\lambda$ | 0.3 | Tests save 30 percent of an author's effort on the requirements they enforce |
| $D$, $b$ | 5,000, 50 | Cost of an escaped defect; debt per unit of tacit requirements |
| $G$, $m$ | 100, 0 | Saving on routine work per task; agent's cost of iterating against tests |
| $g$, $d$, $\ell$ | 0.5, 0.1, 0 | Knowledge ranges over $[0,5]$; no learning from review in the baseline |
| $\varrho$ | 0.8 | Discount factor |
| $f$, $C(a)$ | Uniform, $c_aa^2/2$ | $c_a$ varied |

## 7.1 Delegation and knowledge when coverage is fixed

Holding coverage fixed, the short-horizon organization's long-run knowledge falls to zero once coverage exceeds about 0.63, before the reversal point. The long-horizon organization keeps knowledge of 1.88 at coverage 0.65. The difference between the shares the two organizations delegate rises from 0.08 with no coverage to about 0.4 just above coverage 0.6 (0.38 at 0.65) and falls to 0.14 at coverage 0.8 (Table 2 and Figure 2).

Table 2 also reports the long-horizon organization's routing. At coverage of 0.75 and above, the organization operates beyond the reversal point at its long-run knowledge, keeps between 4 and 19 percent of tasks in house, and these are the least tacit tasks. The value of the knowledge one task builds, $\omega$, is between 110 and 118, above the routine-work saving of 100, as Proposition 1(iv) requires. At coverage of 0.70 and below, the organization is short of the reversal point and keeps the most tacit tasks in house.

**Table 2. Long-run outcomes at fixed coverage**

| Coverage $a$ | Short horizon: share delegated | Short horizon: knowledge | Long horizon: share delegated | Long horizon: knowledge | Long horizon keeps in house | $\omega$ |
|---|---|---|---|---|---|---|
| 0.00 | 0.31 | 3.45 | 0.23 | 3.86 | most tacit tasks | 32 |
| 0.30 | 0.45 | 2.77 | 0.32 | 3.39 | most tacit tasks | 37 |
| 0.50 | 0.65 | 1.77 | 0.45 | 2.78 | most tacit tasks | 46 |
| 0.60 | 0.88 | 0.60 | 0.55 | 2.25 | most tacit tasks | 58 |
| 0.65 | 1.00 | 0.00 | 0.62 | 1.87 | most tacit tasks | 71 |
| 0.70 | 1.00 | 0.00 | 0.73 | 1.37 | most tacit tasks | 95 |
| 0.75 | 1.00 | 0.00 | 0.81 | 0.96 | least tacit tasks | 110 |
| 0.80 | 1.00 | 0.00 | 0.86 | 0.69 | least tacit tasks | 118 |
| 0.90 | 1.00 | 0.00 | 0.96 | 0.19 | least tacit tasks | 115 |

*Notes.* Long-run averages from adoption at $K_0=5$. $\omega$ is the value of the knowledge one more task done in house creates, at the long-horizon organization's long-run state; the routine-work saving is $G=100$.

![Figure 2. Delegation and long-run knowledge at fixed coverage. The short-horizon organization's knowledge reaches zero just above coverage 0.6, before the reversal point.](../results/fig2_fixed_coverage.png)

When coverage is chosen rather than fixed, we found no cost of coverage (between 300 and 800) at which the long-horizon organization chooses to operate beyond the reversal point while keeping work in house. The reversal therefore guides routing chiefly where coverage exceeds what the delegation decision alone would justify.

## 7.2 The ratchet

Consider a short-horizon organization that adopts AI with its pre-adoption knowledge ($K_0=5$) when $c_a=650$. Because experienced engineers make review cheap and reliable, it delegates every task from the first period. It then raises coverage as knowledge declines, from 0.47 at adoption to full coverage after 14 periods, by which point knowledge has fallen to about 1.1; knowledge then continues toward zero (Figure 3). The margin $W(K)$ for staying at full delegation is positive at every knowledge level below the pre-adoption level and approaches zero only at that level, so once knowledge starts to fall the organization never reconsiders. A long-horizon organization facing the same costs settles at coverage 0.28, delegates 31 percent of tasks, and keeps knowledge at 3.4.

![Figure 3. The ratchet at $c_a=650$. Left: knowledge and coverage after adoption. Right: the margin $W(K)$ by which full delegation beats the best partial-delegation policy.](../results/fig3_ratchet.png)

## 7.3 Regimes and hysteresis

When coverage is chosen, the long-run outcome depends on its cost. Table 3 reports, for each level of knowledge at adoption, the cost of coverage below which each organization ends up delegating everything.

**Table 3. Cost thresholds for long-run full delegation, by knowledge at adoption**

| Knowledge at adoption $K_0$ | Short horizon | Long horizon |
|---|---|---|
| 0 | 1,335 | 862 |
| 1 | 862 | 693 |
| 2.5 | 694 | 593 |
| 5 | 685 | 571 |

With pre-adoption knowledge, three regimes emerge. Below $c_a\approx571$, both organizations automate fully and exhaust their knowledge; here deskilling is the efficient choice. Between about 571 and 685, only the short-horizon organization does so (Section 7.2). Above 685, both delegate partially. Knowledge at adoption selects among these outcomes. For costs between about 685 and 1,335, the short-horizon organization ends with partial delegation if it adopts AI with substantial knowledge and with full delegation if it adopts without. Between about 571 and 862, even the long-horizon organization delegates fully when it starts without knowledge, because rebuilding knowledge from nothing is too costly. Systems whose original maintainers have left are therefore the most likely to end fully automated and the least likely to return. Across all cost levels and knowledge levels on the grid, the long-horizon organization never holds more coverage or delegates more than the short-horizon one, as Proposition 3 requires.

## 7.4 Learning from review

Learning from review shifts the regimes only slightly. As $\ell$ rises from 0 to 1, the cost threshold below which the short-horizon organization ends in full delegation moves from 685 to 659, and the long-horizon threshold from 571 to 544, so the region in which only the short-horizon organization ratchets keeps about the same width. At $c_a=650$, the short-horizon organization still ends with full coverage and no knowledge for every value of $\ell$: coverage reaches 1, and with it the review from which engineers could learn disappears, as Proposition 4(iv) predicts. The long-horizon organization, by contrast, uses review as a way to keep learning: as $\ell$ rises from 0 to 1 it delegates more (0.31 to 0.53 of tasks) while keeping more knowledge (3.4 to 4.2) and holding coverage at about 0.29. The ordering of Proposition 3 holds at every knowledge level on the grid for $\ell\in\{0,0.5\}$ and $c_a\in\{500,650,800,1000\}$.

## 7.5 The value lost to short horizons, and robustness

Table 4 evaluates each organization's policy at the owner's discount factor and compares it with the long-horizon policy and with a policy that does not use AI but chooses coverage optimally for human-authored work. The loss is expressed as a share of the value AI creates for a long-horizon organization.

**Table 4. Value lost to short horizons**

| $c_a$ | Knowledge at adoption | Value of AI, long horizon | Share of that value lost by short horizon | Short horizon relative to no AI |
|---|---|---|---|---|
| 500 | 5 | 154.1 | 0% | +154.1 |
| 600 | 5 | 89.4 | 48% | +46.7 |
| 650 | 5 | 85.6 | 96% | +3.3 |
| 750 | 5 | 80.4 | 22% | +62.5 |
| 1,000 | 5 | 73.3 | 17% | +60.8 |
| 1,500 | 5 | 67.5 | 15% | +57.3 |
| 1,000 | 0 | 11.7 | 25 times that value | -277.1 |
| 1,300 | 0 | 10.9 | 93 times that value | -1000.2 |

*Notes.* Present values in US\$ per unit mass of tasks per period of the task flow, discounted at $\varrho=0.8$.

Where full automation is efficient ($c_a=500$), short horizons cost nothing. Inside the ratchet region, the short-horizon organization gives up most of the value AI could create (48 percent at $c_a=600$ and 96 percent at $c_a=650$), because it pays for early gains by drawing down knowledge and then pays again through more expensive review. Above the region, short horizons still cost 15 to 22 percent of the value of AI through over-delegation. An organization that adopts AI without existing expertise can end up far worse off than if it had not adopted AI at all.

To check that the ratchet region is not an artifact of the baseline, we drew 40 parameter sets at random (Appendix C). A region in which only the short-horizon organization ends in full delegation exists in 40 of the 40 draws with finite thresholds. The ratio of the short-horizon to the long-horizon threshold has a median of 1.24 (10th percentile 1.06, 90th percentile 1.91). At the midpoint of the region, the median loss is 23 percent of the value of AI, and the short-horizon organization is worse off than without AI in 12 percent of draws.

Test suites are built as well as maintained, and building them is partly sunk, which gives a long-horizon organization an extra reason to hold coverage. Online Appendix D treats coverage as a durable stock that decays unless rebuilt. The long-horizon organization still ends with no more coverage, less delegation, and more knowledge in every case examined. A region in which only the short-horizon organization ratchets remains at moderate build costs. At high build costs, neither organization builds coverage, which removes the ratchet along with the gains from delegation that coverage would make possible.

## 7.6 Calibration check

The parameters that matter most are the review multiplier $\varphi$ and the routine-work saving relative to authoring effort. Two experiments constrain them (Online Appendix G). In Peng et al. (2023), developers finished a small new task with a supplied test suite 56 percent faster. Such a task has few tacit requirements, so the speedup implies that prompting and steering take about 0.44 of the time the explicit work would take. Given this, the 19 percent slowdown in Becker et al. (2025), whose experienced maintainers worked in mature repositories with many tacit requirements and little test investment for AI, implies $\varphi$ between about 1.5 and 3.7 (median 2.1) across plausible values of tacitness, coverage, and the ratio of tacit to explicit effort. The baseline value of 1.74 to 1.84 lies in the lower part of this range. At the midpoint of the plausible settings it predicts a slowdown of about 10 percent in Becker et al.'s setting, half the one observed, so the baseline understates the cost of review. Raising $\varphi$ to the top of the implied range narrows the region in which only the short-horizon organization ratchets, from a cost interval of width 114 to one of width 11, but does not close it.

# 8. Evidence and Tests

## 8.1 Existing evidence

Read through the model, the studies that report large gains (Cui et al. 2025; Nikolov et al. 2025; Peng et al. 2023) involve tasks with few tacit requirements or strong automated checks. The study that reports a slowdown (Becker et al. 2025) involves experienced maintainers in mature repositories with many tacit requirements and no special test investment for AI. Industry surveys that link AI adoption to higher throughput but persistently higher instability (DORA 2024, 2025) fit the model's prediction that coverage and delegation rise together. The early, fading velocity gains documented by He et al. (2026) match the pattern in Proposition 4, although other mechanisms could produce the same pattern. Shen and Tamkin (2026) find the largest skill deficit in debugging, the skill that determines detection $\eta(K)$. These placements are interpretations of each study's setting, not measurements.

## 8.2 A preliminary test on pull-request data

We use the AIDev-pop release of the AIDev dataset (Li et al. 2026), which contains 33,596 pull requests opened by five coding agents (OpenAI Codex, Devin, GitHub Copilot, Cursor, and Claude Code) in 2,807 GitHub repositories with more than 100 stars, together with 6,618 human-authored pull requests from the same repositories. Each pull request carries a Conventional Commit task type assigned by the dataset's authors. We group task types into three tacitness tiers on theoretical grounds. Changes to documentation and style (*docs*, *style*) leave runtime behavior untouched and form the low tier. Changes to tests, build, continuous integration, and maintenance chores (*test*, *build*, *ci*, *chore*) form the middle tier: they must respect conventions of the development environment, but most of their failures surface immediately. New features, bug fixes, refactorings, and performance changes (*feat*, *fix*, *refactor*, *perf*) alter runtime behavior and must respect contracts that other components rely on; they form the high tier. Online Appendix E gives details.

Because most public repositories have modest test infrastructure, Proposition 1(i) predicts that acceptance of agent-written changes falls with tacitness. It does. Among closed agent pull requests, the merge rate is 87.0 percent in the low tier, 79.3 percent in the middle tier, and 74.7 percent in the high tier. In a linear probability model with agent fixed effects and the log of lines changed, with standard errors clustered by repository, the merge probability falls by 4.8 percentage points per tier (s.e. 1.0); with repository fixed effects, it falls by 2.9 points (s.e. 1.1, $p=0.006$). The decline is not simply a sign that tacit-heavy changes are harder for everyone. Human-authored pull requests in the same repositories are merged at 87.2, 79.0, and 84.3 percent across the three tiers, and with repository fixed effects the gap between agent and human acceptance widens by 7.3 percentage points per tier (s.e. 1.9, $p<0.001$).

We read these results as consistent with Proposition 1(i), not as a test of the model's distinctive predictions. The tiers are coarse and were assigned with knowledge of the published category-level merge rates; acceptance is not the same as net value; size controls are unavailable for human pull requests; and the tasks given to agents are themselves selected.

## 8.3 Testing the reversal and the role of cheap iteration

The distinctive prediction of Proposition 1 is that the gradient of acceptance in tacitness changes sign with coverage. Proposition 2 adds that this should hold for agents but not, or much less, for newcomers. The AIDev data contain agent-authored pull requests and a comparison sample of human-authored ones, with commit histories from which coverage can be reconstructed. Let $\mathit{Author}_i\in\{\text{owner},\text{newcomer},\text{agent}\}$, $\mathit{Tier}_i$ the tacitness tier, and $\mathit{Cov}_{rt}$ repository $r$'s coverage in month $t$, built from earlier commits. We propose
$$\mathit{Merged}_{irt}=\sum_{j\in\{\text{new},\text{agent}\}}\mathbb 1[\mathit{Author}_i=j]\big(\beta_{1j}\mathit{Tier}_i+\beta_{2j}\mathit{Tier}_i\mathit{Cov}_{rt}+\beta_{3j}+\beta_{4j}\mathit{Cov}_{rt}\big)+\beta_5\mathit{Tier}_i\mathit{Cov}_{rt}+\beta_6\mathit{Tier}_i+\beta_7\mathit{Cov}_{rt}+X_i'\delta+\alpha_r+\tau_t+\varepsilon_{irt},$$
with repository and month fixed effects and controls for change size. Proposition 1 predicts $\beta_{1,\text{agent}}<0$ and $\beta_{2,\text{agent}}>0$, with $-\beta_{1,\text{agent}}/\beta_{2,\text{agent}}$ estimating the reversal point. Proposition 2 predicts $\beta_{2,\text{agent}}>\beta_{2,\text{new}}$. Because newcomers and agents both write code their reviewers did not write, the comparison removes the effect of unfamiliarity and isolates the effect of cheap iteration against checks. Online Appendix F discusses the construction of coverage and selection into delegation.

A rough version of the first part of this test is possible with the data at hand. As a proxy for a repository's test infrastructure, we use the share of its other agent pull requests that modify an existing test file (mean 0.34, s.d. 0.23). Among agent pull requests, the interaction between tier and this proxy is positive without repository fixed effects (6.5 points per tier for a unit change in the proxy, s.e. 4.1, $p=0.12$) and close to zero with them; the agent–human version of the interaction is also positive but imprecise (4.9 points, s.e. 6.6). The signs are those Proposition 1 predicts, but the estimates cannot be distinguished from zero, and the proxy measures testing activity rather than coverage. The reversal therefore remains untested. Two further steps are needed: coverage reconstructed from repository histories, and a sample that distinguishes newcomers from established contributors. In the AIDev-pop sample, nearly all human authors are not repository owners (5,784 of 6,041 closed human pull requests in repositories that also have agent pull requests), and prior contributions are not recorded.

## 8.4 Testable predictions

Table 5 lists the predictions.

**Table 5. Testable predictions**

| Result | Prediction | Data and design |
|---|---|---|
| Prop. 1 | The agent–human acceptance gap falls with tacitness in low-coverage repositories (supported in Section 8.2) and rises with it in high-coverage ones (untested) | AIDev pull requests; author × tier × coverage |
| Prop. 1(iv) | Teams that reserve work for juniors in well-tested systems reserve simple tasks; in poorly tested systems, complex ones | Task assignment data by coverage |
| Prop. 2 | Coverage raises the acceptance of tacit-heavy changes more for agents than for newcomers | Agent vs. newcomer pull requests, same repositories |
| Prop. 3 | Organizations with longer horizons (owner-managed, long system lifetimes, long manager tenure) delegate less and invest less in tests for AI | Cross-organization comparison |
| Prop. 4 | After adoption, fully delegating teams show rising test investment and declining ownership concentration; reviewer learning slows the decline only where coverage stays incomplete | Repository panels; event studies |
| Hysteresis | Systems whose original maintainers left before adoption are more likely to end fully automated | Maintainer turnover before adoption |

# 9. Discussion

## 9.1 What the model adds to Bainbridge and to complementarity

Bainbridge (1983) observed that automation leaves operators with the hardest tasks while eroding the skills those tasks require. Our model shares that logic and departs from it in three ways. First, the asset that makes automation possible, test coverage, is chosen by the organization, and its value rises as expertise erodes. Erosion therefore feeds back into the decision to automate, which is what produces the ratchet. Second, in Bainbridge's setting the operator still monitors the automated process and learns from doing so. Here monitoring is itself partly automated: coverage removes the review through which engineers would learn, so reviewer learning cannot prevent the ratchet when coverage is cheap. Third, the model identifies which of these effects require an AI agent rather than any delegate. The complementarity view, in turn, predicts that firms should build more of the complement. We show that firms that value expertise should build less, and that the firms that build most are those whose managers have the shortest horizons.

## 9.2 Implications for practice

The model suggests five practices.

- *Decide what stays in house before deciding what to delegate.* In poorly tested systems, keep the tacit-heavy changes in house. In well-tested systems, the changes worth keeping in house for training are the simple ones. Either way, the routing question arises only if the organization has decided to keep some work in house.
- *Pair test investment with a decision about hands-on work.* Tests make agents trustworthy and make full delegation tempting. An investment in coverage for AI should come with an explicit decision about which work engineers will continue to do themselves.
- *Do not rely on code review to maintain expertise in highly tested systems.* As coverage rises, there is less left for reviewers to read.
- *Treat early gains with caution.* They partly draw on knowledge accumulated before AI. Track ownership concentration, debugging performance, and incident resolution time alongside throughput.
- *Give delegation decisions a long horizon,* and handle legacy systems with care: systems whose maintainers have left are the most likely to slide into full automation and the least likely to return.

## 9.3 Limitations

The model has five main limitations. First, the value of delegation is linear in tacitness because per-requirement costs are constant and requirements independent. Interactions among requirements could create several routing thresholds, although Proposition 3 does not depend on linearity. Second, Proposition 4 and the closed forms are derived for uniformly distributed tasks. Third, Proposition 3's joint ordering with learning from review, the comparison of long-run knowledge, and all magnitudes are numerical. Fourth, the parameters are illustrative; estimating $\chi$, $\pi$, $\lambda$, $\ell$, and the learning and depreciation rates from task-level data is a priority. Fifth, the model treats one organization in isolation and derives short horizons from managerial tenure. When engineers can leave, the firm captures even less of the return to hands-on work, and over-delegation should be larger.

# 10. Conclusion

LLMs make code cheap to write but not cheap to trust. We derived the cost of trust from a simple fact about authorship: people who write code check much of it as they write, delegation separates the checking from the writing, and automated tests put the two back together more completely for machines than for people. This asymmetry reverses the usual advice about which tasks to delegate, but only for organizations that keep some work in house to preserve expertise. It also produces a slide into full automation that requires both cheap generation and cheap iteration, which unfamiliar human developers do not offer. Because the tests that make agent-written code trustworthy also make it tempting to delegate everything, organizations that will maintain their systems for years should invest in tests deliberately, keep some maintenance in human hands, give delegation decisions a long horizon, and track what their engineers still know alongside what they ship.

# References

Acemoglu D, Pischke JS (1998) Why do firms train? Theory and evidence. *Quart. J. Econom.* 113(1):79–119.

Acemoglu D, Restrepo P (2019) Automation and new tasks: How technology displaces and reinstates labor. *J. Econom. Perspect.* 33(2):3–30.

Agrawal A, Gans JS, Goldfarb A (2019) Artificial intelligence: The ambiguous labor market impact of automating prediction. *J. Econom. Perspect.* 33(2):31–50.

Arrow KJ (1962) The economic implications of learning by doing. *Rev. Econom. Stud.* 29(3):155–173.

Athey SC, Bryan KA, Gans JS (2020) The allocation of decision authority to human and artificial intelligence. *AEA Papers Proc.* 110:80–84.

Autor DH (2015) Why are there still so many jobs? The history and future of workplace automation. *J. Econom. Perspect.* 29(3):3–30.

Bainbridge L (1983) Ironies of automation. *Automatica* 19(6):775–779.

Baird A, Maruping LM (2021) The next generation of research on IS use: A theoretical framework of delegation to and from agentic IS artifacts. *MIS Quart.* 45(1):315–341.

Banker RD, Datar SM, Kemerer CF, Zweig D (1993) Software complexity and maintenance costs. *Comm. ACM* 36(11):81–94.

Banker RD, Slaughter SA (1997) A field study of scale economies in software maintenance. *Management Sci.* 43(12):1709–1725.

Becker GS (1964) *Human Capital* (National Bureau of Economic Research, New York).

Becker J, Rush N, Barnes E, Rein D (2025) Measuring the impact of early-2025 AI on experienced open-source developer productivity. Preprint, arXiv:2507.09089.

Boehm BW (1981) *Software Engineering Economics* (Prentice-Hall, Englewood Cliffs, NJ).

Brynjolfsson E, Hitt LM (2000) Beyond computation: Information technology, organizational transformation and business performance. *J. Econom. Perspect.* 14(4):23–48.

Brynjolfsson E, Li D, Raymond L (2025) Generative AI at work. *Quart. J. Econom.* 140(2):889–942.

Brynjolfsson E, Rock D, Syverson C (2021) The productivity J-curve: How intangibles complement general purpose technologies. *Amer. Econom. J. Macroeconom.* 13(1):333–372.

Chang YB, Gurbaxani V (2012) Information technology outsourcing, knowledge transfer, and firm productivity: An empirical analysis. *MIS Quart.* 36(4):1043–1063.

Cui ZK, Demirer M, Jaffe S, Musolff L, Peng S, Salz T (2025) The effects of generative AI on high-skilled work: Evidence from three field experiments with software developers. *Management Sci.*, ePub ahead of print.

Cunningham W (1992) The WyCash portfolio management system. *Addendum Proc. OOPSLA '92*, 29–30.

Dell'Acqua F, McFowland E III, Mollick ER, Lifshitz-Assaf H, Kellogg K, Rajendran S, Krayer L, Candelon F, Lakhani KR (2023) Navigating the jagged technological frontier. Working Paper 24-013, Harvard Business School.

Dibbern J, Winkler J, Heinzl A (2008) Explaining variations in client extra costs between software projects offshored to India. *MIS Quart.* 32(2):333–366.

DORA (2024) *Accelerate State of DevOps Report 2024* (Google Cloud).

DORA (2025) *State of AI-Assisted Software Development 2025* (Google Cloud).

Fügener A, Grahl J, Gupta A, Ketter W (2021) Will humans-in-the-loop become borgs? Merits and pitfalls of working with AI. *MIS Quart.* 45(3):1527–1556.

He H, Miller C, Agarwal S, Kästner C, Vasilescu B (2026) Speed at the cost of quality: How Cursor AI increases short-term velocity and long-term complexity in open-source projects. *Proc. 23rd Internat. Conf. Mining Software Repositories*.

Kemerer CF (1995) Software complexity and software maintenance: A survey of empirical research. *Ann. Software Engrg.* 1(1):1–22.

Kruchten P, Nord RL, Ozkaya I (2012) Technical debt: From metaphor to theory and practice. *IEEE Software* 29(6):18–21.

Lebovitz S, Lifshitz-Assaf H, Levina N (2022) To engage or not to engage with AI for critical judgments. *Organ. Sci.* 33(1):126–148.

Li H, Zhang H, Hassan AE (2026) AIDev: Studying AI coding agents on GitHub. *Proc. 23rd Internat. Conf. Mining Software Repositories*.

Lientz BP, Swanson EB (1980) *Software Maintenance Management* (Addison-Wesley, Reading, MA).

Milgrom P, Roberts J (1990) The economics of modern manufacturing: Technology, strategy, and organization. *Amer. Econom. Rev.* 80(3):511–528.

Milgrom P, Roberts J (1994) Comparing equilibria. *Amer. Econom. Rev.* 84(3):441–459.

Milgrom P, Shannon C (1994) Monotone comparative statics. *Econometrica* 62(1):157–180.

Nikolov S, et al. (2025) How is Google using AI for internal code migrations? *Proc. 47th IEEE/ACM Internat. Conf. Software Engrg.: Software Engrg. in Practice*.

Noy S, Zhang W (2023) Experimental evidence on the productivity effects of generative artificial intelligence. *Science* 381(6654):187–192.

Peng S, Kalliamvakou E, Cihon P, Demirer M (2023) The impact of AI on developer productivity: Evidence from GitHub Copilot. Preprint, arXiv:2302.06590.

Ramasubbu N, Kemerer CF (2016) Technical debt and the reliability of enterprise software systems: A competing risks analysis. *Management Sci.* 62(5):1487–1510.

Shen JH, Tamkin A (2026) How AI impacts skill formation. Preprint, arXiv:2601.20245.

Swanson EB (1976) The dimensions of maintenance. *Proc. 2nd Internat. Conf. Software Engrg.*, 492–497.

Topkis DM (1998) *Supermodularity and Complementarity* (Princeton University Press, Princeton, NJ).

Woodard CJ, Ramasubbu N, Tschang FT, Sambamurthy V (2013) Design capital and design moves: The logic of digital business strategy. *MIS Quart.* 37(2):537–564.
