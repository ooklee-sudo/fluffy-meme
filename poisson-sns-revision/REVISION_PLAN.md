# Access-2026-55269 — Revision plan

"Event-Driven LLM-Agent Simulation for Pre-Testing Social Media Seeding Strategies"
Decision: reject and resubmit (09 Dec 2026). **Only one resubmission is allowed**, so every concern has to be fully closed.

## 1. Triage

There are 21 concerns: R1 (8), R2 (7, plus a references note) and R3 (6). They fall into three groups:

| Type | Concerns | Effort |
|---|---|---|
| **A. New experiments** (cannot be answered in prose) | R2.1, R2.2, R2.3, R2.4, R1.1, R1.5, R1.7, R2.6, R3.6 | Main work |
| **B. Analysis / documentation of existing work** | R1.3, R1.4, R1.6, R2.5, R3.3, R3.5, R1.2 | Moderate |
| **C. Editorial** | R1.8, R2.7, R3.1, R3.2, R3.4, R2-refs | Small |

Reviewer 2 is the decisive reviewer ("Not technically sound"). Their five points (R2.1–R2.5) set the outcome. The most dangerous is **R2.5** (Table II's variance-to-mean ratio of 79.8 does not match 350.5 in the submitted archive, and the archive is incomplete), because it reads as a reproducibility problem. Fix it at the root: **one codebase, all four studies regenerated from it, and the full archive submitted.**

## 1b. Findings from the Study 4 archive (checked 10 Dec)

* The archive is **Study 4 only**. `poisson_sns.py` describes itself as an implementation "from the manuscript specification"; it has no seeding, Hawkes fitting or LLM-table code.
* Rerunning it (30 s on 4 CPUs) reproduces `study1_real_validation.json` **exactly**, including VMR 350.5.
* **The source of R2.5.** `analyze.py` computes the VMR on `posts % 24`, i.e. 72 h folded into 24 hour-of-day bins. On the same IPP runs:
  * 72 consecutive hourly bins give 124.9;
  * removing each run's mean daily profile gives **8.1** (HPP 0.7, polling 0.4).

  So the reported "clustering" was mostly the daily cycle. Redefine burstiness as the VMR of residuals after removing the daily profile, and report the raw value alongside it.
* **Confirmed from the code:**
  * Emotions are drawn i.i.d. at each oracle call (R2.6).
  * HPP and polling never receive stimuli (R2.2). Their posting volume is ~15 k vs ~34 k for IPP, the 2.27× ratio the reviewer cites.
  * Relevance enters twice, once in the rating and once as r in Eq. (2).
  * IPP volume varies widely between seeds (42 k–59 k events per 72 h): a sign of near-criticality.
* **Surrogate coefficients** (now in the R1.3 response): b0 = −2.87, leisure 1.6 × {0.2, 0.5, 0.6, 1.0}, feed 0.9 × min(n, 3)/3, relevance 1.4, notification 1.1, emotion 0.8 × {0.9, 0.6, 0.8, 0}.

## 2. Experiments to run (one codebase, fixed seeds)

| ID | What | Answers | Design |
|---|---|---|---|
| **E0** | Consolidate code; regenerate every table and figure from a single `make all` | R2.5, R1.3 | Studies 1–4, Hawkes MLE fitting, LLM rating table and prompts, seeds. Recompute Table II; if its VMR changes, report the new value. |
| **E1** | Harmonize topology | R2.4, R3.6 | Main configuration N = 2,000, m = 3 for **all** studies; keep N = 800, m = 5 as a robustness row. Report the branching ratio η̂ for each. |
| **E2** | Seeding under all schedulers | R2.1 | Study 2 (concentrated vs distributed vs random-3) under IPP, HPP and polling, both native and rate-matched. Same networks and seeds. 40 paired replications. |
| **E3** | Rate-matched baselines plus ablation | R2.2, R1.7 | HPP and polling with per-agent rate = that agent's realized IPP rate. Add an ablation: IPP circadian-only (S ≡ 0), and IPP with a flat baseline plus stimuli. Report reply-delay median, share within 5 min and KS D. |
| **E4** | Seed accounting and audience overlap | R2.3 | Report adoption (i) among non-seeds, (ii) normalized by the susceptible pool N − \|seeds\|. Report the unique audience (union of followers) for both conditions; add a matching on unique audience instead of link sums. |
| **E5** | Power and sensitivity at ≥ 40 replications | R2.4, R1.4 | Rerun Table V with 40 replications per configuration (base row = Table III seeds), Holm correction across configurations, and median differences with BCa CIs. Add a power statement. |
| **E6** | S_max × κ (× p_view) grid | R1.5 | S_max ∈ {1.5, 2, 2.5, 3, 4, 5, ∞} × κ ∈ {0.10, 0.12, 0.16, 0.20, 0.25}. Report events per 24 h, share of runs that blow up, η̂, and the seeding difference and sign. Make a heat-map figure. |
| **E7** | LLM oracle repeatability | R1.1, R2.6 | Take a stratified subset (e.g., 320 of 1,600 states), rate it 5× with the same model using reshuffled batches, and 1–2× with other models (available through OpenRouter in this environment). Report ICC(2,1), ICC(2,k), within-state SD and a batch-composition effect. Propagate to decisions by rerunning Study 3 with each table. |
| **E8** | Persistent state and situated LLM | R2.6, R1.2 | (a) Replace i.i.d. emotions with a Markov chain (e.g., hourly persistence 0.8–0.9). (b) Optional small online-LLM run (e.g., N = 200, LLM sees real post text and short memory) compared with the lookup table on the same seeds. |
| **E9** | Two-timescale / session decay | R1.7 | Mixture kernel (τ₁ ≈ 5–10 min, τ₂ = 1 h) or on/off session state. Check reply delays against Bluesky and whether the seeding verdicts are unchanged. |
| **E10** | Time-zone check (optional but strong) | R1.6 | Bluesky subset by language with concentrated time zones (e.g., `ja` → JST) gives a quasi-local-clock profile to test phase. |

Two analytic points worth putting in the paper and the response:
* **Near criticality**, mean cascade size per seed ≈ 1/(1−η): η = 0.95 gives 20 and η = 0.98 gives 50. The variance of cascade size ∝ η/(1−η)³ is ~16× larger at 0.98 than at 0.95. This explains *why* small parameter changes (R1.5), topology changes (R2.4) and implementation differences (R2.5) move magnitudes and burstiness. It does not excuse the discrepancy, but it frames it.
* **Rate matching** (R2.2) is the decisive test of whether reactivity (not volume) produces the IPP delay advantage. Report the result honestly whatever it is. If the advantage disappears under rate matching, rewrite the RQ1 claim around the diurnal cycle and reactivity, not volume.

## 3. Decisions only you can make

1. **Framing (R2.6).** Either retitle (e.g., *"Event-Driven Agent Simulation with an LLM Intensity Oracle for Pre-Testing Social Media Seeding Strategies"*) and moderate "LLM-agent" throughout, or run E8(b) to show situated LLM reasoning matters. I recommend doing **both** the retitle and E8(a), and E8(b) only if budget allows. A title change at resubmission is allowed.
2. **If E2 shows the seeding ranking is unchanged across schedulers**, the claim in Section II-A ("whether the timing assumption changes the decision") must be restated as: the timing assumption changes *speed and variability estimates* (t₁₀, t₅₀, SD) but not the scale ranking. That is still a contribution, but say it plainly.
3. **Author list.** No byline change is planned (single author), so the *Request for Byline Change* form is not needed.

## 4. Things I need from you

* Manuscript **source** (Word or LaTeX) to make the edits and the highlighted PDF.
* The **original Studies 1–3 code** (the code behind Tables II–V), plus the Study 4 archive and the LLM rating table. Reimplementing from the paper would create a third implementation and worsen R2.5.
* Facts only the code can confirm (marked `[[CHECK]]` in the draft response):
  * whether seed accounts count as adopters;
  * the surrogate coefficients;
  * whether Fig. 2 used 3 or 5 runs;
  * why Study 1 used N = 800.

## 5. Editorial fixes (no data needed)

* **R3.4 / R1.8:** stray equation fragments: "…US Eastern time … users are.κS_max p_view" (Sec. IV-F) and "(S_max p_view r* = 0.65 to 0.85)" (Study 4 discussion, before Table VII). Both are leftover equation objects; delete them.
* **R1.8:** Table II "Pearson r" column (−0.25/−0.08 broken across lines), Tables IV/V wrapping inside numbers ("+157 (<.001)"), Eq. (2) broken across lines, Fig. 1 text too small; IEEE math italics.
* **R2.7:** Fig. 2 caption "three 72-hour runs" vs five replications.
* **R3.1:** define SNS (social networking service) at first use, including the name "Poisson-SNS" and the Appendix B prompt.
* **R3.2:** cite Tables III, IV and V in the text, in order, before they appear; audit all tables and figures.
* **Other inconsistencies spotted:**
  * Acknowledgment says "The authors reviewed…" for a single author.
  * Running header is split ("…Pre-Testing Social / Media Seeding Strategies").
  * "VOLUME XX, 2017" on page 1.
  * ~~Sec. III-E 14,830 vs Table VI 34 k~~: resolved by the code. 14,830 counts all events including likes; Table VI counts posting events only. Say so in both places.
* **References [7]–[9]:** my quick search found no peer-reviewed versions of S3 (arXiv 2307.14984) or Törnberg et al. (arXiv 2310.05984). Zhang et al. (arXiv 2411.01143) may have a 2025 proceedings version. Check Google Scholar or DBLP before resubmitting.

## 6. Resubmission package (checklist)

- [ ] Response to reviewers (draft: `Response_to_Reviewers_DRAFT.docx`); fill every `[[...]]`
- [ ] Highlighted PDF (yellow; every change, including grammar)
- [ ] Clean Word/LaTeX source + clean PDF
- [ ] Supplementary zip: **complete** code (Studies 1–4, Hawkes MLE, LLM ratings, prompts, seeds, README with one-command reproduction)
- [ ] Grammar pass; IEEE math formatting; references in citation order
