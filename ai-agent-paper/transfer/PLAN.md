# Do planted errors predict natural errors? Plan

AI agents only. No human participants. Purpose: test the procedure of Section 5.3 on natural errors at scale.

**Material.** Reference lists that IS journals deposit in Crossref, compared by program with the Crossref record of the cited work. A trial with 48 papers from I&M, DSS, MISQ and JSIS gave 958 references that could be compared, 19 of them with a difference (2.0%). Forms included swapped digits, "1" in place of an article number, a wrong volume or year, a misspelled author and a wrong DOI. A larger draw of about 400 papers should give 150 or more. ISR, EJIS and JMIS deposit too few usable fields.

**Ground truth.** A difference in volume, first page, year (more than two years) or first author. Each is checked by rule for harmless variants (diacritics, Roman numerals, page prefixes, issue numbers in the volume field, given name in place of family name). Records of the same work under a changed title are left out. A DOI that leads to another work is a form of its own. A difference may come from the authors, the publisher's deposit or the cited record. We call it an irregularity, not an author's error, and report counts only.

**Split.** Papers are split at random into a *discovery* half, used to list forms and their frequency, and a *held-out* half, used only for the final test.

**Arms, same four models**

1. *Imagined errors:* volume, page or year shifted by one or two, as in the first application.
2. *Sampled errors:* forms from the discovery half, planted in proportion to their frequency.
3. *Natural irregularities* of the held-out half, untouched.

Lists of 60 references each with 10 differences, the same instructions in all arms, 120 errors per model in arms 1 and 2 (12 lists each). Natural irregularities: all in the held-out half, each cited work once.

**Hypotheses**

- H1. The gap between the planted and the natural detection rate is smaller with sampled than with imagined errors (difference of absolute gaps, averaged over models, 95% interval above 0).
- H2. With sampled errors, the gap is within 10 points for every model.
- H3. The bound (1 - u) d from Section 5.3 does not exceed the natural detection rate for any model.
- H4. Checks accepted at 90% on sampled errors miss fewer natural irregularities than checks that are rejected.

If H1 or H2 fails, the paper reports that sampling the forms does not solve the problem.

**Limits known in advance.** One task type (reference checking). It tests the transfer from planted to natural errors, not other research tasks. Models may have seen the papers.

**Conduct.** One calibration list, plan fixed and committed, then one run. Expected cost 1 to 2 USD, cap 3 USD. No journal, paper or author is named with an irregularity.

## Fixed before the main run

Comparison by `forms.py`, lists by `app.py`, analysis by `analyze.py`. The harmless variants were defined while reading differences from both halves, before any agent saw a list; no form was chosen by agent results.

```
papers 475 comparable 12049 irregular 255 discovery 148 held out 92 clean 3638 3515
discovery forms [('page_one_for_article_number', 69), ('page_typo', 17), ('page_other', 15), ('page_one', 12), ('article_number_or_id', 11), ('year', 7), ('volume_typo', 5), ('other_work', 3), ('author_coauthor_first', 2), ('volume_other', 2), ('volume_other+page_other', 2), ('author_other', 1), ('author_coauthor_first+year', 1), ('volume_typo+page_other', 1)]
held-out forms [('page_one_for_article_number', 32), ('page_other', 13), ('page_typo', 12), ('page_one', 8), ('year', 8), ('volume_typo', 5), ('other_work', 4), ('volume_other', 4), ('volume_other+article_number_or_id', 2), ('volume_year_or_number', 1), ('author_other+year+volume_other+page_other', 1), ('author_coauthor_first', 1), ('volume_other+page_typo', 1)]
unseen share u = 3/148 = 0.020
lists Counter({'imagined': 12, 'sampled': 12, 'natural': 10, 'cal': 1})
```

The form "1 in place of an article number" makes up almost half of all irregularities, so every result is also given without it (exploratory).

Calibration (one list, four models, cost 0.01 USD): all planted errors flagged, one false alarm. Because the cost is low, every list is checked three times by each model, and the three runs are pooled. Intervals resample lists.

## Follow-up, planned after the main results were seen

The main material held only references with both a volume and a first page. This left out the form that agents passed in the application (Section 6.6 of the paper): no volume, and the pages of the advance version or an article ID. `collect_novol.py` draws references with a first page but no volume from the same four journals (240 most recent papers each). Those whose first page also differs from the record form the natural set (19 works, all used).

- *Planted:* 60 clean references with the volume removed and the first page set to 1 (6 lists of 60 with 10 each).
- *Natural:* the 19 works in 2 lists of 60.
- Same prompt, models and three runs per list. Expected cost 0.2 USD, within the cap of 3 USD in total.
- F1. The planted rate for this form is within 10 points of its natural rate, for every model.
- F2. The rate from imagined errors in the main run (volume or page shifted) is more than 10 points above the natural rate of this form, for at least two of four models.

If F2 fails, agents also flag this form here, and the failure in the application needs another explanation.

## Rule test, planned after the follow-up

In the follow-up, 4 of the 19 natural cases turned out to be a volume and a page run together ("10422" for volume 10, page 422). The agents read them correctly, so they are no fair test; results are given with and without them. For the other 15 the natural rate is about 94%, so the form alone does not explain why agents passed such cases in the application. The logs that passed a case mostly name the difference and call it acceptable. We therefore test whether the wording of the rule is the reason.

- *Old rule:* unchanged prompt. *Explicit rule:* one added sentence: "A reference that leaves out the volume, or that gives other pages or another article number than the record, is a problem, also when it cites the advance version."
- *Application:* the reference check on the three unchanged copies of the published table, seven natural irregularities, four models, three new runs with each rule (504 judgments).
- *Follow-up lists:* the same 8 lists, four models, one run with the explicit rule, compared with the three runs under the old rule.
- R1. The explicit rule raises the flagged share of the seven irregularities (difference above 0, interval over the seven references).
- False alarms are reported for both rules. Expected cost 0.4 USD.
