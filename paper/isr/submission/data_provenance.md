# Data Provenance and Permissions Statement

**Manuscript:** "When IT Produces Its Own Complement: Compute, AI Capability Spillovers, and the Limits of Recursive Self-Improvement"

All data used in the manuscript are publicly available secondary data. No human subjects, proprietary data, or confidential data are involved, so institutional review board approval was not required.

| Data set | Provider | Content used | License | Retrieved |
|---|---|---|---|---|
| Benchmarking Hub | Epoch AI (https://epoch.ai/benchmarks) | Model-level scores on 56 benchmarks (4,330 results, 943 models) and benchmark metadata (random baselines, ceilings) | CC BY 4.0 | December 2026 |
| Frontier Data Centers hub | Epoch AI (https://epoch.ai/data/data-centers) | Dated capacity timelines (H100-equivalents) and listed users of frontier AI data centers | CC BY 4.0 | December 2026 |
| Data on AI Models (notable models) | Epoch AI (https://epoch.ai/data) | Developer, publication date, and estimated training compute of models | CC BY 4.0 | December 2026 |
| Model usage statistics and catalog | OpenRouter (https://openrouter.ai) | Publicly displayed 30-day usage per model (requests, tokens, tool calls), top applications per model with categories, and public model catalog (prices, context length, open weights, listing date); aggregate statistics only, no user-level data | Publicly displayed; use subject to OpenRouter terms of service | December 5, 2026 |

**Processing by the authors.** The authors assigned benchmarks to five capability dimensions by content, assigned models to ten developers by the organization field, split data-center capacity equally among listed users, and hand-coded two time-varying user assignments (xAI's Colossus 1 and Colossus 2) from the sources cited in the Frontier Data Centers data set. For Study 2, the authors matched platform listings to capability estimates by normalized model name and classified application categories as agentic or non-agentic. All choices are documented in Online Appendices B and F and implemented in the replication code.

**Permissions.** The CC BY 4.0 license permits reuse, adaptation, and redistribution of the Epoch AI data with attribution. The OpenRouter statistics are aggregate figures that the platform displays publicly; they contain no personal or user-level data. Redistribution of the collected raw files in the replication package will follow OpenRouter's terms of service, and the authors will seek permission if required. All data sets are cited in the manuscript's references (Epoch AI 2026a, 2026b, 2026c; OpenRouter 2026).

**Availability.** Epoch AI data can be downloaded from the provider using the scripts in the replication package. OpenRouter reports only the most recent 30 days, so the collected platform files will be archived with the replication package, subject to the provider's terms. The processed data and code that reproduce all results will be deposited upon acceptance and can be provided to reviewers through the editor.
