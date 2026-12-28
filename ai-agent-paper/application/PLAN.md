# Application to a real IS coding table: analysis plan

Committed after one calibration copy and before the main run. Code: `fetch.py`, `app.py`, `analyze.py`; `check.py` tests the generator.

AI agents only. No human participants.

**Material.** Literature repository of Bartosiak and Piccoli for a paper on types of digital nudges, forthcoming in the *Journal of the Association for Information Systems* (https://zenodo.org/records/21535693, CC BY 4.0). 213 papers in four types (IT-enabled 114, profile-driven 54, responsive 29, environment-aware 16), each with year, context, description and analysis, and 213 references. OpenAlex records were accepted if title and first author matched: 145 records. Check D covers the 107 rows whose citation points to one reference with an abstract of more than 40 words.

**Questions**

1. Can the whole method be carried out on a real table, from appraisal to a complete delegation record?
2. Does the detection rate measured with planted errors agree with detection of irregularities that arose naturally?

**Known natural irregularities.** A program compared citations, years and references and looked for empty cells before any model saw the table. It found 12: three citations that do not match a reference exactly, one year that differs from the citation, and eight empty analysis cells. They are withheld from the verifiers and serve as the natural test. They are irregularities, not proven errors. For check C, a program found seven references that state a volume or first page different from the public record; most are advance page numbers. They serve as natural cases for C.

## Steps

**1. Appraise**

| Check | Standard | Delegated? |
| --- | --- | --- |
| A. Every citation has its reference, and the reverse | the table itself | yes |
| B. Year agrees with citation; no empty cells; no paper twice | the table itself | yes |
| C. Reference details | public bibliographic record, where found | yes |
| D. Context and description fit the paper | abstract, where found | yes |
| E. Type fits the analysis text | the authors' definitions; needs judgement | as options only |

**2. Assign.** One written brief per check: sources, required log, no changes to the table. Checks that a program can compute (A and B) are also run by program, as rule 4 demands; the agents run them as well because they supply the natural test.

**3. Verify**

- *Test the checker.* Ten copies of the table, 15 planted errors in each, three per check. This gives 30 per check and 150 in total. Naturally irregular rows are never used for planting. For E, only rows are moved whose analysis text plainly contradicts the new type.
- *Run on the real table.* Three independent runs per model on the unchanged table.
- *Acceptance rule, set in advance.* A verifier's log is accepted for a check if it flags at least 28 of 30 planted errors (one-sided 95% lower bound of the detection rate about 0.80). Otherwise that check is reported as not verified by agent.
- Four models as before: 40 test runs and 12 real runs.

**4. Disclose.** The six-field record, with detection rate per check and the audit bound widened by its lower bound.

## Analysis

- Detection of planted errors per model and check, with exact intervals.
- Detection of the 12 natural irregularities per model, next to the planted rate for A and B. With 12 cases this is descriptive; no hypothesis test. The method is contradicted if a verifier accepted for A or B misses more than a third of the natural irregularities of that check.
- New flags on the real table. For A to C a program compares them with the table or the public record. For D and E they are reported as disagreements and never as errors.
- False alarms on rows without a planted error or known irregularity, sampled and compared with the source.

## Conduct

- The table's authors are not named as having made errors. Results are given as counts. The author of this paper decides whether to inform them before submission.
- One calibration copy, not reused. Then the plan is fixed and committed, then one run.
- Spending cap 4 USD including calibration; expected 2 to 3 USD.

## Changes after calibration, before the main run

- Calibration (4 models, one copy, 0.14 USD): no failed calls, all logs complete. All 12 natural irregularities and all planted errors were flagged except one swapped content, missed by two models. A ceiling for checks A and B is therefore likely.
- That swapped content was nearly true of the paper it was planted in. Swapped contents must now come from a row that shares no topic word with the paper. This makes check D easier. Calibration scores refer to the old rule.
- Rows moved to a wrong type are limited to analyses that say plainly that the nudge is static or uses no digital object property, or, for environment-aware rows, that name location or sensors. Two such rows are used in two copies because candidates ran out.
- Rows whose citation fits several references are not used for planting.
- The type definitions given to the verifier were written by us from the public description of the table and are not the authors' own wording.
- For D and E, disagreements are counted for units that a model flags in at least two of three runs.
