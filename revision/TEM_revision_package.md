# Revision package: ISRE-2026-4666 → IEEE Transactions on Engineering Management

Route A: keep the core model, fix the accounting, reposition against the obsolescence and
complementor literatures, make the practical advice conditional, and move the setting to
closed-API fine-tuning. Every block marked **[REPLACE]** or **[INSERT]** is draft text for the
manuscript. Every block marked **[AUTHOR CHECK]** needs your verification before submission.

---

## 0. Change log (AE point → change → location)

| AE point | Change | Where |
|---|---|---|
| §5 Robustness counts do not add up (901 unassigned) | Cause found: the "Valid cells" column counted **points** (2,700 per distribution), while the slope columns counted **R-intervals** (2,160 per distribution, both endpoints valid). Rebuilt Table F.1 has two panels with separate units and identities that close. | §7.6, Appendix F, `revision/grid_monopoly.py` |
| §2 Excessive upgrades literature | New subsection positioning Prop. 3 as a member of that family and stating what is new (Props. 4a, 4b) | §2, Table 2 |
| §2 Complementor adaptation literature | New subsection; implications restated in that literature's dependent variables | §2, §8.1 |
| §2 Table 2 overclaims | Table 2 rebuilt with descriptive cells and the new streams | §2 |
| §4 Recovery evidence carries the advice | Advice made conditional on measured (R, C); measurements called an illustration; fragility stated next to the advice | Abstract, §1, §3.3, §8.2 |
| §3 Open-weight vs. expiry, owner revenue | Setting moved to closed-API fine-tuning with forced retirement; open weights become a limiting case | §1, §3.1, §3.2, §7 (new 7.7) |
| §5 Simplifying choices | Grid now documents intensity range, tolerances, and exclusion reasons; §7.4 result brought into §5 | §5, §7.6 |
| Minor | Abstract truncated in submission system; Table 4 recovery values undocumented | Abstract, Table 4 note |

---

## 1. Table F.1: what went wrong and the rebuilt table

**Diagnosis.** The grid in Appendix F is ρ (3) × b (5) × ψ (4) × c (3) × θ (3) × R (5) = 2,700
points per distribution. The over-release criterion is evaluated at points. The slope
dμ_V/dR is evaluated between adjacent R values, so there are 4 intervals per path, 2,160 per
distribution, and an interval can be used only when both of its endpoints are valid. The
original table put a point count in the "Valid cells" column and interval counts in the
slope columns. The 901 "unassigned" cells are the difference between the two units: they
are not cases where the result failed.

**Reconstruction.** `revision/grid_monopoly.py` reimplements the Section 5 model from the
formulas in the manuscript. It reproduces Table 5 and the static columns of Table 7 to the
printed digits (μ_V = 2.475, 2.579, 2.855, 3.295; μ_P = 1.837, 2.017, 2.607, 4.083; retrain
boundary 3.68, 5.36, 9.85, 16.98). With the intensity grid μ ∈ [0, 40] (8,001 points), it
gives exactly the paper's valid counts for exponential (1,300), lognormal s = 0.5 (1,095) and
lognormal s = 1 (1,098). For uniform (1,463 vs 1,455), gamma (1,221 vs 1,185) and Pareto
(456 vs 372) it gives slightly more valid points. The likely reason is a different intensity
range or concavity tolerance in your original script. **[AUTHOR CHECK]** Either run your
original script with the two-panel accounting below, or adopt this script for the
replication package. Do not mix numbers from the two.

### [REPLACE] Table F.1

*Panel A. Points (Proposition 3(b)).* A point is valid if the owner's and the planner's
objectives are concave on the whole intensity grid and both maximizers are interior.

| Distribution | Points | Valid | Excl.: owner nonconcave | Excl.: planner nonconcave | Excl.: corner | Over-release share | Ties | Criterion agrees |
|---|---|---|---|---|---|---|---|---|
| Uniform [0,40] | 2700 | 1463 | 60 | 103 | 1074 | 0.33 | 6 | 1463 of 1463 |
| Exponential | 2700 | 1300 | 260 | 282 | 858 | 0.30 | 0 | 1300 of 1300 |
| Gamma, shape 3 | 2700 | 1221 | 144 | 171 | 1164 | 0.28 | 0 | 1221 of 1221 |
| Lognormal, s = 0.5 | 2700 | 1095 | 269 | 299 | 1037 | 0.29 | 7 | 1095 of 1095 |
| Lognormal, s = 1.0 | 2700 | 1098 | 280 | 321 | 1001 | 0.23 | 0 | 1098 of 1098 |
| Pareto, tail index 2.5 | 2700 | 456 | 1354 | 543 | 347 | 0.31 | 27 | 456 of 456 |

*Panel B. R-intervals (Proposition 4(a)).* An interval [R_k, R_{k+1}] is valid if both
endpoints are valid points.

| Distribution | Intervals | Excl.: an endpoint invalid | Valid | dμ_V/dR > 0 | Zero | of which degenerate | Negative |
|---|---|---|---|---|---|---|---|
| Uniform [0,40] | 2160 | 1003 | 1157 | 1157 | 0 | 0 | 0 |
| Exponential | 2160 | 1160 | 1000 | 1000 | 0 | 0 | 0 |
| Gamma, shape 3 | 2160 | 1200 | 960 | 960 | 0 | 0 | 0 |
| Lognormal, s = 0.5 | 2160 | 1323 | 837 | 800 | 37 | 37 | 0 |
| Lognormal, s = 1.0 | 2160 | 1323 | 837 | 837 | 0 | 0 | 0 |
| Pareto, tail index 2.5 | 2160 | 1839 | 321 | 5 | 316 | 316 | 0 |

*Table F.1. Monopoly results on the parameter grid.* In every row, Points = Valid + Excluded,
Intervals = Valid + Excluded, and Valid intervals = Positive + Zero + Negative. "Degenerate"
means that at both endpoints essentially no firm transfers (mass below v̂ at most 10⁻⁶) or
essentially every firm transfers, the case excluded by the hypothesis of Proposition 4. "Ties"
are points with |μ_V − μ_P| ≤ 10⁻⁶. Intensity grid: μ ∈ [0, 40] in steps of 0.005; a point is a
corner if the owner or the planner prefers μ = 0 or the upper end of the grid.

### [REPLACE] §7.6, from "Of the 16,200 cells…" to the end of the paragraph

> The grid has 2,700 points per distribution (16,200 in all). We report two units, because
> the propositions are stated at different levels. Proposition 3(b) is a statement about a
> point; Proposition 4(a) is a statement about how the solution moves between adjacent values
> of R, so its unit is an R-interval (2,160 per distribution), and an interval is usable only
> when the hypotheses hold at both of its endpoints. Of the 16,200 points, 6,633 satisfy the
> hypotheses (concave objectives, interior maximizers); Appendix F gives the reason for every
> exclusion. Three results follow. First, the over-release criterion of Proposition 3(b),
> E[s_μ(μ_V)] < 0, agrees with the direct comparison of μ_V and μ_P at all 6,633 valid points,
> including 40 ties. Second, of the 5,112 valid intervals, dμ_V/dR is positive in 4,759, zero
> in 353, and negative in none. Every zero interval is degenerate: at both endpoints the mass
> of transferring firms is at most 10⁻⁶ (lognormal with s = 0.5) or the threshold v̂ lies
> below the Pareto lower bound so that every firm retrains, the case excluded in the
> statement of Proposition 4. Third, over-release is not specific to one parameter vector: it
> occurs at 23 to 33 percent of valid points, depending on the distribution, and in the
> uniform case it arises when b is below roughly C_N/ρ (Figure 5b).

**[AUTHOR CHECK]** §7.6 currently says R takes five values but the main text elsewhere may
refer to the grid as "16,200 cells" with a different breakdown. Check the "zero cells"
sentence in §7.6 against Panel B: in the reconstruction, the lognormal zeros come from s = 0.5
(37) and the Pareto zeros (316) dominate.

---

## 2. Positioning

### [INSERT] §2, new subsection after "Real options and IT investment"

> *Excessive upgrades, compatibility, and planned obsolescence.* Whether sellers introduce new
> versions too often is an old question in industrial organization. Fishman, Gandal and Shy
> (1993) show that planned obsolescence can be the means by which a durable-goods monopolist
> sustains technological progress, so a short product life is not by itself inefficient.
> Choi (1994) shows that, when there are network externalities, a monopolist's choice of
> compatibility between product generations can serve as planned obsolescence, inducing
> customers to upgrade. Padmanabhan, Rajiv and Srinivasan (1997) give a rationale for
> introducing products sequentially as upgrades and new releases. Ellison and Fudenberg (2000)
> show that a software seller may introduce upgrades more often than is socially optimal when
> compatibility between versions affects users.
>
> Proposition 3 belongs to this family. We do not claim that excessive release is new. What
> differs is where the cost of a release falls and how the customer responds. In the models
> above, a new version imposes a cost through interoperability with other users or through
> the obsolescence of a durable good, and the customer's response is a purchase decision. In
> ours, a new version destroys a complementary asset that the customer built on the platform,
> and the customer's response is the exercise of a maintenance option with three actions:
> copy, transfer, or retrain. That difference produces two results with no counterpart in the
> obsolescence literature. First, compatibility tooling and release cadence are strategic
> complements for any distribution of asset values (Proposition 4a): an improvement in
> compatibility lowers the marginal burden of a release and so invites faster release. In
> Choi (1994) and Ellison and Fudenberg (2000), incompatibility is the instrument of
> obsolescence; here compatibility tooling is a partial remedy that the owner supplies, and
> supplying it changes the owner's incentive to obsolesce. Second, the same improvement
> redistributes surplus from customers with high-value assets, who retrain regardless and now
> face a faster clock, to customers with mid-value assets, who use the tool (Proposition 4b).
> The welfare question is therefore not only whether the owner releases too often, but who
> bears the cost of a remedy.

**[AUTHOR CHECK]** The one-sentence characterizations of the four papers follow the AE's own
descriptions and the papers' standard readings. Check each against the original before
submission, especially Padmanabhan et al. (1997), whose mechanism (signaling of quality under
network externalities) you may want to state more precisely.

### [INSERT] §2, new subsection after "Platform evolution, compatibility…"

> *Complementor adaptation to platform change.* A growing body of IS and strategy research
> studies how complementors respond when the platform changes. Tiwana (2015) relates
> platform architecture and governance to the evolution of complements. Kapoor and Agarwal
> (2017) show that the structure and evolution of the iOS and Android ecosystems shape
> whether application developers sustain superior performance. Foerderer et al. (2018) show
> that an owner's own action, entry into a complement market, changes complementors'
> innovation. Agarwal and Ranganathan (2026) study how complementors adapt to innovations in
> the platform's core components, including through multihoming. This work treats platform
> change as a shock or an owner action and studies how complementors respond.
>
> We take the complementor's response as an optimal stopping rule and ask how the owner, who
> anticipates that rule, sets the rate of change. The model's predictions are therefore
> stated in this literature's dependent variables. Complementors with mid-value assets should
> adapt by transfer and those with high-value assets by rebuilding (Propositions 1 and 2).
> High-value complementors should lean toward stable platforms when owners differentiate
> (Numerical Finding 1), a form of the platform choice studied by Agarwal and Ranganathan
> (2026). And the provision of migration tooling should precede faster change in the core
> (Proposition 4a), an owner action whose effect on complementors runs through the cadence
> it induces rather than through the tool itself.

### [REPLACE] Table 2

| Stream | Cost of a new version falls on | Customer's response | Release rate chosen by owner | Compatibility tool | Competing owners |
|---|---|---|---|---|---|
| Real options in IT (Benaroch and Kauffman 1999, Fichman 2004) | Adoption timing | When to adopt | No | No | No |
| Anticipated innovation (Rajagopalan 1999, Kamrad et al. 2013) | Adoption timing | When to adopt, modularity | Exogenous arrival | No | No |
| Excessive upgrades and obsolescence (Fishman et al. 1993, Choi 1994, Padmanabhan et al. 1997, Ellison and Fudenberg 2000) | Interoperability or durable value | Purchase or upgrade | Yes | Compatibility as instrument of obsolescence | Partly |
| Platform evolution and governance (Tiwana et al. 2010, Parker and Van Alstyne 2018) | Complementors, broadly | Not modeled as option exercise | Governance choice | Boundary resources | Partly |
| Complementor adaptation (Tiwana 2015, Kapoor and Agarwal 2017, Foerderer et al. 2018, Agarwal and Ranganathan 2026) | Complementors' products | Empirical: adapt, exit, multihome | Taken as given | Not central | Yes (multihoming) |
| Model retraining (Mahadevan and Mathioudakis 2023, Regol et al. 2025) | Model performance (drift) | Retrain or keep | No owner | No | No |
| **This paper** | **A complementary asset built on the platform** | **Copy, transfer, or retrain (option exercise)** | **Yes** | **Remedy supplied by owner, complement to cadence** | **Yes (one-third rule; differentiation numerical)** |

*Table 2. Positioning.* The table describes each stream's emphasis; it does not claim the
others cannot accommodate the elements in our row.

### [REPLACE] Contribution paragraph in §1

> **Contribution.** The paper makes three contributions to research on the management of
> technology platforms. First, it moves the real-options view of IT platforms (Fichman 2004,
> Taudes et al. 2000, Benaroch and Kauffman 1999) from the adoption decision to the
> post-adoption maintenance of complementary assets, and characterizes the resulting policy
> regions without reference to any named algorithm. Second, it adds a maintenance channel to
> the literature on excessive upgrades and planned obsolescence (Ellison and Fudenberg 2000,
> Choi 1994). Over-release itself is known; what the maintenance channel adds is that
> compatibility tooling, which the owner supplies to reduce the burden of a release, is a
> strategic complement of release speed, and that it shifts surplus from customers with
> high-value assets to those with mid-value assets. Third, it shows how much of the change in
> customer surplus competing owners internalize, and that the speed–compatibility bundle is a
> dimension along which they can separate, which gives the complementor-adaptation
> literature (Kapoor and Agarwal 2017, Agarwal and Ranganathan 2026) an owner-side mechanism
> for why stable and fast platforms coexist.

---

## 3. Setting: closed-API fine-tuning (item 4)

### [REPLACE] §1, second paragraph from "Foundation models make the question concrete…"

> Foundation models make the question concrete. Enterprises fine-tune models through the
> provider's API and serve the resulting variant on the provider's infrastructure. When the
> provider retires a base model, fine-tuned variants of that model stop being served, and the
> enterprise must move its asset to a successor or lose it. The provider sets the retirement
> schedule, earns revenue from enterprise fine-tuning and inference, and in some cases
> offers tools or credits to ease migration. The usual engineering response is to retrain
> every fine-tuned asset at every retirement. That response takes the provider's clock as a
> fact of nature and the firm's cost as a sunk operating expense, and both assumptions are
> questionable.

**[AUTHOR CHECK]** Cite vendor documentation for the claim that fine-tuned variants are
retired with their base model (for example, the retirement of fine-tuned GPT-3-era models in
January 2024, and the model lifecycle pages of Google Vertex AI and Amazon Bedrock). Verify
each claim against the current pages and archive them (Wayback Machine) for the replication
package.

### [REPLACE] §3.1, first paragraph

> The unit of analysis on the demand side is a firm that operates one task-specific
> fine-tuned asset on a named base model offered through a provider's API. An *epoch* is the
> interval between two successive retirements of the base model the firm is served on. At the
> start of an epoch the firm chooses a transfer method, and during the epoch it may retrain.
> When the base model is retired, the current asset and any retraining investment can no
> longer be served, and a new epoch begins on the successor. The provider earns a share θ of
> enterprise surplus through fine-tuning and inference charges.

### [INSERT] new §7.7 "Open weights: expiry as a choice"

> With open-weight base models the old weights remain available, so a release does not force
> expiry. Suppose that at each release a firm may stay on the old base model, forgoing the
> flow gain the release brings (b per unit intensity, Section 5), or move and bear the
> maintenance burden m(μ, v; R). The firm moves if and only if bμ > m, so the burden a
> release imposes is min{m, bμ}, and each firm's surplus is max{bμ − m, 0} ≥ 0. Two results
> follow. First, over-release disappears: a firm that moves has s_μ = b − m_μ > 0, because m
> is linear (retraining) or concave (transfer) in μ with m < bμ, and a firm that stays is
> unaffected. Then E[s_μ] ≥ 0, and by Proposition 3(b) the owner releases (weakly) less often
> than the planner. Second, complementarity survives. In the baseline of Table 5 (uniform F,
> ρ = 0.10, ψ = 6, c = 2, θ = 0.5), the owner's intensity rises with R for b ∈ {4, 7, 10}
> (for b = 7, from 3.14 at R = 0.3 to 3.55 at R = 0.8), and stays below the planner's
> (3.29 to 4.35). Over-release therefore requires that staying on an old model be costly,
> through forced retirement (the closed-API setting of Section 3.1), the end of security
> support, or competitors who serve the newer model. This is why we take the closed-API
> setting as primary: it is the case in which the release clock is imposed on the firm.

**[AUTHOR CHECK]** The two results above were checked numerically at the Table 5 baseline
only (`revision/open_weights_check.py`). Before calling either a proposition, run it on the
Appendix F grid, or state it as a remark at the baseline.

### [REPLACE] §3.2, Stylized fact 1

Rebuild it from provider retirement data. Protocol:

1. Providers: every provider that offers fine-tuning of its own hosted models through a
   public API and publishes a deprecation or retirement page (at least OpenAI, Google Vertex
   AI / Gemini API, Amazon Bedrock for its first-party models, Mistral, Cohere).
2. Unit: a fine-tunable base model. For each, record the general-availability date for
   fine-tuning, the deprecation announcement date, the retirement (shutdown) date, the named
   successor, and whether the provider offered a migration tool or credit.
3. Estimates: the retirement intensity μ per provider (retirements of fine-tunable bases per
   year), the distribution of notice periods, and the life of a fine-tunable base. Report the
   coefficient of variation of gaps as in Table 3; Section 7.1 already handles regular
   arrivals.
4. Keep Table 3 (open-weight release dates) as a comparison row: it bounds the pace of
   technical change, whereas retirement dates measure the pace at which the provider forces
   it.
5. Archive every source page and put the dated source list in the replication package.

Template for the data file (`data/retirements.csv`):

```
provider,base_model,finetune_ga_date,deprecation_announced,retirement_date,successor,migration_tool,source_url,archived_url,checked_on
```

---

## 4. Recovery evidence and conditional advice (item 5)

### [REPLACE] §1, "The practical message" paragraph

> **The practical message.** The model gives a rule conditional on two measurable
> quantities, the recovery R of a free copy and the bound Γ for a costly method. When free
> copy recovers most of the value, copy. Retraining is warranted only for assets whose value
> exceeds a threshold that lies well above the NPV threshold, and a costly transfer tool pays
> only in a bounded intermediate band and only if its cost is below Γ. Which case a firm is
> in is an empirical question for each portfolio. We illustrate the measurement on small open
> model pairs (Section 3.3). In those pairs copy left little room for a costly method after
> small upgrades, and more room after large ones; at the least favourable end of the
> confidence intervals even the large-upgrade case falls below the measured cost. These
> measurements illustrate how to apply the rule; they are not estimates of R for production
> models, and the rule does not depend on them.

### [REPLACE] §8.2, list items 1 and 3

> 1. **Measure copy first.** Reuse the existing asset on the new base model as the first step
>    and measure its recovery on a sample of tasks. By Proposition 2(a), this weakly dominates
>    immediate retraining for every asset value, because the right to retrain later is kept.
>    Compare the copied asset with the new model without any adapter: in one of our
>    illustrative pairs the copy was worse than no adapter.
>
> 3. **Buy transfer tools only against a measured Γ.** A costly tool can pay only in an
>    intermediate band of values, and only when its measured cost satisfies C_A < Γ(R_A, R_C).
>    Γ depends on the size of the upgrade and the task, and in our illustration it changed
>    sign within its confidence interval for the one case in which a tool paid. A firm should
>    therefore estimate Γ on its own assets after each major release rather than adopt a
>    policy from published benchmarks.

### Table 4 note **[AUTHOR CHECK]**

Table 4 uses R_copy = 0.57 and R_transfer = 0.78, which do not match any row of Table C.1 or
C.3. Add a note stating where they come from (for example, a cross-pair average), or replace
them with the measured values of the Pythia-160M +70k pair and say so.

### [ADD to §8.3 Limitations]

> The recovery measurements use models of 160M to 3B parameters, short training, and upgrades
> within a tokenizer. Upgrades that change the vocabulary, where a copy is not possible, are
> outside the measurements; in the model they correspond to R_C = 0, where Proposition 2
> implies that either a costly method or retraining is used.

---

## 5. IEEE TEM submission items

- **Length.** The author guidelines ask for no more than 15 formatted pages for a research
  article, including author biographies; the final-acceptance guidelines state 14. Plan for
  14 in two-column IEEE format. Move Appendices C, D, E and F to supplementary material and
  keep Appendices A and B.
- **Managerial relevance statement.** 150–200 words on the first page.
- **Format.** IEEE reference style; numbered citations.

### [INSERT] Managerial relevance statement (≈180 words)

> Enterprises that fine-tune foundation models on a provider's platform lose those assets when
> the provider retires the base model, and the common response is to retrain every asset at
> every retirement. This paper gives managers a maintenance rule that depends on two
> quantities they can measure: how much of an asset's value a free copy to the new model
> recovers, and how much more a paid transfer tool recovers. Copy first and measure; retrain
> only assets whose value exceeds a threshold that rises with the provider's release pace;
> pay for a transfer tool only when its cost is below a bound the paper derives, which holds
> only for assets of intermediate value. The paper also shows that a provider's migration
> tools should be read as a signal of faster releases, and that the firms with the most
> valuable assets, who retrain regardless, can be made worse off by those tools. For such
> firms, a contractual long-term-support commitment or a minimum notice period can be worth
> more than a better converter. Procurement and vendor management should therefore negotiate
> release terms together with tooling, rather than treat the provider's clock as given.

### [REPLACE] Abstract (≈230 words; check the system field limit before pasting)

> Firms build complementary assets, such as fine-tuned models, on foundation-model
> platforms they do not control, and the platform owner retires the base models those assets
> run on. We model post-adoption maintenance as the interaction between the adopter's real
> option and the owner's choice of release cadence and compatibility support. At each
> retirement a firm can copy its asset, which is free but imperfect, transfer it with a costly
> tool that recovers a share R of its value, or retrain it, an irreversible investment that
> expires at the next retirement. The retraining threshold rises with R, with release
> intensity, and with value volatility; a free copy weakly dominates immediate retraining, and
> a costly tool is optimal only for assets of intermediate value and only when its cost is
> below a bound Γ. An owner that captures part of enterprise surplus releases too often if
> and only if the average customer is harmed at the margin, a result that places the model in
> the literature on excessive upgrades. The maintenance channel adds two results to that
> literature: compatibility tools and release speed are strategic complements for any
> distribution of asset values, and better tools shift surplus from firms with high-value
> assets, which retrain anyway, to firms with mid-value assets. Under logit duopoly each owner
> internalizes one-third of the marginal change in customer surplus, and owners can separate
> into fast, compatible and slow, stable platforms. Recovery measured on small open model
> pairs illustrates how a firm applies the rule.

**[AUTHOR CHECK]** If you complete the retirement data before submission, add one sentence
with the estimated retirement intensity.

---

## 6. Cover letter draft

> Dear Editor-in-Chief,
>
> We submit "When the Platform Moves Underneath: Maintaining Complementary IT Assets under
> Endogenous Release Cadence" for consideration as a research article in IEEE Transactions on
> Engineering Management.
>
> Enterprises increasingly build fine-tuned assets on foundation-model platforms whose owners
> retire the underlying models on their own schedule. The paper develops a real-options model
> of how a firm should maintain such assets—copy, transfer, or retrain—and embeds it in a
> model of the platform owner's choice of release cadence and compatibility support. It
> extends the real-options analysis of technology investment under anticipated innovation,
> a line of work with a long history in this journal (Rajagopalan 1999; Santiago and Bifano
> 2005; Kauffman and Li 2005; Kamrad et al. 2013), from adoption to post-adoption
> maintenance, and connects it to the literature on excessive upgrades and planned
> obsolescence.
>
> The managerial result is a maintenance rule based on two measurable quantities, together
> with the finding that provider-supplied migration tools invite faster release and can harm
> the firms with the most valuable assets, which makes release terms a procurement variable.
>
> The manuscript is not under review elsewhere. A replication package with all code and data
> is available for reviewers.
>
> Sincerely,
> [Authors]

**[AUTHOR CHECK]** Rajagopalan (1999), Kamrad et al. (2013), Kauffman and Li (2005) and
Santiago and Bifano (2005) are listed in your references as IEEE Trans. Eng. Manag.; confirm
before keeping this sentence.

---

## 7. Remaining work before submission

1. Run the grid (yours or `revision/grid_monopoly.py`) and paste one consistent Table F.1.
2. Check the four obsolescence papers and four complementor papers against the originals.
3. Collect the retirement data (Section 3 protocol) and rewrite §3.2 and Table 3.
4. Extend the §7.7 check (open weights) to the full grid, or keep it as a remark.
5. Fix the Table 4 source note.
6. Convert to the IEEE template and cut to 14 pages.
