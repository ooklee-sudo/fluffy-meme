[Date]

Prof. Dr. Madjid Tavana, Lead Guest Editor  
Prof. Dr. Olga Battaïa, Prof. Dr. Yasser Dessouky, Prof. Dr. Masood Fathi, Prof. Dr. Reza Zanjirani Farahani, Co-Guest Editors  
*Annals of Operations Research*, Special Issue "Collaborative Intelligence in Operations Research: Models, Methods, and Applications"

Dear Professor Tavana and Guest Editors,

I am pleased to submit my manuscript, "Shared Signals, Shared Stealth: A Game-Theoretic Model of Coordinated Attacks and Two-Tier AI Screening on LLM Platforms," for consideration in the special issue on Collaborative Intelligence in Operations Research.

Large language model platforms screen prompts with two AI components working together: a cheap machine-learning classifier that computes a first-tier signal over traffic, and an expensive LLM guardrail that runs only when that signal crosses a threshold. Deciding when the guardrail should run is an operations problem. Screening capacity is scarce, screening congests legitimate users, and many strategic attackers adapt to whatever rule the platform sets. I model this problem as a game between a platform and multiple attackers who may act independently or be coordinated by one operator.

The paper's central finding is that the level at which the first-tier signal is computed, per account or over pooled traffic, is a key design decision. A pooled signal links attackers to one another, so independent attackers overuse their shared stealth, harm can fall as they multiply, and a platform that commits to its rule should sometimes screen less rather than more. Per-account detection is precise but lets one operator dilute detection across many accounts. Trace-driven simulations on 634,000 prompts from a public LLM service show that pooling beats per-account detection against coordinated campaigns above a size that rises with traffic.

As the call for papers requests, the abstract states how the work addresses both themes of the special issue:

- **Intelligence:** the screening system combines a learned classifier with an LLM guardrail, and its design is calibrated and tested on real traffic data.
- **Collaboration:** the paper models coordination among multiple strategic agents, along with the interaction between human operators' screening rules and automated AI tiers, and compares decentralized (per-account) with centralized (pooled) detection.

The manuscript relates most directly to the special issue's topic "Optimization and Game-Theoretic Models for Multi-Agent Systems," in particular to managing conflicts and strategic behavior in multi-agent decision-making.

This manuscript is original, has not been published elsewhere, and is not under consideration by another journal. [An earlier version of this work was reviewed at another journal and was not accepted; this version has been substantially reframed and revised.] [I have no competing interests to declare.]

Thank you for considering my submission. I look forward to hearing from you.

Sincerely,

Ook Lee  
Department of Information Systems, Hanyang University  
222 Wangsimni-ro, Seongdong-gu, Seoul 04763, Republic of Korea  
ooklee@hanyang.ac.kr
