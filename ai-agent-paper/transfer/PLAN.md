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
