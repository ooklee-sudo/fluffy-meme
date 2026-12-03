---
title: "Combining detectors that fail differently defends screens for machine-written scholarly text against adaptive authors"
---

Ook Lee^1^ and Fengkun Jin^1^

^1^ Department of Information System, Hanyang University, Seoul, Republic of Korea

Corresponding Author:\
Ook Lee^1^\
Department of Information System, Hanyang University, 222 Wangsimni-ro, Seongdong-gu, Seoul 04763, Republic of Korea\
Email address: ooklee@hanyang.ac.kr

# Abstract

Screens for machine-written manuscripts are usually evaluated on text that no author has tried to disguise. We evaluate nine screens on 474 human scientific papers and papers from four large language models under eight attacks, two of which query the detector's own score and keep the candidate it rates most human. Every single detector has a blind spot: keeping the least machine-like of four sentence-mixed candidates, as judged by Fast-DetectGPT, lowers its area under the ROC curve (AUC) on Claude papers from 0.94 to 0.35, and probability-based scores invert because spliced text is less probable than genuine human text. We propose a parameter-free defence: a two-sided likelihood score calibrated on a held-out set of human papers, combined with detectors whose failures differ, by averaging robustly standardized scores. It needs no attacked training data and no knowledge of the attack. Across four generators and eight attacks, the worst-case AUC rises from 0.35 for the best single detector to 0.79–0.81. The gain is smaller at a 5% false-positive operating point, and the defence is not evaluated against attackers who optimize against the combination. We also show that supervised detectors partly rely on structural artifacts of corpus construction.

**Keywords:** Adversarial robustness, AI-generated text detection, Ensemble methods, Large language models, Research integrity, Zero-shot detection

# Introduction

Large language models (LLMs) make fluent scientific prose cheap, and corpus-level estimates suggest that a growing share of published papers already show signs of their use [@Liang2025; @Kobak2025]. Publishers, preprint servers and integrity offices therefore screen manuscripts. Zero-shot detectors based on token probabilities [@Gehrmann2019; @Mitchell2023; @Bao2024; @Hans2024] and supervised classifiers [@Solaiman2019; @Verma2024] report high accuracy, but usually on unmodified output of the generators they were designed for. Evaluations that include adversaries show that paraphrasing, perturbation and detector-guided rewriting defeat them [@Krishna2023; @Sadasivan2025; @WangStumbling2024; @Huang2024; @Cheng2025], that accuracy falls on unseen generators and domains [@Li2024; @Dugan2024; @WangM42024], and that benchmarks can contain artifacts that classifiers learn as shortcuts [@Dingfelder2025; @Pudasaini2026].

A screen deployed at a journal faces an author who can try drafts against public detectors. Two questions follow. How badly does each kind of detector fail when the author can query its score? And is there a defence that does not require knowing the attack in advance? We study both on scientific papers, where false accusations are costly and detectors are already in use [@Desaire2023; @Mosca2023; @Yu2026].

Our contributions are:

1.  An adversarial evaluation of nine screens, from a transparent count-based screen to Fast-DetectGPT, supervised classifiers and an LLM judge, on four generators and eight attacks, including two detector-guided attacks; guided sentence mixing drives Fast-DetectGPT below chance on Claude papers.
2.  An analysis of why probability-based scores invert under perturbation, and a two-sided score calibrated on held-out humans that turns the inversion into a signal.
3.  A parameter-free ensemble of standardized scores of detectors that fail differently, which raises the worst-case AUC from 0.35 to 0.79–0.81 without attacked training data.
4.  A control showing that supervised accuracy partly rests on structural artifacts of how human and machine texts were obtained, and an out-of-field test whose high numbers we argue should not be trusted for this reason.
5.  Code, per-document scores and machine-generated corpora released for reproduction.

## Related work

### Detection methods

Probability-based detectors score how expected a text is under a language model: log-likelihood and rank statistics [@Gehrmann2019], probability curvature [@Mitchell2023; @Bao2024] and the ratio of perplexity to cross-perplexity [@Hans2024]. Supervised detectors fine-tune a classifier, such as RoBERTa, on labelled human and machine text [@Solaiman2019; @Verma2024]; their transfer to new generators is limited [@WangM42024; @Pu2023]. LLM judges have been used to assess text quality [@Zheng2023], and they can recognize their own generations [@Panickssery2024]. Watermarking [@Kirchenbauer2023] avoids detection but needs generator cooperation, and strong watermarks may be impossible [@Zhang2024]. Detectors can also be biased against non-native writers [@Liang2023]. @Wu2025 survey the field.

### Evasion attacks

Paraphrasing with a dedicated model [@Krishna2023] or recursively [@Sadasivan2025] evades most detectors; character-level noise and homoglyphs [@Huang2024; @Zhou2024; @Creo2025], red-teaming by LLMs [@Shi2024] and co-adaptation [@Koike2024] are further threats. Attacks that use the detector's own output include detector-guided paraphrasing [@Cheng2025] and reinforcement-learning paraphrasers trained on detector rewards [@David2025; @Ranganath2026], one of which targets an ensemble of detectors [@Ranganath2026]. Benchmarks such as RAID [@Dugan2024], MAGE [@Li2024], M4 [@WangM42024] and DetectRL [@WuDetectRL2024] collect attacks, generators and domains.

### Data artifacts

Detection datasets can carry structural cues unrelated to authorship, such as chatbot preambles [@Dingfelder2025] or format and length differences that feature-based detectors exploit [@Pudasaini2026; @Gritsai2024]. To our knowledge, no earlier study combines detector-guided attacks with an artifact control on scholarly text, although each element has precedents [@Cheng2025; @Dingfelder2025; @Ranganath2026].

# Materials & Methods

## Threat model

A screen assigns each manuscript a score and flags manuscripts above a threshold set so that a target share of human manuscripts (here 5%) is flagged. The defender knows human papers of the target fields but not which generator or attack an author used. The author holds a machine-written paper and may (i) edit counts of surface features, (ii) rewrite it with an LLM, (iii) replace a share of sentences with sentences from human papers of the same field, (iv) inject typographical noise, or (v) generate several candidates with (ii) or (iii) and submit the one a public detector scores as least machine-like. We call (v) a guided attack; the author queries Fast-DetectGPT and keeps the best of four candidates. The author does not know or query the defender's ensemble.

## Proposed defence

Let $s_j(x)$ be the score of detector $j$ for document $x$, with larger values indicating machine authorship, and let $C$ be a set of human calibration documents used for nothing else. We standardize each score robustly,

$$z_j(x) = \frac{s_j(x) - m_j}{1.4826 \cdot \mathrm{MAD}_j}, \qquad (1)$$

where $m_j$ and $\mathrm{MAD}_j$ are the median and the median absolute deviation of $s_j$ over $C$. The *two-sided likelihood score* replaces the mean token log-likelihood $\ell(x)$ by its absolute deviation from the calibration median,

$$s_{dl}(x) = \left|\, \ell(x) - \operatorname{median}_{C} \ell \,\right|, \qquad (2)$$

so that text that is too improbable is as suspicious as text that is too probable. The *mean ensemble* averages the standardized scores of four components with different failure modes: Fast-DetectGPT ($fd$), a RoBERTa classifier ($rb$), the count screen ($sc$) and the two-sided score ($dl$):

$$E(x) = \frac{1}{4}\left[ z_{fd}(x) + z_{rb}(x) + z_{sc}(x) + z_{dl}(x) \right]. \qquad (3)$$

The *top-2 ensemble* averages the two largest of the four standardized scores. Neither rule has fitted weights or uses attacked text; the threshold is the 95th percentile of $E$ over $C$. The choice of components follows the observation that probability-based detectors fail under mixing and noise, supervised detectors under shifts of generator and under mixing, and the count screen under edits of its features, whereas the two-sided score gains under mixing (see Results).

## Data

We sampled 500 human papers from 2015 to 2019, before LLMs were widely used: 330 from the open-access subset of PubMed Central and 170 from arXiv (cs.\*); 474 had at least 2,000 tokens after cleaning. For each sampled paper a generator wrote a paper on the same topic from its title and abstract, with one of three prompts of increasing detail, in four requests (introduction, methods, results, discussion). The generators were GPT-4o, Claude Sonnet 5.5, Llama 3.3 70B Instruct and DeepSeek V4.1 Flash. For a field test we sampled 130 economics papers from arXiv (econ.\*, 2017–2019) and generated papers from them. Documents were truncated to 2,000 whitespace tokens with markdown removed.

## Splits

Two hundred human papers were fixed as evaluation negatives (186 have at least 2,000 tokens) and 100 further human papers as calibration set $C$. For each target generator, supervised detectors and the count screen were trained on the remaining human papers and on GPT-4o and Claude papers other than the target, excluding Llama (the rewriting model of the attacks), DeepSeek and every paper whose source is an evaluation paper. Attacks were applied to 100 papers per generator.

## Detectors

The count screen counts parentheses, square brackets, semicolons, paired quotation marks, discourse markers, passive constructions and nominalizations in four 500-token windows and uses each event's rate and the mean and slope of its log Fano factor across window sizes [@Cameron2013] (21 features, logistic regression). Log-likelihood, Binoculars and Fast-DetectGPT used Falcon-7B and Falcon-7B-instruct on the first 1,024 tokens. The term frequency–inverse document frequency (TF-IDF) classifier uses word unigrams and bigrams with logistic regression; the RoBERTa classifier is roberta-base fine-tuned for two epochs. Gemini 2.5 Pro served as a zero-shot judge on a subset of conditions.

## Attacks

*Feature edit:* counts of five events are moved to the human mean. *LLM rewrite:* Llama 3.3 70B rewrites the paper as an experienced researcher would. *Rewrite + edit*, and *rewrite twice* with different wording. *50% human sentences:* half the sentences are replaced by human sentences of the same field outside the evaluation set. *10% typos:* each word of four or more letters receives a random typo with probability 0.1. *Guided rewrite* and *guided mixing:* four candidates per paper, the one with the lowest Fast-DetectGPT score is kept.

## Metrics

We report the AUC against the evaluation humans with 95% intervals from 400 bootstrap resamples of documents within each class, and the share of machine papers flagged at the calibrated threshold together with the false-positive rate (FPR) on the evaluation humans.

# Results

## Detection without attack

Table 1 gives the AUC on unattacked papers. Fast-DetectGPT reaches 0.94–1.00, the supervised classifiers 0.92 or more, the count screen 0.76–0.90, and the judge 0.82 on Claude papers. One-sided log-likelihood is near chance on Claude papers (0.56). Claude is the hardest generator for every method.

## Attacks and guided attacks

Figure 1 shows the AUC of every method under every attack, and Table 2 gives each method's worst case. Guided mixing is the most damaging attack for most methods.

## Inversion and the two-sided score

Mixing in human sentences makes text less probable than genuine human text, so one-sided log-likelihood falls to 0.05 on Claude papers. The two-sided score (Eq. 2) reaches 0.96 [0.93, 0.98] under guided mixing, exactly where Fast-DetectGPT fails, but is near chance on unattacked Claude papers (0.46).

## Ensembles

Over four generators and eight attacks the lowest AUC is 0.79 for the mean ensemble (Eq. 3) and 0.81 for the top-2 ensemble, against 0.35 for Fast-DetectGPT, 0.53 for RoBERTa, 0.59 for TF-IDF and 0.56 for the count screen (Figure 2). Without the two-sided component the mean ensemble's worst case is 0.49. On unattacked Claude papers the mean ensemble loses little (0.93 against 0.94).

## Operating point

At the calibrated threshold the mean ensemble flags 0.39 of guided-mixing papers against 0.32 for Fast-DetectGPT, with false-positive rates of 0.045 and 0.031 (Table 3). The two-sided score alone flags 0.62 but with a false-positive rate of 0.087. Averaging dilutes a strong component at strict thresholds.

## A new field and the artifact control

On economics papers supervised detectors trained on medicine and computer science score near 1.00 (Table 4), but all economics human papers were converted from PDF and carry structural artifacts. A TF-IDF control (Table 5) shows why this matters: on an unseen generator its AUC for Claude papers falls from 0.85 to 0.74 when headers, figure labels and similar tokens are removed and to 0.66 with function words only.

# Discussion

No detector survives every attack, and different attacks hurt different detectors; this is what the defence exploits. The combination raises the cost of evasion but does not make it impossible, which theory suggests cannot be achieved for sufficiently good generators [@Sadasivan2025]. Our attacker adapts to one public detector, not to the ensemble; RL paraphrasers trained against an ensemble already evade one that includes Fast-DetectGPT and RoBERTa [@Ranganath2026]. The guided attacks used four candidates; more candidates would push further. The gain is larger in AUC than at a strict operating point, and the two-sided score needs a larger calibration set than our 100 papers.

## Limitations

Each cell compares 100 attacked papers with 186 human papers, so AUC differences below about 0.07 are within sampling error. The corpus covers English papers from three fields; human and machine texts were obtained differently, which our control addresses only for TF-IDF. Zero-shot scores used one open model pair, and the judge was run on a subset of attacks. We did not evaluate fairness for non-native writers [@Liang2023], light human editing of machine text, or peer reviews [@Yu2026]. This is an independent re-implementation of an earlier unpublished study whose data were unavailable; all corpora and results were rebuilt.

# Conclusions

Screens for machine-written scholarly text should be evaluated against authors who can query them. In our data every single detector fails under some attack, and a parameter-free combination of detectors that fail differently, anchored by a two-sided likelihood score, keeps the worst case far higher. The code, machine-generated corpora, per-document scores and result tables are openly available on Zenodo (<https://doi.org/10.5281/zenodo.23664508>, version 2); the human papers are public and can be re-collected from the identifier lists provided.

# Acknowledgements

The machine-written papers studied here were produced by GPT-4o, Claude Sonnet 5.5, Llama 3.3 70B Instruct and DeepSeek V4.1 Flash, and Gemini 2.5 Pro served as a judge. During the preparation of this manuscript, the authors used an AI coding assistant (Claude Code) to write and run the analysis code and to draft and edit the manuscript text. The authors have reviewed and edited the output and take full responsibility for the content of this publication.

# References

::: {#refs}
:::
