# Data Provenance and Permissions Statement

**Manuscript:** "Does AI Build Better AI? Compute, Capability Spillovers, and the Limits of Recursive Self-Improvement"

All data used in the manuscript are publicly available secondary data. No human subjects, proprietary data, or confidential data are involved, so institutional review board approval was not required.

| Data set | Provider | Content used | License | Retrieved |
|---|---|---|---|---|
| Benchmarking Hub | Epoch AI (https://epoch.ai/benchmarks) | Model-level scores on 56 benchmarks (4,330 results, 943 models) and benchmark metadata (random baselines, ceilings) | CC BY 4.0 | December 2026 |
| Frontier Data Centers hub | Epoch AI (https://epoch.ai/data/data-centers) | Dated capacity timelines (H100-equivalents) and listed users of frontier AI data centers | CC BY 4.0 | December 2026 |
| Data on AI Models (notable models) | Epoch AI (https://epoch.ai/data) | Developer, publication date, and estimated training compute of models | CC BY 4.0 | December 2026 |

**Processing by the authors.** The authors assigned benchmarks to five capability dimensions by content, assigned models to ten developers by the organization field, split data-center capacity equally among listed users, and hand-coded two time-varying user assignments (xAI's Colossus 1 and Colossus 2) from the sources cited in the Frontier Data Centers data set. All choices are documented in Online Appendix B and implemented in the replication code.

**Permissions.** The CC BY 4.0 license permits reuse, adaptation, and redistribution with attribution. Each data set is cited in the manuscript's references (Epoch AI 2026a, 2026b, 2026c). No additional permissions are required.

**Availability.** Raw data can be downloaded from the provider using the scripts in the replication package. The processed data and code that reproduce all results will be deposited upon acceptance and can be provided to reviewers through the editor.
