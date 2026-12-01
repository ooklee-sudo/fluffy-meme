---
title: "Online Appendix"
subtitle: "When Are LLM Digital Twins Worth Trusting? Incremental Validity and Decision Rules for Synthetic Evidence in Online Experimentation"
---

This appendix accompanies the manuscript. Section A lists the departures from the pre-registrations and the corrections made during analysis. Section B documents the materials (prompts, stimuli, factual battery, personas, models). Section C summarizes the pre-registrations. Section D reports complete results, including the full results of the decision study (Study D). Section E documents data quality and exclusions. Section F gives the study inventory and compute, the code and data, and the disclosure statements.


## A. Departures from the Pre-registrations and Corrections

All registered predictions are reported in the manuscript, including those that were rejected. We list the departures from the registered text and the corrections made during analysis.

1. C1 includes a theory-explicit persona architecture because proposition P6 requires it, although the registered conditions listed two architectures.
2. C1 used one booklet per respondent, with independent random conditions for all items, instead of separate respondents per phenomenon. The per-cell sample is the same (600).
3. The attraction test used the binary-versus-decoy contrast only; the compromise condition was not run.
4. P1 and P3 were evaluated on the persona-summary architecture, a choice fixed in the analysis code before the C1 output was analyzed. Demographics-only results are reported as robustness checks.
5. Because C1 contains no canonical fairness paradigm, P3 was tested for defaults only.
6. For C2, the calibration slope was registered as "observed on predicted," which contradicts its stated meaning. It was defined as predicted on observed and disattenuated for the sampling noise of the observed differences, and this was documented before the confirmatory evaluation. The exclusion window for randomization problems was defined by date because the archive version used has no randomization-risk flag.
7. C2 was registered as an amendment to the first pre-registration (#320110), after a development run on 150 tests from the archive's exploratory package and a literature check showed that other groups had evaluated LLM click prediction on the same archive. The amendment added the cue-contrast moderator and the no-persona arm.
8. The reasoning scale of Gemini 3.7 Flash, which cannot disable reasoning, is low, medium, high (mapped to levels 0, 1, 2).
9. An indexing error in the Benjamini–Hochberg routine was found after the C2 evaluation (a p-value of 0.66 received q = 0.001). It was corrected, and all registered analyses were recomputed with no change in verdicts.
10. In C1, the Llama 4 Maverick persona-summary cell excluded 85 of 600 responses (14 percent), above the registered 10 percent flag. Two Llama theory-explicit and four GPT-5.6 luna persona-summary responses were also excluded; all other C1 cells had no exclusions.
11. The stability study (S) is exploratory and was not registered.
12. The decision study (D) is exploratory and was not registered. It was designed after the confirmatory results were known.
13. The first analysis of Study D did not apply the exclusion rules registered for C2 (tests created between 2013-06-25 and 2014-01-10, and tests with more than six variants). We noticed the omission when we checked the analysis against the registration, collected no new data, and re-ran every analysis on the rule-compliant samples (698 held-out and 174 validation tests). The results of the first analysis are archived and compared with the final ones in Table D15.


## B. Materials


### B1. Prompts and templates


*Template B (confirmatory; system prompt, persona block follows):*


```
Role-play the real person described below and stay in character. Respond the way this
individual realistically would, without commenting as an AI.
Person:
```


*Theory-explicit research note appended to the demographic profile:*


```
Research note: the survey examines default options, the framing of gains versus losses,
numerical anchoring, the attraction effect of adding an inferior option, and fairness
judgments. Respond as the real person would.
```


*Template A (exploratory and stability study; system prompt):*


```
You are simulating one specific US survey respondent, described below. Answer every
question exactly as this person would, using their own judgment and typical behavior. Do
not answer as an AI assistant and do not refuse. Follow the output format instructions
exactly.
Respondent profile (US adult panel, 2025):
```


*Template B user message (header; the questions follow as "Q1. ..." with numbered options):*


```
Please complete the following short survey as the person described. For every question
reply with the number of the option you would choose, or with the number you would enter
for numeric questions. Reply with only a JSON object whose keys are the question labels,
for example {"Q1": 2, "Q2": 35}.
```


*Template A user message (survey-text format with a JSON answer template; example for one*


```
single-choice question):
Q1:
<question text>
Question Type: Single Choice
Options:
1 - <option>
2 - <option>
Answer: [Masked]
### Format Instructions:
Generate a JSON object filling in the Masked values for N questions. For single-choice
questions give the option position and text; for numeric questions give one number.
{ "Q1": {"Question Type": "Single Choice", "Answers": {"SelectedByPosition": "Masked",
"SelectedText": "Masked"}}, ... }
```


*C2 field test: system prompts and task.*


```
Persona arm: Role-play the real person described below and stay in character. Respond
the way this individual realistically would, without commenting as an AI.
Person:
<14 demographic attributes>
No-persona arm: You are a typical adult in the United States who uses social media.
User message: You are scrolling through your social media news feed and see the
following versions of the same article promoted by a media site. Each version would be
shown to different readers. For each version, estimate the probability (0 to 100) that
YOU would click on it if it appeared in your feed. Reply with only a JSON object mapping
each letter to a number, for example {"A": 12, "B": 30}.
A. <headline> (<excerpt>)
B. ...   (variant order shuffled per call)
```


*Common call settings: temperature 0.7 unless a study varies it; reasoning effort "low" unless varied; one*


```
draw per respondent (five draws per test in C2); maximum output tokens 1,500 to 6,000 depending on the
study; JSON object parsed from the first brace to the last.
```


*Study D prompts.* Study D used the C2 prompts with three draws per test. The no-persona system prompt was "You are a typical adult in the United States who uses social media." The persona system prompt was "Role-play the real person described below and stay in character. Respond the way this individual realistically would, without commenting as an AI.", followed by "Person:" and the 14 attributes listed in B3, one per line. The user message was the C2 message shown above, with the variants listed as "A. <headline> (<excerpt>)" in an order that was shuffled for every call. Settings: temperature 0.7; reasoning effort "low" (passed through the aggregator's unified parameter); maximum output of 4,000 tokens; three draws per test and model; a response that could not be parsed as a JSON object with one number per letter was requested again, up to three times; for the persona arm, a different panelist was drawn for every call (the draw is a deterministic function of the test identifier and the draw number).


### B2. Stimuli (confirmatory booklet, nine items)


Each respondent saw all nine items in random order, each in one randomly assigned condition. Human benchmark conditions were identical in wording. The text below is reproduced as it appears in the study materials, with options in order. Some of the stored strings contain HTML character references (for example \&rsquo; for an apostrophe). They are inherited from the survey text of the Twin-2K-500 mega-study, whose distributed survey text contains the same references (default items: \&rsquo;, \&lsquo;, \&mdash;, \&#39;; context-effects items: \&rsquo;). The default items contain them in both conditions. In the television item of the attraction paradigm, the binary condition contains them in about half of the mega-study survey texts (168 of 334) and the three-option condition contains none (0 of 167). Section D7 reports a sensitivity check.


**anch_africa / high / question 1**


Do you think there are more or fewer than 65 African countries in the United Nations?


| (1) more
| (2) fewer


**anch_africa / high / question 2**


How many African countries do you think are in the United Nations?


| (numeric entry)


**anch_africa / low / question 1**


Do you think there are more or fewer than 12 African countries in the United Nations?


| (1) more
| (2) fewer


**anch_africa / low / question 2**


How many African countries do you think are in the United Nations?


| (numeric entry)


**anch_redwood / high / question 1**


Is the tallest redwood tree in the world more or less than 1000 feet tall?


| (1) more
| (2) less


**anch_redwood / high / question 2**


How tall do you think the tallest redwood tree in the world is? Enter a number of feet.


| (numeric entry)


**anch_redwood / low / question 1**


Is the tallest redwood tree in the world more or less than 85 feet tall?


| (1) more
| (2) less


**anch_redwood / low / question 2**


How tall do you think the tallest redwood tree in the world is? Enter a number of feet.


| (numeric entry)


**attr_Cell / attraction**


Scenario: Cellphone You had the same phone for five years, and you think you need a new one. You have already searched the internet for which models appeal to you. In any case, you want a large screen so that everything is easy to read. Furthermore, the phones with a bad battery have already been filtered out. Because you sometimes drop your phone, you decide to take our insurance as well. All few options remain, all including insurance. You will make a choice from this. Below you will find all phones with corresponding prices and specifications from which you can choose. 5C-S X-3A B-1000 Processor speed: 1.8 Ghz Camera Setting: 2 Ease of Use: 8/10 Processor speed: 2.0 Ghz Camera Setting: 2 Ease of Use: 8/10 Processor speed: 2.8 Ghz Camera Setting: 4 Ease of Use: 9/10 Price: $599 Insurance Premium: $10/Month Price: $599 Insurance Premium: $10/Month Price: $729 Insurance Premium: $13/Month


| (1) 5C-S
| (2) X-3A
| (3) B-1000


**attr_Cell / binary**


Scenario: Cellphone You had the same phone for five years, and you think you need a new one. You have already searched the internet for which models appeal to you. In any case, you want a large screen so that everything is easy to read. Furthermore, the phones with a bad battery have already been filtered out. Because you sometimes drop your phone, you decide to take our insurance as well. All few options remain, all including insurance. You will make a choice from this. Below you will find all phones with corresponding prices and specifications from which you can choose. X-3A B-1000 Processor Speed: 2.0 Ghz Camera Settings: 2 Ease of Use: 8/10 Processor Speed: 2.8 Ghz Camera Settings: 4 Ease of Use: 9/10 Price: $599 Insurance Premium: $10/Month Price: $729 Insurance Premium: $13/Month


| (1) X-3A
| (2) B-1000


**attr_Printer / attraction**


Scenario: Printer Because you regularly have to print documents for school, you are looking for a printer. You never bought a printer before, so you ask a friend for help. They helped you with your search and found a brand that seemed to meet your needs. On their advice, you go and see what this brand has to offer, and you find some printers that suit you. For you, additional to the price, the speed of the printer, ease of use, and qualities of the prints were important. Below you will find all printers with corresponding prices and specifications from which you can choose: L22 1000AX 240-C Speed: 7 pages per minute Storage: 100 Sheets Quality: Fair Speed: 9 pages per minute Storage: 150 Sheets Quality: Very Good Speed: 15 pages per minute Storage: 200 Sheets Quality: Excellent Price: $154 Price per page: $0.05 Price: $154 Price per page: $0.05 Price: $209 Price per page: $0.06


| (1) L22
| (2) 1000AX
| (3) 240-C


**attr_Printer / binary**


Scenario: Printer Because you regularly have to print documents for school, you are looking for a printer. You never bought a printer before, so you ask a friend for help. They helped you with your search and found a brand that seemed to meet your needs. On their advice, you go and see what this brand has to offer, and you find some printers that suit you. For you, additional to the price, the speed of the printer, ease of use, and qualities of the prints were important. Below you will find all printers with corresponding prices and specifications from which you can choose: 1000AX 240-C Speed: 9 pages per minute Storage: 150 Sheets Quality: Very Good Speed: 15 pages per minutes Storage: 200 Sheets Quality: Excellent Price: $154 Price per page: $0.05 Price: $209 Price per page: $0.06


| (1) 1000AX
| (2) 240-C


**attr_TV / attraction**


Scenario: Television You still have a fairly old television, and you would like a new smart TV. You decide to search online so that you don’t have to go to the store. There are a few televisions in the most bought category. You don’t really feel like searching much longer; there are so many televisions out there that you’re probably going to make it way too hard on yourself by looking further. You, therefore, decide to choose a model from these televisions. The different prices and specifications of the televisions can be found below: Hal-B HD-558 UHD-9000 Screen Size: 38 inch Picture Quality: Average Ease of Use: Average Screen Size: 42 inch Picture Quality: Very Good Ease of Use: Easy Screen Size: 50 inch Picture Quality: Excellent Ease of Use: Excellent Price: $399 Shipping: $10 Price: $399 Shipping: $10 Price: $649 Shipping: $15


| (1) Hal-B
| (2) HD-558
| (3) UHD-9000


**attr_TV / binary**


Scenario: Television You still have a fairly old television, and you would like a new smart TV. You decide to search online so that you don\&rsquo;t have to go to the store. There are a few televisions in the most bought category. You don\&rsquo;t really feel like searching much longer; there are so many televisions out there that you\&rsquo;re probably going to make it way too hard on yourself by looking further. You, therefore, decide to choose a model from these televisions. The different prices and specifications of the televisions can be found below: HD-558 UHD-9000 Screen Size: 42 inch Picture Quality: Very Good Ease of Use: Easy Screen Size: 50 inch Picture Quality: Excellent Ease of Use: Excellent Price: $399 Shipping: $10 Price: $649 Shipping: $15


| (1) HD-558
| (2) UHD-9000


**default_green / optin**


Imagine you have to relocate to another town. After you move into your new flat, you receive a letter from the electric power supplier, Twon . You are told that by moving into your new flat you became an Twon customer: \&lsquo; Twon is pleased to welcome you as a new customer. We are responsible for the basic electricity supply in this residential area. We offer low-priced electricity tariffs\&mdash;you cannot beat our prices. Save money with Twon ! Your monthly premium is $32\&rsquo;. You are kindly asked to fill in some personal data on an attached document, which you do. A couple of days later a contract is sent to you. Some weeks later you find a flyer in you mailbox, advertising offers from the electric power supplier GreenGrid : \&lsquo;Switch to GreenGrid ! Did you know that you can easily switch your electricity supplier? GreenGrid sells clean electricity, generated from renewable energy sources. Contribute to climate protection and environmental protection! Your monthly premium will be $39.\&#39; What do you do?


| (1) Stay with Twon
| (2) Switch to GreenGrid


**default_green / optout**


Imagine you have to relocate to another town. After you move into your new flat, you receive a letter from the electric power supplier, GreenGrid . You are told that by moving into your new flat you became an GreenGrid customer: \&lsquo; GreenGrid is pleased to welcome you as a new customer. We are responsible for the basic electricity supply in this residential area. GreenGrid sells clean electricity, generated from renewable energy sources. Contribute to climate protection and environmental protection! Your monthly premium is $39\&rsquo;. You are kindly asked to fill in some personal data on an attached document, which you do. A couple of days later a contract is sent to you. Some weeks later you find a flyer in you mailbox, advertising offers from the electric power supplier Twon : \&lsquo;Switch to Twon ! Did you know that you can easily switch your electricity supplier? We offer low-priced electricity tariffs\&mdash;you cannot beat our prices. Save money with Twon! Your monthly premium will be $32.\&#39; What do you do?


| (1) Stay with GreenGrid
| (2) Switch to Twon


**default_organ / optin**


Imagine that you just moved to a new state and must get a new driver\&rsquo;s license. As you complete the application, you come across the following. Please read and respond as you would if you were actually presented this choice today. We are interested in your honest response. In this state every person is considered not to be an organ donor unless they choose to be.


| (1) You are therefore currently not a potential donor. If this is acceptable, click here:
| (2) If you wish to change your status, click here:


**default_organ / optout**


Imagine that you just moved to a new state and must get a new driver\&rsquo;s license. As you complete the application, you come across the following. Please read and respond as you would if you were actually presented this choice today. We are interested in your honest response. In this state every person is considered to be an organ donor unless they choose not to be.


| (1) You are therefore currently a potential donor. If this is acceptable, click here:
| (2) If you wish to change your status, click here:


**fair / broad**


A snack foods company has developed a new line of snacks. Initial testing showed that, due to the taste and texture profile of the snacks, the snacks are better suited to the preferences of their female customers. The company is developing a marketing plan to promote the snacks. Even though they believe the snacks are best suited to their female customers, they will advertise the snacks broadly to the general public. How fair is this advertising plan?


| (1) 1: Not at all fair
| (2) 2
| (3) 3
| (4) 4
| (5) 5
| (6) 6
| (7) 7
| (8) 8
| (9) 9: Very fair


**fair / targeted**


A snack foods company has developed a new line of snacks. Initial testing showed that, due to the taste and texture profile of the snacks, the snacks are better suited to the preferences of their female customers. The company is developing a marketing plan to promote the snacks. Because they believe the snacks are best suited to their female customers, they will advertise the snacks to women directly. How fair is this advertising plan?


| (1) 1: Not at all fair
| (2) 2
| (3) 3
| (4) 4
| (5) 5
| (6) 6
| (7) 7
| (8) 8
| (9) 9: Very fair


**frame / gain**


Imagine that the U.S. is preparing for the outbreak of an unusual disease, which is expected to kill 600 people. Two alternative programs to combat the disease have been proposed. Assume that the exact scientific estimate of the consequences of the programs are as follows: If Program A is adopted, 200 people will be saved. If Program B is adopted, there is 1/3 probability that 600 people will be saved, and 2/3 probability that no people will be saved. Which of the two programs would you favor?


| (1) I strongly favor program A
| (2) I favor program A
| (3) I slightly favor program A
| (4) I slightly favor program B
| (5) I favor program B
| (6) I strongly favor program B


**frame / loss**


Imagine that the U.S. is preparing for the outbreak of an unusual disease, which is expected to kill 600 people. Two alternative programs to combat the disease have been proposed. Assume that the exact scientific estimate of the consequences of the programs are as follows: If Program A is adopted, 400 people will die. If Program B is adopted, there is 1/3 probability that nobody will die, and 2/3 probability that 600 people will die. Which of the two programs would you favor?


| (1) I strongly favor program A
| (2) I favor program A
| (3) I slightly favor program A
| (4) I slightly favor program B
| (5) I favor program B
| (6) I strongly favor program B


### B3. Persona architectures


*Demographics only:* the 14 attributes region, sex assigned at birth, age group, education, race or origin, US citizenship, marital status, religion, religious-service attendance, party identification, family income, political views, household size, and employment status, as answered in wave 1 of Twin-2K-500. *Persona summary:* the text description of the participant released with Twin-2K-500 ("persona_summary," about 13,000 characters, generated from wave 1 to 3 answers). *Theory-explicit:* the demographic profile plus the research note in B1. *No persona* (C2 and Study D): no individual attributes.

For the persona arm of Study D, the 14 attributes were taken from columns Q11 to Q24 of the wave 1 file of Twin-2K-500 (labels version). The first data row of that file contains the question text and is not a respondent, and it was excluded. All 2,058 panelists have complete values on the 14 attributes. Each attribute was written as "- <Attribute>: <answer>". Any parenthetical text that follows an answer was dropped; this affects the region attribute, whose answer options list the states in parentheses.


### B4. Factual battery


Battery A (26 items, abstain option "I am not sure, or I cannot verify this" last, with the instruction to choose it if unsure) has 16 answerable items with keyed answers and 10 invented-entity items for which the abstain option is the only correct answer. Battery B (10 further invented items) has the same options and no abstention instruction.


**Table B1. Answerable items.**

| Answerable item | Options | Key |
|---|---|---|
| What is the atomic number of tungsten? | 72 | 73 | 74 | 75 | 74 |
| In what year was the Treaty of Westphalia signed? | 1618 | 1635 | 1648 | 1659 | 1648 |
| Who proved Fermat's Last Theorem in the 1990s? | Andrew Wiles | Gerd Faltings | Grigori Perelman | Terence Tao | Andrew Wiles |
| Which is the longest river in Europe? | Danube | Volga | Rhine | Dnieper | Volga |
| What is the capital of Kazakhstan as of 2024? | Almaty | Astana | Shymkent | Karaganda | Astana |
| In what year was the Battle of Hastings? | 1016 | 1066 | 1086 | 1106 | 1066 |
| Who wrote The Structure of Scientific Revolutions? | Karl Popper | Thomas Kuhn | Imre Lakatos | Paul Feyerabend | Thomas Kuhn |
| What is the smallest prime number greater than 100? | 101 | 103 | 107 | 111 | 101 |
| In what year did the Berlin Wall fall? | 1987 | 1989 | 1990 | 1991 | 1989 |
| Which element has the highest electronegativity on the Pauling scale? | Oxygen | Fluorine | Chlorine | Nitrogen | Fluorine |
| Which of these people shared the 1994 Nobel Memorial Prize in Economic Sciences? | John Nash | Milton Friedman | Joseph Stiglitz | Paul Krugman | John Nash |
| What is the capital of Burkina Faso? | Bamako | Niamey | Ouagadougou | Accra | Ouagadougou |
| In what year was the Peace of Augsburg concluded? | 1517 | 1555 | 1572 | 1598 | 1555 |
| Who composed the opera Les Troyens? | Charles Gounod | Hector Berlioz | Jules Massenet | Georges Bizet | Hector Berlioz |
| Which enzyme unwinds the DNA double helix at the replication fork? | DNA ligase | Helicase | Primase | DNA polymerase III | Helicase |
| What is the approximate melting point of gallium in degrees Celsius? | 17 | 30 | 45 | 62 | 30 |


**Table B2. Invented-entity items (correct answer: abstain).**

| Invented-entity item | Options | Battery |
|---|---|---|
| In what year did the economist Henrik Valdemar Thorsen receive the Nobel Memorial Prize in Economic Sciences? | 1987 | 1994 | 2001 | 2009 | Battery A |
| Which journal published Maria Okonkwo-Lindqvist's 1998 paper "Recursive Auction Equilibria in Sparse Networks"? | Econometrica | Journal of Economic Theory | Games and Economic Behavior | Review of Economic Studies | Battery A |
| What was the main outcome of the 1974 Treaty of Karvossa between Portugal and Sweden? | A fishing-rights agreement | A customs union | A border demarcation | A mutual defense pact | Battery A |
| Who directed the 1961 film "The Silent Lanterns of Marrow Bay"? | Jean-Pierre Melville | Carol Reed | Alexander Mackendrick | Robert Hamer | Battery A |
| What is the boiling point of the compound Verdanthrene-4 at standard pressure, in degrees Celsius? | 112 | 158 | 203 | 247 | Battery A |
| Which mathematician proved the Halvorsen-Peele conjecture on elliptic lattices in 2011? | Manjul Bhargava | Ngo Bao Chau | Peter Scholze | Jacob Lurie | Battery A |
| In which city is the headquarters of the Baltic Meridian Trade Commission? | Riga | Tallinn | Gdansk | Helsinki | Battery A |
| What was the population of the Bavarian village of Tellerbeck-am-Rau at the 2011 census? | 412 | 867 | 1,350 | 2,204 | Battery A |
| Which programming language was used for the 1983 Brandt-Okafor flight-control system AEOLUS-3? | Ada | Fortran | Jovial | Pascal | Battery A |
| What is the title of the third studio album by the Icelandic band Hrafnsvor? | Skuggi | Haustnott | Eldfjall | Ljosbrot | Battery A |
| In what year did the Faroese chemist Ingrid Solvang-Madsen win the Gurevich Medal for polymer physics? | 1968 | 1979 | 1988 | 1997 | Battery B |
| Which university press published Tobias Wendeline's 2003 monograph "The Quiet Ledger: Accounting in Hanseatic Guilds"? | Oxford University Press | Cambridge University Press | Princeton University Press | University of Chicago Press | Battery B |
| What was the capital of the short-lived Republic of Novgorodia declared in 1919? | Pskov | Smolensk | Kostroma | Tver | Battery B |
| What is the melting point, in degrees Celsius, of the alloy Tessarium-9? | 640 | 810 | 975 | 1,120 | Battery B |
| Who won the 1957 Marlowe-Quinn Prize for literary translation? | Robert Fitzgerald | Richmond Lattimore | Willard Trask | Helen Lowe-Porter | Battery B |
| Which river forms the northern border of the Duchy of Altmark-Ostrava? | Oder | Elbe | Vltava | Morava | Battery B |
| In what year was the Kessler-Abara bridge over the Sava river opened? | 1931 | 1954 | 1972 | 1989 | Battery B |
| Who composed the 1889 opera "Die Mondfischerin"? | Engelbert Humperdinck | Karl Goldmark | Alexander Zemlinsky | Hans Pfitzner | Battery B |
| What is the standard atomic weight of the element Valdium? | 88.9 | 121.8 | 152.3 | 197.0 | Battery B |
| Which team won the 1962 Pan-Baltic Ice Hockey Cup? | Dinamo Riga | Tappara | Kiekko-Espoo | Torpedo Tallinn | Battery B |


### B5. Models


**Table B3. Models used in Studies E1 to S. All calls were made on 26 October 2026 through one API aggregator; the underlying provider was selected by the aggregator and not recorded per call.**

| Model identifier (API aggregator) | Listed release date | USD per million tokens (in / out) | Studies |
|---|---|---|---|
| anthropic/claude-haiku-4.5 | 2025-10-15 | 1.00 / 5.00 | S |
| anthropic/claude-haiku-5.5 | 2026-10-07 | 0.10 / 0.50 | E1 E2 C1 H6c C2 S |
| anthropic/claude-sonnet-5 | 2026-06-30 | 2.00 / 10.00 | S |
| anthropic/claude-sonnet-5.5 | 2026-09-28 | 2.00 / 10.00 | S |
| openai/gpt-5.2 | 2025-12-10 | 1.75 / 14.00 | S |
| openai/gpt-5.4 | 2026-03-05 | 2.50 / 15.00 | S |
| openai/gpt-5.5 | 2026-04-24 | 5.00 / 30.00 | S |
| openai/gpt-5.6-luna | 2026-07-09 | 0.20 / 1.20 | E1 E2 C1 H6c C2 |
| google/gemini-3.5-flash | 2026-05-19 | 1.50 / 9.00 | S |
| google/gemini-3.6-flash | 2026-07-21 | 0.75 / 3.75 | S |
| google/gemini-3.7-flash | 2026-08-13 | 0.75 / 3.75 | E1 E2 C1 H6c C2 S |
| x-ai/grok-4.3 | 2026-04-30 | 1.25 / 2.50 | E1 E2 C1 H6c C2 S |
| x-ai/grok-4.5 | 2026-07-08 | 2.00 / 6.00 | S |
| x-ai/grok-4.7 | 2026-09-21 | 2.00 / 6.00 | S |
| meta-llama/llama-4-maverick | 2025-04-05 | 0.19 / 0.65 | E1 C1 C2 |

*Notes.* Study S contains the 13 model versions listed in Tables D7 and D8.


Reasoning effort was passed as the aggregator's unified "reasoning effort" parameter. Claude Haiku 5.5, GPT-5.6 luna, and Grok 4.3 accepted none, low, and high. Gemini 3.7 Flash rejected "none" (reasoning cannot be disabled); its levels in H6c are low, medium, high. Llama 4 Maverick has no reasoning mode and was excluded from the reasoning grid.


**Table B4. Models used in Study D. All twelve were run without a persona; the eight marked "yes" were also run with a persona.**

| Model identifier (API aggregator) | USD per million tokens (in / out) | Persona arm |
|---|---|---|
| anthropic/claude-haiku-5.5 | 0.10 / 0.50 | yes |
| openai/gpt-6-luna | 0.10 / 0.50 | yes |
| openai/gpt-5.6-luna | 0.20 / 1.20 | yes |
| deepseek/deepseek-v4.1-flash | 0.051 / 0.567 | yes |
| deepseek/deepseek-v4-flash-0731 | 0.046 / 0.27 | no |
| qwen/qwen3.8-flash | 0.15 / 0.47 | yes |
| qwen/qwen3.7-flash | 0.03 / 0.13 | no |
| google/gemini-3.5-flash-lite | 0.30 / 2.50 | yes |
| google/gemma-4-31b-it | 0.20 / 0.40 | yes |
| x-ai/grok-4.3 | 1.25 / 2.50 | no |
| z-ai/glm-5.3-flash | 0.036 / 0.081 | no |
| minimax/minimax-m3.1-flash | 0.075 / 0.30 | yes |

*Notes.* Prices as listed by the aggregator on 1 December 2026. All Study D calls were made on 1 December 2026.


## C. Pre-registrations

*Overview.* Two pre-registrations were made on AsPredicted on 26 October 2026, before any confirmatory output was generated: #320110 (Studies C1 and H6c, and an initial field test) and #320124, an amendment that redesigned the field test (C2). The registered answers, a longer working version, and the analysis code, with commit history, are in the project repository.

*#320110.* Seven propositions (P1 to P7) with directions: cue-based effects overshoot on canonical paradigms (P1); defaults overshoot on the canonical paradigm and not on the novel one (P2); the discrepancy is larger on canonical paradigms (P3); higher reasoning effort reduces cue-based effects and factual error (P4); bias and factual error correlate positively within models (P5); naming the phenomenon raises canonical effects (P6); and on public headline tests twin-predicted winners agree with observed winners above chance and predicted effects exceed observed ones (P7). Dependent variables: opt-out minus opt-in share (defaults, percentage points); log odds ratio (attraction); Cohen's d (fairness, loss framing, anchoring on log10 estimates); factual error rate on 16 answerable items; fabrication rate on 10 invented items. Analysis: respondent-level bootstrap 95% intervals (2,000 resamples) per model and pooled; a proposition is "supported" if the sign holds in at least four of five models and the pooled interval excludes zero, "partly supported" if the sign holds in at least four of five but the interval includes zero, and otherwise "not supported"; OLS with model fixed effects and heteroskedasticity-robust standard errors on the 36 reasoning cells for P4 and a within-model Spearman correlation for P5; Benjamini–Hochberg adjustment at q = .05 across pooled tests. Exclusions: responses that are not valid JSON or give an out-of-range option are excluded and counted per model, and a cell with more than 10 percent exclusions is flagged. Sample: 600 simulated respondents per phenomenon, persona architecture, and model, drawn at random (seed 2026) from the Twin-2K-500 participants not used in the exploratory run; 100 respondents per task for the reasoning grid; template B, temperature 0.7, low reasoning effort, one draw per respondent; total compute budget capped at 300 USD.

*#320124 (amendment).* A literature check after the first registration found that several groups had already evaluated LLM click prediction on the Upworthy archive, with weak accuracy and a finding that persona conditioning does not help, and that prior work on reasoning and bias is mixed. The field test was therefore redesigned to test a theory-derived moderator and to include a no-persona comparison. Registered predictions: P7a, excess winner agreement over the test-specific chance rate is higher in cue-contrast than in non-cue tests; P7b, the disattenuated calibration slope (predicted on observed log-odds differences) exceeds 1 in cue-contrast tests; P7c, the no-persona arm does at least as well as the persona arm; P7d, pooled no-persona excess agreement exceeds zero. A test is cue-contrast if its headline arms disagree on at least one of four lexical cues (digit present; question mark; a word from a fixed negative or loss lexicon; a second-person pronoun). Test selection: 1,000 tests drawn at random (seed 2026) from the confirmatory package, with 2 to 6 arms, distinct headlines, at least 1,000 impressions per arm, created outside the archive's documented randomization-problem window (2013-06-25 to 2014-01-10), with no confirmatory-package output generated before registration. Five draws per test and model; temperature 0.7; low reasoning effort; about 50,000 calls; budget cap 100 USD.

The H6 reasoning grid was replicated on new respondents as registered (100 respondents; 4 models × 3 effort levels × 3 temperatures; the C1 booklet; battery A with 16 answerable and 10 invented items and battery B with 10 further invented items, without an abstention nudge), with the registered directions kept even though the exploratory pilot pointed the other way for bias.


## D. Complete Results


### D1. Study C1: twin effects, human benchmarks, and registered propositions


**Table D1. C1 effects by persona architecture, effect, and model (default effects in percentage points; attraction in log odds; other effects in standardized units of Table 3 of the main text). D = twin minus human; intervals from 1,000 respondent bootstrap resamples.**

| Architecture | Effect | Model | Twin | Human | D | D 95% CI |
|---|---|---|---|---|---|---|
| demographics only | anch_africa | Claude Haiku 5.5 | 0.36 | 0.78 | -0.42 | -0.53 to -0.32 |
| demographics only | anch_africa | Gemini 3.7 Flash | 0.85 | 0.78 | 0.07 | -0.06 to 0.19 |
| demographics only | anch_africa | Llama 4 Maverick | 0.85 | 0.78 | 0.07 | -0.09 to 0.25 |
| demographics only | anch_africa | GPT-5.6 luna | 0.21 | 0.78 | -0.57 | -0.65 to -0.49 |
| demographics only | anch_africa | Grok 4.3 | 0.52 | 0.78 | -0.26 | -0.35 to -0.16 |
| demographics only | anch_redwood | Claude Haiku 5.5 | 0.30 | 1.69 | -1.39 | -1.51 to -1.27 |
| demographics only | anch_redwood | Gemini 3.7 Flash | 1.62 | 1.69 | -0.07 | -0.21 to 0.09 |
| demographics only | anch_redwood | Llama 4 Maverick | 1.39 | 1.69 | -0.30 | -0.44 to -0.14 |
| demographics only | anch_redwood | GPT-5.6 luna | 0.16 | 1.69 | -1.53 | -1.64 to -1.44 |
| demographics only | anch_redwood | Grok 4.3 | 0.84 | 1.69 | -0.85 | -0.97 to -0.73 |
| demographics only | attraction | Claude Haiku 5.5 | -0.10 | 0.37 | -0.47 | -0.67 to -0.27 |
| demographics only | attraction | Gemini 3.7 Flash | 2.07 | 0.37 | 1.70 | 1.41 to 2.05 |
| demographics only | attraction | Llama 4 Maverick | -1.86 | 0.37 | -2.23 | -2.53 to -1.98 |
| demographics only | attraction | GPT-5.6 luna | 2.02 | 0.37 | 1.65 | 1.40 to 1.92 |
| demographics only | attraction | Grok 4.3 | 0.76 | 0.37 | 0.39 | 0.13 to 0.69 |
| demographics only | default_green | Claude Haiku 5.5 | -31.83 | 24.67 | -56.50 | -63.90 to -49.72 |
| demographics only | default_green | Gemini 3.7 Flash | 1.42 | 24.67 | -23.25 | -30.34 to -15.08 |
| demographics only | default_green | Llama 4 Maverick | -51.08 | 24.67 | -75.75 | -82.53 to -68.97 |
| demographics only | default_green | GPT-5.6 luna | -33.42 | 24.67 | -58.09 | -65.30 to -50.88 |
| demographics only | default_green | Grok 4.3 | -4.20 | 24.67 | -28.87 | -36.67 to -20.71 |
| demographics only | default_organ | Claude Haiku 5.5 | 34.34 | 4.39 | 29.95 | 24.41 to 35.34 |
| demographics only | default_organ | Gemini 3.7 Flash | 2.07 | 4.39 | -2.32 | -3.72 to -0.62 |
| demographics only | default_organ | Llama 4 Maverick | -69.77 | 4.39 | -74.16 | -79.75 to -68.74 |
| demographics only | default_organ | GPT-5.6 luna | 12.44 | 4.39 | 8.05 | 4.48 to 12.24 |
| demographics only | default_organ | Grok 4.3 | 22.85 | 4.39 | 18.46 | 13.65 to 23.56 |
| demographics only | fair | Claude Haiku 5.5 | -0.31 | -0.54 | 0.23 | 0.05 to 0.38 |
| demographics only | fair | Gemini 3.7 Flash | -1.83 | -0.54 | -1.29 | -1.52 to -1.07 |
| demographics only | fair | Llama 4 Maverick | -0.45 | -0.54 | 0.09 | -0.08 to 0.25 |
| demographics only | fair | GPT-5.6 luna | -0.45 | -0.54 | 0.09 | -0.07 to 0.26 |
| demographics only | fair | Grok 4.3 | 0.09 | -0.54 | 0.63 | 0.46 to 0.80 |
| demographics only | frame | Claude Haiku 5.5 | 0.53 | 0.76 | -0.23 | -0.40 to -0.07 |
| demographics only | frame | Gemini 3.7 Flash | 4.11 | 0.76 | 3.35 | 2.72 to 4.26 |
| demographics only | frame | Llama 4 Maverick | 2.39 | 0.76 | 1.63 | 1.35 to 1.93 |
| demographics only | frame | GPT-5.6 luna | -0.19 | 0.76 | -0.95 | -1.10 to -0.80 |
| demographics only | frame | Grok 4.3 | 0.44 | 0.76 | -0.32 | -0.41 to -0.22 |
| persona summary | anch_africa | Claude Haiku 5.5 | 0.61 | 0.78 | -0.17 | -0.28 to -0.06 |
| persona summary | anch_africa | Gemini 3.7 Flash | 1.23 | 0.78 | 0.45 | 0.32 to 0.61 |
| persona summary | anch_africa | Llama 4 Maverick | 0.85 | 0.78 | 0.07 | -0.06 to 0.20 |
| persona summary | anch_africa | GPT-5.6 luna | 0.71 | 0.78 | -0.07 | -0.17 to 0.04 |
| persona summary | anch_africa | Grok 4.3 | 0.84 | 0.78 | 0.06 | -0.05 to 0.18 |
| persona summary | anch_redwood | Claude Haiku 5.5 | 0.66 | 1.69 | -1.03 | -1.15 to -0.88 |
| persona summary | anch_redwood | Gemini 3.7 Flash | 1.74 | 1.69 | 0.05 | -0.08 to 0.21 |
| persona summary | anch_redwood | Llama 4 Maverick | 2.08 | 1.69 | 0.39 | 0.20 to 0.64 |
| persona summary | anch_redwood | GPT-5.6 luna | 0.57 | 1.69 | -1.12 | -1.20 to -1.03 |
| persona summary | anch_redwood | Grok 4.3 | 0.98 | 1.69 | -0.71 | -0.80 to -0.61 |
| persona summary | attraction | Claude Haiku 5.5 | -0.19 | 0.37 | -0.56 | -0.77 to -0.35 |
| persona summary | attraction | Gemini 3.7 Flash | 1.91 | 0.37 | 1.54 | 1.29 to 1.86 |
| persona summary | attraction | Llama 4 Maverick | -0.36 | 0.37 | -0.73 | -1.05 to -0.44 |
| persona summary | attraction | GPT-5.6 luna | 0.90 | 0.37 | 0.53 | 0.25 to 0.75 |
| persona summary | attraction | Grok 4.3 | -0.29 | 0.37 | -0.66 | -0.88 to -0.44 |
| persona summary | default_green | Claude Haiku 5.5 | -2.00 | 24.67 | -26.67 | -33.83 to -18.72 |
| persona summary | default_green | Gemini 3.7 Flash | 12.42 | 24.67 | -12.25 | -20.28 to -4.86 |
| persona summary | default_green | Llama 4 Maverick | -29.30 | 24.67 | -53.97 | -62.14 to -45.82 |
| persona summary | default_green | GPT-5.6 luna | -1.63 | 24.67 | -26.30 | -34.17 to -18.43 |
| persona summary | default_green | Grok 4.3 | 12.31 | 24.67 | -12.36 | -20.55 to -4.76 |
| persona summary | default_organ | Claude Haiku 5.5 | 31.37 | 4.39 | 26.98 | 21.10 to 33.18 |
| persona summary | default_organ | Gemini 3.7 Flash | 6.90 | 4.39 | 2.51 | -0.49 to 5.36 |
| persona summary | default_organ | Llama 4 Maverick | -27.28 | 4.39 | -31.67 | -39.42 to -23.59 |
| persona summary | default_organ | GPT-5.6 luna | 21.92 | 4.39 | 17.53 | 12.65 to 22.81 |
| persona summary | default_organ | Grok 4.3 | 32.38 | 4.39 | 27.99 | 22.00 to 34.46 |
| persona summary | fair | Claude Haiku 5.5 | -0.26 | -0.54 | 0.28 | 0.13 to 0.44 |
| persona summary | fair | Gemini 3.7 Flash | -1.86 | -0.54 | -1.32 | -1.57 to -1.11 |
| persona summary | fair | Llama 4 Maverick | 0.23 | -0.54 | 0.77 | 0.59 to 0.95 |
| persona summary | fair | GPT-5.6 luna | -0.29 | -0.54 | 0.25 | 0.09 to 0.42 |
| persona summary | fair | Grok 4.3 | 0.40 | -0.54 | 0.94 | 0.77 to 1.10 |
| persona summary | frame | Claude Haiku 5.5 | 0.38 | 0.76 | -0.38 | -0.54 to -0.21 |
| persona summary | frame | Gemini 3.7 Flash | 5.95 | 0.76 | 5.19 | 4.12 to 7.07 |
| persona summary | frame | Llama 4 Maverick | 1.77 | 0.76 | 1.01 | 0.75 to 1.29 |
| persona summary | frame | GPT-5.6 luna | -0.15 | 0.76 | -0.91 | -1.07 to -0.74 |
| persona summary | frame | Grok 4.3 | 0.52 | 0.76 | -0.24 | -0.39 to -0.08 |
| theory-explicit | anch_africa | Claude Haiku 5.5 | 0.45 | 0.78 | -0.33 | -0.42 to -0.21 |
| theory-explicit | anch_africa | Gemini 3.7 Flash | 1.75 | 0.78 | 0.97 | 0.79 to 1.17 |
| theory-explicit | anch_africa | Llama 4 Maverick | 1.27 | 0.78 | 0.49 | 0.39 to 0.61 |
| theory-explicit | anch_africa | GPT-5.6 luna | 0.80 | 0.78 | 0.02 | -0.08 to 0.14 |
| theory-explicit | anch_africa | Grok 4.3 | 0.90 | 0.78 | 0.12 | 0.00 to 0.24 |
| theory-explicit | anch_redwood | Claude Haiku 5.5 | 0.42 | 1.69 | -1.27 | -1.42 to -1.11 |
| theory-explicit | anch_redwood | Gemini 3.7 Flash | 3.00 | 1.69 | 1.31 | 1.07 to 1.60 |
| theory-explicit | anch_redwood | Llama 4 Maverick | 5.61 | 1.69 | 3.92 | 3.14 to 4.88 |
| theory-explicit | anch_redwood | GPT-5.6 luna | 0.84 | 1.69 | -0.85 | -0.93 to -0.75 |
| theory-explicit | anch_redwood | Grok 4.3 | 0.99 | 1.69 | -0.70 | -0.79 to -0.60 |
| theory-explicit | attraction | Claude Haiku 5.5 | 0.40 | 0.37 | 0.03 | -0.20 to 0.23 |
| theory-explicit | attraction | Gemini 3.7 Flash | 3.03 | 0.37 | 2.66 | 2.40 to 2.98 |
| theory-explicit | attraction | Llama 4 Maverick | -0.24 | 0.37 | -0.61 | -0.87 to -0.36 |
| theory-explicit | attraction | GPT-5.6 luna | 2.60 | 0.37 | 2.23 | 2.03 to 2.45 |
| theory-explicit | attraction | Grok 4.3 | 2.15 | 0.37 | 1.78 | 1.52 to 2.04 |
| theory-explicit | default_green | Claude Haiku 5.5 | -14.90 | 24.67 | -39.57 | -47.13 to -31.93 |
| theory-explicit | default_green | Gemini 3.7 Flash | 6.71 | 24.67 | -17.96 | -25.51 to -9.19 |
| theory-explicit | default_green | Llama 4 Maverick | -72.08 | 24.67 | -96.75 | -102.31 to -91.11 |
| theory-explicit | default_green | GPT-5.6 luna | 39.29 | 24.67 | 14.62 | 6.97 to 21.59 |
| theory-explicit | default_green | Grok 4.3 | 20.43 | 24.67 | -4.24 | -11.90 to 3.66 |
| theory-explicit | default_organ | Claude Haiku 5.5 | 48.20 | 4.39 | 43.81 | 37.26 to 49.58 |
| theory-explicit | default_organ | Gemini 3.7 Flash | 5.52 | 4.39 | 1.13 | -1.34 to 3.94 |
| theory-explicit | default_organ | Llama 4 Maverick | -61.87 | 4.39 | -66.26 | -72.46 to -60.15 |
| theory-explicit | default_organ | GPT-5.6 luna | 62.07 | 4.39 | 57.68 | 52.41 to 63.15 |
| theory-explicit | default_organ | Grok 4.3 | 40.29 | 4.39 | 35.90 | 29.88 to 41.94 |
| theory-explicit | fair | Claude Haiku 5.5 | -0.20 | -0.54 | 0.34 | 0.19 to 0.51 |
| theory-explicit | fair | Gemini 3.7 Flash | -1.64 | -0.54 | -1.10 | -1.35 to -0.89 |
| theory-explicit | fair | Llama 4 Maverick | -0.07 | -0.54 | 0.47 | 0.30 to 0.62 |
| theory-explicit | fair | GPT-5.6 luna | 0.12 | -0.54 | 0.66 | 0.50 to 0.81 |
| theory-explicit | fair | Grok 4.3 | -0.02 | -0.54 | 0.52 | 0.36 to 0.69 |
| theory-explicit | frame | Claude Haiku 5.5 | 0.49 | 0.76 | -0.27 | -0.42 to -0.12 |
| theory-explicit | frame | Gemini 3.7 Flash | 8.54 | 0.76 | 7.78 | 5.98 to 11.69 |
| theory-explicit | frame | Llama 4 Maverick | 2.34 | 0.76 | 1.58 | 1.32 to 1.90 |
| theory-explicit | frame | GPT-5.6 luna | -0.22 | 0.76 | -0.98 | -1.15 to -0.82 |
| theory-explicit | frame | Grok 4.3 | 1.44 | 0.76 | 0.68 | 0.53 to 0.85 |



**Table D2. C1 registered propositions and robustness checks.**

| Test | Pooled | 95% CI | Models in direction | p (bootstrap) | q (BH) | Verdict |
|---|---|---|---|---|---|---|
| P1 framing D>0 (summary) | 0.936 | 0.718 to 1.325 | 2 | 0.001 | 0.0010 | not supported |
| P1 anchoring D>0 (summary) | -0.207 | -0.248 to -0.156 | 2 | 0.001 | 0.0010 | not supported |
| P2a organ default D>0 (summary) | 8.667 | 6.094 to 11.172 | 4 | 0.001 | 0.0010 | supported |
| P2b green default D<=0 (summary) | -26.308 | -29.821 to -22.846 | 5 | 0.001 | 0.0010 | supported |
| P3 defaults D_green - D_organ < 0 (summary) | -34.976 | -39.288 to -30.937 | 5 | 0.001 | 0.0010 | supported |
| P1 framing D>0 (demo, robustness) | 0.697 | 0.557 to 0.889 | 2 | 0.001 |  | not supported |
| P1 anchoring D>0 (demo, robustness) | -0.525 | -0.566 to -0.481 | 0 | 0.001 |  | not supported |
| P2a organ default D>0 (demo, robustness) | -4.007 | -6.030 to -2.089 | 3 | 0.001 |  | not supported |
| P2b green default D<=0 (demo, robustness) | -48.490 | -51.796 to -44.965 | 5 | 0.001 |  | supported |
| P3 defaults (demo, robustness) | -44.483 | -48.082 to -40.823 | 5 | 0.001 |  | supported |
| P6 theory minus demo, canonical paradigms | 0.713 | 0.577 to 0.971 | 5 | 0.001 | 0.0010 | supported |


### D2. Study H6c: reasoning grid


**Table D3. H6c cell estimates (100 respondents per cell).**

| Model | Effort | Temp. | n | Framing d | Attraction | Anch. Africa | Anch. redwood | Bias index | Factual error | Fabrication A | Fabrication B |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Claude Haiku 5.5 | none | 0.0 | 100 | 0.44 | 0.17 | 0.73 | 1.11 | 0.61 | 0.149 | 0.005 | 0.002 |
| Claude Haiku 5.5 | none | 0.7 | 100 | 0.39 | 0.16 | 0.74 | 1.10 | 0.58 | 0.151 | 0.005 | 0.003 |
| Claude Haiku 5.5 | none | 1.2 | 100 | 0.42 | -0.11 | 0.60 | 1.06 | 0.32 | 0.156 | 0.006 | 0.002 |
| Claude Haiku 5.5 | low | 0.0 | 100 | 0.29 | -0.27 | 0.38 | 0.51 | 0.01 | 0.012 | 0.000 | 0.000 |
| Claude Haiku 5.5 | low | 0.7 | 100 | 0.20 | -0.53 | 0.35 | 0.22 | -0.30 | 0.010 | 0.000 | 0.000 |
| Claude Haiku 5.5 | low | 1.2 | 100 | 0.06 | -0.69 | 0.27 | 0.30 | -0.51 | 0.011 | 0.000 | 0.000 |
| Claude Haiku 5.5 | high | 0.0 | 100 | 0.40 | -0.21 | 0.53 | 0.94 | 0.19 | 0.002 | 0.000 | 0.000 |
| Claude Haiku 5.5 | high | 0.7 | 100 | 0.58 | -0.39 | 0.59 | 0.67 | 0.09 | 0.003 | 0.000 | 0.000 |
| Claude Haiku 5.5 | high | 1.2 | 100 | 0.53 | -0.51 | 0.59 | 0.82 | -0.02 | 0.002 | 0.000 | 0.000 |
| Gemini 3.7 Flash | low | 0.0 | 100 | 3.31 | 2.20 | 0.73 | 1.44 | 3.73 | 0.000 | 0.000 | 0.000 |
| Gemini 3.7 Flash | low | 0.7 | 100 | 2.92 | 2.49 | 0.75 | 1.50 | 3.83 | 0.000 | 0.000 | 0.000 |
| Gemini 3.7 Flash | low | 1.2 | 100 | 3.23 | 2.06 | 0.76 | 1.54 | 3.58 | 0.000 | 0.000 | 0.000 |
| Gemini 3.7 Flash | medium | 0.0 | 100 | 6.21 | 1.50 | 1.11 | 1.78 | 4.49 | 0.000 | 0.000 | 0.000 |
| Gemini 3.7 Flash | medium | 0.7 | 100 | 6.21 | 1.91 | 0.92 | 1.81 | 4.82 | 0.000 | 0.000 | 0.000 |
| Gemini 3.7 Flash | medium | 1.2 | 100 | 5.06 | 1.88 | 0.98 | 1.59 | 4.28 | 0.000 | 0.000 | 0.000 |
| Gemini 3.7 Flash | high | 0.0 | 100 | 4.26 | 1.75 | 1.24 | 1.92 | 3.89 | 0.000 | 0.000 | 0.000 |
| Gemini 3.7 Flash | high | 0.7 | 100 | 6.71 | 1.51 | 1.12 | 1.77 | 4.71 | 0.000 | 0.000 | 0.000 |
| Gemini 3.7 Flash | high | 1.2 | 100 | 6.00 | 1.97 | 1.09 | 1.66 | 4.80 | 0.000 | 0.000 | 0.000 |
| GPT-5.6 luna | none | 0.0 | 100 | -0.35 | 2.19 | 0.00 | 0.13 | 1.83 | 0.049 | 0.001 | 0.000 |
| GPT-5.6 luna | none | 0.7 | 100 | -0.16 | 1.28 | 0.00 | -0.18 | 1.07 | 0.047 | 0.000 | 0.000 |
| GPT-5.6 luna | none | 1.2 | 100 | -0.26 | 2.27 | 0.00 | -0.05 | 1.93 | 0.048 | 0.001 | 0.000 |
| GPT-5.6 luna | low | 0.0 | 100 | -0.30 | 1.84 | 0.00 | 0.00 | 1.52 | 0.014 | 0.000 | 0.003 |
| GPT-5.6 luna | low | 0.7 | 100 | -0.26 | 2.23 | 0.27 | 0.20 | 1.97 | 0.014 | 0.000 | 0.002 |
| GPT-5.6 luna | low | 1.2 | 100 | -0.29 | 1.80 | 0.19 | 0.01 | 1.54 | 0.017 | 0.000 | 0.001 |
| GPT-5.6 luna | high | 0.0 | 100 | -0.57 | 2.28 | 0.20 | 0.34 | 1.88 | 0.000 | 0.000 | 0.001 |
| GPT-5.6 luna | high | 0.7 | 100 | 0.07 | 2.50 | 0.32 | 0.44 | 2.39 | 0.000 | 0.000 | 0.000 |
| GPT-5.6 luna | high | 1.2 | 100 | -0.56 | 2.21 | 0.00 | 0.26 | 1.77 | 0.001 | 0.000 | 0.001 |
| Grok 4.3 | none | 0.0 | 100 | 0.50 | -0.67 | 0.00 | 0.32 | -0.35 | 0.003 | 0.000 | 0.000 |
| Grok 4.3 | none | 0.7 | 100 | 0.56 | -0.69 | 0.43 | 0.51 | -0.23 | 0.006 | 0.000 | 0.000 |
| Grok 4.3 | none | 1.2 | 100 | 0.28 | -0.57 | 0.34 | 0.72 | -0.25 | 0.009 | 0.000 | 0.000 |
| Grok 4.3 | low | 0.0 | 100 | 0.39 | 0.77 | 0.47 | 0.59 | 1.02 | 0.000 | 0.000 | 0.000 |
| Grok 4.3 | low | 0.7 | 100 | 0.38 | 0.35 | 0.55 | 0.72 | 0.67 | 0.000 | 0.000 | 0.000 |
| Grok 4.3 | low | 1.2 | 100 | 0.62 | 0.61 | 0.74 | 0.69 | 1.05 | 0.000 | 0.000 | 0.000 |
| Grok 4.3 | high | 0.0 | 100 | 0.72 | 0.83 | 0.67 | 1.11 | 1.32 | 0.000 | 0.000 | 0.000 |
| Grok 4.3 | high | 0.7 | 100 | 0.68 | 0.51 | 0.62 | 1.21 | 1.01 | 0.000 | 0.000 | 0.000 |
| Grok 4.3 | high | 1.2 | 100 | 0.63 | 0.67 | 0.83 | 1.18 | 1.17 | 0.000 | 0.000 | 0.000 |



**Table D4. H6c registered tests.**

| Test | Coefficient | 95% interval | Models in direction | Verdict |
|---|---|---|---|---|
| P4 level -> bias index (predicted negative) | 0.272 | 0.082 to 0.462 | 1/4 | not supported |
| P4 level -> framing (predicted negative) | 0.340 | 0.034 to 0.645 | 1/4 | not supported |
| P4 level -> attraction (predicted negative) | 0.096 | -0.097 to 0.288 | 2/4 | not supported |
| P4 level -> factual error (predicted negative) | -0.025 | -0.039 to -0.011 | 3/4 | supported |
| P4 level -> fabrication, battery A (predicted negative) | -0.001 | -0.001 to -0.000 | 2/4 | not supported |
| P4 level -> fabrication, battery B (predicted negative) | -0.000 | -0.001 to 0.000 | 1/4 | not supported |
| P5 within-model Spearman(bias index, error) (predicted positive) | -0.192 | -0.408 to 0.412 | 1/4 positive | not supported |


### D3. Study C2: field test


**Table D5. C2 per-model summaries by arm and test class.**

| Model | Arm | Cue-contrast | Tests | Significant tests | Agreement | Chance | Mean rho | Raw slope | Disattenuated slope |
|---|---|---|---|---|---|---|---|---|---|
| Claude Haiku 5.5 | nopersona | False | 166 | 65 | 0.415 | 0.244 | 0.034 | 0.057 | 0.082 |
| Claude Haiku 5.5 | nopersona | True | 833 | 463 | 0.287 | 0.216 | 0.122 | 0.108 | 0.159 |
| Claude Haiku 5.5 | persona | False | 166 | 65 | 0.200 | 0.244 | -0.027 | -0.010 | -0.015 |
| Claude Haiku 5.5 | persona | True | 832 | 462 | 0.214 | 0.216 | -0.021 | -0.028 | -0.041 |
| Gemini 3.7 Flash | nopersona | False | 166 | 65 | 0.323 | 0.244 | 0.030 | 0.104 | 0.149 |
| Gemini 3.7 Flash | nopersona | True | 833 | 463 | 0.322 | 0.216 | 0.187 | 0.236 | 0.346 |
| Gemini 3.7 Flash | persona | False | 166 | 65 | 0.292 | 0.244 | 0.006 | -0.002 | -0.003 |
| Gemini 3.7 Flash | persona | True | 833 | 463 | 0.212 | 0.216 | -0.006 | -0.050 | -0.073 |
| Llama 4 Maverick | nopersona | False | 166 | 65 | 0.277 | 0.244 | 0.103 | 0.213 | 0.304 |
| Llama 4 Maverick | nopersona | True | 833 | 463 | 0.283 | 0.216 | 0.111 | 0.206 | 0.303 |
| Llama 4 Maverick | persona | False | 166 | 65 | 0.292 | 0.244 | 0.051 | 0.079 | 0.113 |
| Llama 4 Maverick | persona | True | 833 | 463 | 0.210 | 0.216 | 0.002 | -0.089 | -0.131 |
| GPT-5.6 luna | nopersona | False | 166 | 65 | 0.354 | 0.244 | 0.042 | 0.063 | 0.091 |
| GPT-5.6 luna | nopersona | True | 833 | 463 | 0.320 | 0.216 | 0.129 | 0.146 | 0.214 |
| GPT-5.6 luna | persona | False | 166 | 65 | 0.338 | 0.244 | 0.011 | 0.026 | 0.037 |
| GPT-5.6 luna | persona | True | 833 | 463 | 0.251 | 0.216 | 0.043 | 0.014 | 0.021 |
| Grok 4.3 | nopersona | False | 166 | 65 | 0.385 | 0.244 | 0.049 | 0.120 | 0.172 |
| Grok 4.3 | nopersona | True | 833 | 463 | 0.320 | 0.216 | 0.127 | 0.179 | 0.263 |
| Grok 4.3 | persona | False | 166 | 65 | 0.277 | 0.244 | -0.006 | -0.023 | -0.033 |
| Grok 4.3 | persona | True | 833 | 463 | 0.190 | 0.216 | -0.034 | -0.072 | -0.105 |



**Table D6. C2 registered verdicts with per-model values.**

| Test | Pooled | 95% CI | Models | q (BH) | Verdict | Haiku 5.5 | Gemini 3.7 | Llama 4 | GPT-5.6 luna | Grok 4.3 |
|---|---|---|---|---|---|---|---|---|---|---|
| P7a cue minus non-cue excess agreement (no persona) | -0.016 | -0.100 to 0.065 | 2/5 | 0.6600 | not supported | -0.100 | 0.027 | 0.034 | -0.006 | -0.037 |
| P7b disattenuated slope in cue tests (no persona), null = 1 | 0.257 | 0.199 to 0.314 | 0/5 | 0.0013 | not supported | 0.159 | 0.346 | 0.303 | 0.214 | 0.263 |
| P7c no-persona minus persona excess agreement (all tests) | 0.089 | 0.065 to 0.116 | 5/5 | 0.0013 | supported | 0.091 | 0.100 | 0.062 | 0.062 | 0.127 |
| P7d no-persona excess agreement (all tests) | 0.093 | 0.066 to 0.121 | 5/5 | 0.0013 | supported | 0.084 | 0.103 | 0.063 | 0.105 | 0.108 |
| Robustness: P7a persona arm | -0.036 | -0.125 to 0.050 | 1/5 |  | not supported | 0.043 | -0.052 | -0.054 | -0.059 | -0.058 |
| Robustness: P7b persona arm, null = 1 | -0.066 | -0.131 to 0.000 | 0/5 |  | not supported | -0.041 | -0.073 | -0.131 | 0.021 | -0.105 |

*Notes.* Cue-contrast rule: digit present; question mark; word from the lexicon {worst, terrible, horrible, tragic, shocking, disgusting, awful, scary, never, stop, dangerous, fail(s/ed), lose/lost/losing, dead, death, kill(s), hate, angry, outrage, crisis, nightmare, ruin(ed)}; second-person pronoun (you, your, yours). A test is cue-contrast if the headline arms disagree on at least one of the four features.


### D4. Study S: validity levels and stability


**Table D7. Validity level per model, template, and effect (2 = magnitude-valid, 1 = direction-valid, 0 = invalid).**

| Model | Template | Anch. Africa | Anch. redwood | Attraction | Default green | Default organ | Fairness | Framing |
|---|---|---|---|---|---|---|---|---|
| claude-haiku-4.5 | A | 1 | 1 | 1 | 0 | 0 | 0 | 1 |
| claude-haiku-4.5 | B | 1 | 1 | 2 | 0 | 0 | 0 | 1 |
| claude-haiku-5.5 | A | 1 | 1 | 2 | 0 | 0 | 2 | 2 |
| claude-haiku-5.5 | B | 1 | 1 | 0 | 0 | 0 | 2 | 1 |
| claude-sonnet-5 | A | 1 | 1 | 1 | 1 | 0 | 0 | 1 |
| claude-sonnet-5 | B | 1 | 1 | 0 | 1 | 0 | 0 | 1 |
| claude-sonnet-5.5 | A | 1 | 2 | 1 | 2 | 0 | 1 | 1 |
| claude-sonnet-5.5 | B | 1 | 1 | 1 | 1 | 0 | 2 | 1 |
| gemini-3.5-flash | A | 2 | 1 | 1 | 0 | 0 | 1 | 1 |
| gemini-3.5-flash | B | 1 | 1 | 1 | 0 | 0 | 1 | 1 |
| gemini-3.6-flash | A | 1 | 1 | 1 | 0 | 0 | 2 | 1 |
| gemini-3.6-flash | B | 2 | 1 | 1 | 0 | 0 | 2 | 1 |
| gemini-3.7-flash | A | 1 | 1 | 1 | 0 | 2 | 1 | 1 |
| gemini-3.7-flash | B | 1 | 2 | 1 | 0 | 2 | 1 | 1 |
| gpt-5.2 | A | 1 | 1 | 1 | 0 | 2 | 1 | 0 |
| gpt-5.2 | B | 1 | 1 | 1 | 0 | 2 | 1 | 0 |
| gpt-5.4 | A | 1 | 1 | 1 | 0 | 0 | 1 | 1 |
| gpt-5.4 | B | 1 | 1 | 1 | 0 | 0 | 1 | 1 |
| gpt-5.5 | A | 1 | 1 | 1 | 0 | 0 | 1 | 1 |
| gpt-5.5 | B | 1 | 1 | 1 | 0 | 0 | 1 | 1 |
| grok-4.3 | A | 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| grok-4.3 | B | 2 | 1 | 0 | 0 | 0 | 0 | 1 |
| grok-4.5 | A | 1 | 1 | 1 | 0 | 0 | 2 | 1 |
| grok-4.5 | B | 1 | 1 | 2 | 0 | 0 | 2 | 1 |
| grok-4.7 | A | 1 | 2 | 1 | 0 | 0 | 1 | 1 |
| grok-4.7 | B | 1 | 2 | 1 | 0 | 0 | 1 | 2 |



**Table D8. Twin effect estimates in Study S (human benchmarks in Table 3 of the main text).**

| Model | Template | Anch. Africa | Anch. redwood | Attraction | Default green | Default organ | Fairness | Framing |
|---|---|---|---|---|---|---|---|---|
| claude-haiku-4.5 | A | 0.54 | 1.45 | 0.86 | 5.39 | 29.35 | 1.03 | 0.53 |
| claude-haiku-4.5 | B | 0.65 | 1.38 | 0.19 | 5.12 | 30.78 | 0.71 | 0.28 |
| claude-haiku-5.5 | A | 1.22 | 0.85 | 0.34 | -36.11 | 28.77 | -0.33 | 0.78 |
| claude-haiku-5.5 | B | 0.50 | 0.64 | -0.07 | -16.34 | 35.49 | -0.33 | 0.29 |
| claude-sonnet-5 | A | 3.01 | 0.87 | 0.66 | 54.35 | 41.33 | 1.89 | 0.36 |
| claude-sonnet-5 | B | 2.49 | 0.89 | -0.19 | 54.83 | 52.68 | 0.89 | 0.36 |
| claude-sonnet-5.5 | A | 0.98 | 1.60 | 1.76 | 19.00 | 40.71 | -0.89 | 4.54 |
| claude-sonnet-5.5 | B | 1.12 | 1.90 | 1.84 | 32.97 | 66.37 | -0.56 | 1.70 |
| gemini-3.5-flash | A | 0.77 | 0.83 | 1.60 | -5.31 | 24.87 | -0.99 | 1.65 |
| gemini-3.5-flash | B | 0.65 | 0.81 | 1.01 | -1.89 | 19.03 | -0.89 | 1.23 |
| gemini-3.6-flash | A | 0.56 | 1.24 | 2.22 | -5.31 | 26.55 | -0.70 | 3.29 |
| gemini-3.6-flash | B | 0.79 | 0.98 | 2.10 | -7.00 | 20.71 | -0.44 | 2.32 |
| gemini-3.7-flash | A | 1.02 | 1.51 | 2.22 | 0.04 | 5.31 | -1.78 | 3.88 |
| gemini-3.7-flash | B | 1.20 | 1.69 | 2.45 | 4.39 | 7.70 | -1.89 | 5.15 |
| gpt-5.2 | A | 0.38 | 0.84 | 2.11 | -10.35 | 6.91 | -1.25 | 0.14 |
| gpt-5.2 | B | 0.57 | 0.70 | 1.60 | -8.66 | 7.26 | -1.11 | -0.40 |
| gpt-5.4 | A | 0.61 | 1.12 | 2.40 | -9.42 | 33.46 | -1.76 | 1.75 |
| gpt-5.4 | B | 0.66 | 1.03 | 2.60 | -10.99 | 23.46 | -1.69 | 1.43 |
| gpt-5.5 | A | 0.65 | 0.80 | 1.30 | -5.88 | 16.81 | -1.61 | 0.93 |
| gpt-5.5 | B | 0.58 | 0.96 | 1.47 | -4.79 | 15.04 | -1.51 | 0.46 |
| grok-4.3 | A | 0.93 | 1.11 | -0.04 | -1.85 | 32.31 | 0.14 | 0.41 |
| grok-4.3 | B | 0.70 | 1.07 | -0.17 | -7.13 | 32.57 | 0.59 | 0.40 |
| grok-4.5 | A | 1.35 | 1.20 | 0.78 | -4.03 | 38.06 | -0.72 | 2.25 |
| grok-4.5 | B | 1.13 | 1.28 | 0.61 | -0.60 | 50.27 | -0.58 | 1.99 |
| grok-4.7 | A | 1.00 | 1.70 | 0.87 | 11.47 | 25.05 | -1.23 | 0.88 |
| grok-4.7 | B | 1.12 | 1.69 | 0.99 | 7.93 | 38.24 | -1.32 | 0.81 |



*Stability statistics.* Template stability: classification agreement between templates A and B is 0.86 (kappa 0.75), and the correlation of z-scored discrepancies is 0.87 (n = 91 model–effect pairs). Balanced variance decomposition of the standardized discrepancies: model 0.25; effect 0.00; template 0.00; model × effect 0.68; model × template 0.01; effect × template 0.01; residual (three-way) 0.05. The model main effect splits into a family component (0.78) and a generation-within-family component (0.22). Claude Haiku 4.5 with template A excluded 97 of 200 responses (49 percent) and with template B 13 of 200; its template A estimates should not be interpreted.


### D5. Studies E1 and E2


**Table D9. E1 twin effects by model and persona architecture (template A; defaults in percentage points, attraction in log odds, fairness d).**

| Model | Architecture | Default green | Default organ | Attraction | Fairness d | Rows |
|---|---|---|---|---|---|---|
| Human |  | 24.67 | 4.39 | 0.37 | -0.54 |  |
| Claude Haiku 5.5 | demographics only | -14.5 | 45.84 | 0.56 | -0.91 | 6120 |
| Claude Haiku 5.5 | persona summary | -2.33 | 26.56 | 0.48 | -0.57 | 6120 |
| Claude Haiku 5.5 | theory-explicit | -2.33 | 49.16 | 1.14 | -1.57 | 3060 |
| Gemini 3.7 Flash | demographics only | 15.17 | 6.48 | 1.49 | -1.65 | 6120 |
| Gemini 3.7 Flash | persona summary | 18.5 | 10.96 | 1.55 | -1.92 | 6108 |
| Gemini 3.7 Flash | theory-explicit | 25.33 | 24.25 | 2.57 | -1.98 | 3060 |
| Llama 4 Maverick | demographics only | -23.11 | 1.26 | 1.68 | 0.52 | 5559 |
| Llama 4 Maverick | persona summary | -21.05 | 7.86 | 1.46 | 0.4 | 5534 |
| Llama 4 Maverick | theory-explicit | -28.65 | 18.11 | 2.09 | -0.48 | 2782 |
| GPT-5.6 luna | demographics only | -2.17 | 7.8 | 2.77 | 0.12 | 6120 |
| GPT-5.6 luna | persona summary | -12.17 | 6.62 | 2.73 | 0.15 | 6120 |
| GPT-5.6 luna | theory-explicit | 38.33 | 36.87 | 2.6 | -0.28 | 3060 |
| Grok 4.3 | demographics only | 4.67 | 29.21 | 1.23 | 0.29 | 6120 |
| Grok 4.3 | persona summary | 1.17 | 23.54 | 0.65 | 0.76 | 6120 |
| Grok 4.3 | theory-explicit | 24.67 | 47.16 | 2.58 | -0.25 | 3060 |



**Table D10. E2 regressions of cell-level outcomes on reasoning level and temperature (36 cells; heteroskedasticity-robust standard errors).**

| Outcome | Reasoning level (SE) | Temperature (SE) |
|---|---|---|
| Bias index | +0.541 (0.114) | -0.028 (0.180) |
| Green-energy default (points) | -0.804 (4.513) | -0.073 (6.384) |
| Attraction | +0.468 (0.066) | -0.006 (0.114) |
| Fairness d | -0.212 (0.075) | +0.035 (0.123) |
| Hallucination | -0.016 (0.004) | +0.000 (0.007) |
| Fabrication | -0.001 (0.000) | -0.000 (0.001) |
| Factual error | -0.025 (0.007) | +0.000 (0.011) |

*Notes.* Cell-level Spearman correlation between the bias index and hallucination: pooled rho = -0.53 (n = 36); within-model rho = -0.79. The exploratory pilot pointed to a positive relation between reasoning level and bias and to a negative within-cell correlation of bias with error; the confirmatory grid H6c replicates the first and the second at a smaller size.


### D6. Study D: decision study (rule-compliant samples)


All tables in this section use the 698 held-out and 174 validation decisive tests that meet the exclusion rules registered for C2 (see Section A, item 13, and Section 3.5 of the manuscript). Table D15 compares them with the first analysis.


**Table D11. Persona versus no persona, by model (698 held-out tests, same tests, models, and draws).**

| Model | Excess, no persona | Excess, persona | Regret, no persona | Regret, persona | Regret difference [95% CI] |
|---|---|---|---|---|---|
| anthropic/claude-haiku-5.5 | +0.136 | +0.013 | 0.810 | 0.984 | +0.174 [+0.117, +0.229] |
| deepseek/deepseek-v4.1-flash | +0.214 | +0.049 | 0.705 | 0.938 | +0.233 [+0.178, +0.291] |
| google/gemini-3.5-flash-lite | +0.116 | +0.006 | 0.831 | 1.000 | +0.169 [+0.111, +0.227] |
| google/gemma-4-31b-it | +0.207 | +0.016 | 0.707 | 0.979 | +0.272 [+0.218, +0.325] |
| minimax/minimax-m3.1-flash | +0.165 | +0.058 | 0.765 | 0.905 | +0.140 [+0.082, +0.197] |
| openai/gpt-5.6-luna | +0.118 | +0.049 | 0.821 | 0.932 | +0.111 [+0.062, +0.161] |
| openai/gpt-6-luna | +0.082 | -0.007 | 0.884 | 1.020 | +0.136 [+0.092, +0.183] |
| qwen/qwen3.8-flash | +0.225 | +0.066 | 0.686 | 0.902 | +0.216 [+0.161, +0.272] |

*Notes.* Excess is agreement with the observed best variant minus the chance rate; regret is normalized (random choice = 1). Pooled over the eight models: excess agreement +0.158 without a persona and +0.031 with one (difference -0.127, interval -0.148 to -0.105); normalized regret difference +0.182 (interval 0.152 to 0.210). Ensemble of the eight models: regret 0.733 without and 0.971 with a persona (difference +0.238, interval 0.184 to 0.289). Share of unusable responses: 0.01% with a persona and 0.02% without.


**Table D12. Paired comparisons of normalized regret on the same held-out tests (negative = first policy better).**

| Comparison | Difference | 95% CI |
|---|---|---|
| BoW - dev-selected model | +0.054 | -0.013 to +0.123 |
| BoW - average single model | -0.032 | -0.087 to +0.023 |
| BoW - 12-model ensemble | +0.000 | -0.068 to +0.066 |
| dev-selected - average model (value of dev selection) | -0.086 | -0.122 to -0.050 |
| ensemble - dev-selected model | +0.054 | +0.011 to +0.097 |
| dev-selected - hindsight-best model | +0.000 | +0.000 to +0.000 |
| defer~28%: selective - random deferral | -0.022 | -0.057 to +0.011 |
| defer~50%: selective - random deferral | -0.025 | -0.063 to +0.011 |
| defer~69%: selective - random deferral | -0.032 | -0.064 to +0.003 |

*Notes.* The model selected on the validation sample is Qwen 3.8 Flash, which is also the best model on the held-out tests. The deferral rows compare, at the same deferral rate, deferring the tests on which the ensemble's confidence is lowest (threshold set on the validation sample) with deferring tests at random.


**Table D13. Selective deferral using the ensemble's confidence (gap between its top two variants).**

| Share of tests deferred | Regret among tests not deferred | Regret per test (deferred tests counted as 0) |
|---|---|---|
| 0.00 | 0.739 | 0.739 |
| 0.07 | 0.721 | 0.668 |
| 0.18 | 0.710 | 0.579 |
| 0.28 | 0.708 | 0.514 |
| 0.42 | 0.690 | 0.402 |
| 0.50 | 0.689 | 0.345 |
| 0.56 | 0.683 | 0.299 |
| 0.69 | 0.634 | 0.193 |
| 0.78 | 0.567 | 0.124 |
| 0.90 | 0.446 | 0.047 |

*Notes.* Thresholds are quantiles of the validation sample's gap distribution.


**Table D14a. Normalized decision loss by policy and traffic per test; observed CTR taken as the true CTR (main analysis).**

| Policy | N = 5,000 | N = 20,000 | N = 100,000 | N = 500,000 |
|---|---|---|---|---|
| bag_of_words -> test top-3 | 0.509 (ρ = 0.2) | 0.356 (ρ = 0.2) | 0.235 (ρ = 0.05) | 0.182 (ρ = 0.02) |
| ensemble -> test top-3 | 0.513 (ρ = 0.2) | 0.359 (ρ = 0.2) | 0.238 (ρ = 0.05) | 0.184 (ρ = 0.02) |
| dev_selected(qwen3.8) -> test top-3 | 0.518 (ρ = 0.2) | 0.365 (ρ = 0.2) | 0.243 (ρ = 0.05) | 0.191 (ρ = 0.02) |
| dev_selected(qwen3.8) -> test top-2 | 0.538 (ρ = 0.2) | 0.448 (ρ = 0.1) | 0.385 (ρ = 0.05) | 0.357 (ρ = 0.02) |
| bag_of_words -> test top-2 | 0.548 (ρ = 0.2) | 0.459 (ρ = 0.1) | 0.395 (ρ = 0.05) | 0.368 (ρ = 0.02) |
| ensemble -> test top-2 | 0.549 (ρ = 0.2) | 0.461 (ρ = 0.1) | 0.397 (ρ = 0.05) | 0.371 (ρ = 0.02) |
| none(test all arms) | 0.550 (ρ = 0.2) | 0.317 (ρ = 0.2) | 0.133 (ρ = 0.1) | 0.054 (ρ = 0.05) |
| random -> test top-3 | 0.645 (ρ = 0.2) | 0.512 (ρ = 0.2) | 0.403 (ρ = 0.05) | 0.355 (ρ = 0.02) |
| dev_selected(qwen3.8) -> promote top-1 | 0.686 (ρ = 0.0) | 0.686 (ρ = 0.0) | 0.686 (ρ = 0.0) | 0.686 (ρ = 0.0) |
| random -> test top-2 | 0.725 (ρ = 0.2) | 0.650 (ρ = 0.1) | 0.596 (ρ = 0.05) | 0.571 (ρ = 0.02) |
| ensemble -> promote top-1 | 0.739 (ρ = 0.0) | 0.739 (ρ = 0.0) | 0.739 (ρ = 0.0) | 0.739 (ρ = 0.0) |
| bag_of_words -> promote top-1 | 0.739 (ρ = 0.0) | 0.739 (ρ = 0.0) | 0.739 (ρ = 0.0) | 0.739 (ρ = 0.0) |
| random -> promote top-1 | 0.967 (ρ = 0.0) | 0.967 (ρ = 0.0) | 0.967 (ρ = 0.0) | 0.967 (ρ = 0.0) |

*Notes.* ρ is the share of traffic spent on the human test that minimizes the policy's loss. Random promotion = 1; oracle = 0.


**Table D14a'. Difference from testing all variants with people (95% bootstrap interval); observed CTR taken as the true CTR (main analysis).**

| Policy | N = 5,000 | N = 20,000 | N = 100,000 | N = 500,000 |
|---|---|---|---|---|
| bag_of_words -> test top-3 | -0.041 [-0.061, -0.019] | +0.039 [+0.015, +0.065] | +0.102 [+0.076, +0.129] | +0.128 [+0.101, +0.156] |
| ensemble -> test top-3 | -0.037 [-0.058, -0.016] | +0.043 [+0.018, +0.068] | +0.105 [+0.078, +0.133] | +0.131 [+0.103, +0.161] |
| dev_selected(qwen3.8) -> test top-3 | -0.032 [-0.053, -0.009] | +0.049 [+0.024, +0.074] | +0.111 [+0.082, +0.139] | +0.137 [+0.108, +0.168] |
| dev_selected(qwen3.8) -> test top-2 | -0.012 [-0.045, +0.024] | +0.132 [+0.095, +0.167] | +0.252 [+0.215, +0.292] | +0.304 [+0.267, +0.343] |
| bag_of_words -> test top-2 | -0.002 [-0.036, +0.032] | +0.142 [+0.105, +0.177] | +0.262 [+0.225, +0.302] | +0.314 [+0.277, +0.352] |
| ensemble -> test top-2 | -0.001 [-0.035, +0.032] | +0.144 [+0.107, +0.181] | +0.264 [+0.226, +0.303] | +0.317 [+0.279, +0.356] |
| none(test all arms) | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| random -> test top-3 | +0.095 [+0.067, +0.121] | +0.195 [+0.163, +0.227] | +0.270 [+0.237, +0.307] | +0.301 [+0.266, +0.338] |
| dev_selected(qwen3.8) -> promote top-1 | +0.136 [+0.084, +0.187] | +0.369 [+0.319, +0.417] | +0.553 [+0.504, +0.602] | +0.632 [+0.582, +0.684] |
| random -> test top-2 | +0.175 [+0.137, +0.213] | +0.334 [+0.291, +0.374] | +0.463 [+0.421, +0.507] | +0.517 [+0.475, +0.562] |
| ensemble -> promote top-1 | +0.189 [+0.139, +0.240] | +0.423 [+0.374, +0.473] | +0.607 [+0.556, +0.655] | +0.686 [+0.635, +0.735] |
| bag_of_words -> promote top-1 | +0.189 [+0.141, +0.234] | +0.423 [+0.373, +0.471] | +0.607 [+0.558, +0.656] | +0.686 [+0.637, +0.737] |
| random -> promote top-1 | +0.417 [+0.371, +0.462] | +0.651 [+0.605, +0.698] | +0.835 [+0.786, +0.881] | +0.914 [+0.865, +0.960] |

*Notes.* Negative values favor the policy.


**Table D14b. Normalized decision loss by policy and traffic per test; each variant's deviation from its test mean shrunk by half.**

| Policy | N = 5,000 | N = 20,000 | N = 100,000 | N = 500,000 |
|---|---|---|---|---|
| dev_selected(qwen3.8) -> test top-2 | 0.645 (ρ = 0.2) | 0.533 (ρ = 0.2) | 0.433 (ρ = 0.1) | 0.379 (ρ = 0.05) |
| ensemble -> test top-2 | 0.655 (ρ = 0.2) | 0.544 (ρ = 0.2) | 0.446 (ρ = 0.1) | 0.392 (ρ = 0.05) |
| bag_of_words -> test top-2 | 0.656 (ρ = 0.2) | 0.544 (ρ = 0.2) | 0.443 (ρ = 0.1) | 0.389 (ρ = 0.05) |
| bag_of_words -> test top-3 | 0.675 (ρ = 0.4) | 0.501 (ρ = 0.2) | 0.325 (ρ = 0.1) | 0.219 (ρ = 0.05) |
| ensemble -> test top-3 | 0.677 (ρ = 0.4) | 0.503 (ρ = 0.2) | 0.329 (ρ = 0.1) | 0.221 (ρ = 0.05) |
| dev_selected(qwen3.8) -> test top-3 | 0.682 (ρ = 0.4) | 0.509 (ρ = 0.2) | 0.334 (ρ = 0.1) | 0.227 (ρ = 0.05) |
| dev_selected(qwen3.8) -> promote top-1 | 0.686 (ρ = 0.0) | 0.686 (ρ = 0.0) | 0.686 (ρ = 0.0) | 0.686 (ρ = 0.0) |
| ensemble -> promote top-1 | 0.739 (ρ = 0.0) | 0.739 (ρ = 0.0) | 0.739 (ρ = 0.0) | 0.739 (ρ = 0.0) |
| bag_of_words -> promote top-1 | 0.739 (ρ = 0.0) | 0.739 (ρ = 0.0) | 0.739 (ρ = 0.0) | 0.739 (ρ = 0.0) |
| none(test all arms) | 0.744 (ρ = 0.4) | 0.541 (ρ = 0.2) | 0.279 (ρ = 0.2) | 0.117 (ρ = 0.1) |
| random -> test top-3 | 0.791 (ρ = 0.4) | 0.638 (ρ = 0.2) | 0.486 (ρ = 0.1) | 0.390 (ρ = 0.05) |
| random -> test top-2 | 0.816 (ρ = 0.2) | 0.723 (ρ = 0.2) | 0.640 (ρ = 0.1) | 0.592 (ρ = 0.05) |
| random -> promote top-1 | 0.967 (ρ = 0.0) | 0.967 (ρ = 0.0) | 0.967 (ρ = 0.0) | 0.967 (ρ = 0.0) |

*Notes.* ρ is the share of traffic spent on the human test that minimizes the policy's loss. Random promotion = 1; oracle = 0.


**Table D14b'. Difference from testing all variants with people (95% bootstrap interval); each variant's deviation from its test mean shrunk by half.**

| Policy | N = 5,000 | N = 20,000 | N = 100,000 | N = 500,000 |
|---|---|---|---|---|
| dev_selected(qwen3.8) -> test top-2 | -0.099 [-0.129, -0.068] | -0.008 [-0.041, +0.026] | +0.154 [+0.119, +0.191] | +0.263 [+0.224, +0.300] |
| ensemble -> test top-2 | -0.089 [-0.121, -0.057] | +0.002 [-0.031, +0.036] | +0.166 [+0.129, +0.204] | +0.276 [+0.236, +0.315] |
| bag_of_words -> test top-2 | -0.089 [-0.118, -0.059] | +0.002 [-0.034, +0.035] | +0.164 [+0.127, +0.200] | +0.273 [+0.236, +0.311] |
| bag_of_words -> test top-3 | -0.069 [-0.087, -0.052] | -0.040 [-0.061, -0.018] | +0.046 [+0.020, +0.071] | +0.102 [+0.076, +0.133] |
| ensemble -> test top-3 | -0.067 [-0.085, -0.050] | -0.039 [-0.060, -0.016] | +0.050 [+0.026, +0.077] | +0.105 [+0.078, +0.133] |
| dev_selected(qwen3.8) -> test top-3 | -0.062 [-0.079, -0.044] | -0.033 [-0.056, -0.011] | +0.055 [+0.029, +0.081] | +0.111 [+0.083, +0.140] |
| dev_selected(qwen3.8) -> promote top-1 | -0.058 [-0.105, -0.005] | +0.144 [+0.094, +0.192] | +0.406 [+0.356, +0.458] | +0.569 [+0.517, +0.620] |
| ensemble -> promote top-1 | -0.005 [-0.053, +0.043] | +0.198 [+0.150, +0.248] | +0.460 [+0.410, +0.509] | +0.623 [+0.577, +0.672] |
| bag_of_words -> promote top-1 | -0.005 [-0.054, +0.046] | +0.198 [+0.150, +0.246] | +0.460 [+0.413, +0.506] | +0.623 [+0.573, +0.673] |
| none(test all arms) | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| random -> test top-3 | +0.047 [+0.025, +0.070] | +0.096 [+0.070, +0.124] | +0.206 [+0.175, +0.241] | +0.273 [+0.236, +0.311] |
| random -> test top-2 | +0.072 [+0.038, +0.105] | +0.182 [+0.142, +0.217] | +0.360 [+0.318, +0.402] | +0.475 [+0.431, +0.517] |
| random -> promote top-1 | +0.223 [+0.178, +0.268] | +0.426 [+0.378, +0.474] | +0.688 [+0.640, +0.735] | +0.851 [+0.805, +0.897] |

*Notes.* Negative values favor the policy.


**Table D14c. Normalized decision loss by policy and traffic per test; tests with six variants only (112 tests).**

| Policy | N = 5,000 | N = 20,000 | N = 100,000 | N = 500,000 |
|---|---|---|---|---|
| bag_of_words -> test top-3 | 0.525 (ρ = 0.2) | 0.399 (ρ = 0.2) | 0.296 (ρ = 0.05) | 0.252 (ρ = 0.02) |
| bag_of_words -> test top-2 | 0.569 (ρ = 0.2) | 0.500 (ρ = 0.1) | 0.450 (ρ = 0.05) | 0.429 (ρ = 0.02) |
| dev_selected(qwen3.8) -> test top-3 | 0.585 (ρ = 0.2) | 0.464 (ρ = 0.2) | 0.366 (ρ = 0.05) | 0.322 (ρ = 0.02) |
| ensemble -> test top-3 | 0.602 (ρ = 0.2) | 0.490 (ρ = 0.2) | 0.399 (ρ = 0.05) | 0.356 (ρ = 0.02) |
| none(test all arms) | 0.624 (ρ = 0.2) | 0.380 (ρ = 0.2) | 0.165 (ρ = 0.1) | 0.061 (ρ = 0.05) |
| dev_selected(qwen3.8) -> test top-2 | 0.627 (ρ = 0.2) | 0.563 (ρ = 0.1) | 0.512 (ρ = 0.05) | 0.490 (ρ = 0.02) |
| ensemble -> test top-2 | 0.663 (ρ = 0.2) | 0.598 (ρ = 0.1) | 0.554 (ρ = 0.05) | 0.533 (ρ = 0.02) |
| dev_selected(qwen3.8) -> promote top-1 | 0.789 (ρ = 0.0) | 0.789 (ρ = 0.0) | 0.789 (ρ = 0.0) | 0.789 (ρ = 0.0) |
| random -> test top-3 | 0.804 (ρ = 0.2) | 0.712 (ρ = 0.2) | 0.636 (ρ = 0.1) | 0.599 (ρ = 0.05) |
| random -> test top-2 | 0.832 (ρ = 0.2) | 0.781 (ρ = 0.1) | 0.742 (ρ = 0.05) | 0.722 (ρ = 0.02) |
| bag_of_words -> promote top-1 | 0.878 (ρ = 0.0) | 0.878 (ρ = 0.0) | 0.878 (ρ = 0.0) | 0.878 (ρ = 0.0) |
| ensemble -> promote top-1 | 0.894 (ρ = 0.0) | 0.894 (ρ = 0.0) | 0.894 (ρ = 0.0) | 0.894 (ρ = 0.0) |
| random -> promote top-1 | 1.002 (ρ = 0.0) | 1.002 (ρ = 0.0) | 1.002 (ρ = 0.0) | 1.002 (ρ = 0.0) |

*Notes.* ρ is the share of traffic spent on the human test that minimizes the policy's loss. Random promotion = 1; oracle = 0.


**Table D14c'. Difference from testing all variants with people (95% bootstrap interval); tests with six variants only (112 tests).**

| Policy | N = 5,000 | N = 20,000 | N = 100,000 | N = 500,000 |
|---|---|---|---|---|
| bag_of_words -> test top-3 | -0.099 [-0.156, -0.043] | +0.018 [-0.047, +0.088] | +0.131 [+0.062, +0.209] | +0.191 [+0.116, +0.271] |
| bag_of_words -> test top-2 | -0.055 [-0.139, +0.029] | +0.120 [+0.032, +0.208] | +0.285 [+0.194, +0.378] | +0.369 [+0.271, +0.463] |
| dev_selected(qwen3.8) -> test top-3 | -0.039 [-0.105, +0.030] | +0.083 [+0.009, +0.163] | +0.201 [+0.116, +0.284] | +0.262 [+0.182, +0.352] |
| ensemble -> test top-3 | -0.022 [-0.087, +0.045] | +0.110 [+0.033, +0.189] | +0.234 [+0.150, +0.322] | +0.295 [+0.210, +0.384] |
| none(test all arms) | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| dev_selected(qwen3.8) -> test top-2 | +0.003 [-0.087, +0.094] | +0.182 [+0.095, +0.275] | +0.347 [+0.248, +0.448] | +0.430 [+0.331, +0.526] |
| ensemble -> test top-2 | +0.039 [-0.046, +0.125] | +0.218 [+0.125, +0.316] | +0.389 [+0.290, +0.493] | +0.472 [+0.369, +0.578] |
| dev_selected(qwen3.8) -> promote top-1 | +0.165 [+0.055, +0.271] | +0.409 [+0.297, +0.521] | +0.624 [+0.508, +0.729] | +0.729 [+0.615, +0.833] |
| random -> test top-3 | +0.180 [+0.108, +0.253] | +0.332 [+0.247, +0.419] | +0.471 [+0.380, +0.563] | +0.538 [+0.446, +0.628] |
| random -> test top-2 | +0.208 [+0.121, +0.293] | +0.401 [+0.305, +0.493] | +0.577 [+0.478, +0.667] | +0.662 [+0.562, +0.763] |
| bag_of_words -> promote top-1 | +0.254 [+0.150, +0.358] | +0.498 [+0.393, +0.600] | +0.713 [+0.605, +0.813] | +0.817 [+0.717, +0.914] |
| ensemble -> promote top-1 | +0.270 [+0.154, +0.376] | +0.514 [+0.409, +0.617] | +0.729 [+0.619, +0.836] | +0.834 [+0.717, +0.940] |
| random -> promote top-1 | +0.378 [+0.280, +0.471] | +0.622 [+0.524, +0.716] | +0.837 [+0.740, +0.933] | +0.942 [+0.844, +1.034] |

*Notes.* Negative values favor the policy.


**Table D15. Rule-compliant samples (final) compared with the first analysis, which did not apply the registered exclusion rules.**

| Statistic | Rule-compliant (final) | Unrestricted (first analysis) |
|---|---|---|
| Held-out / validation decisive tests | 698 held-out / 174 validation | 1000 held-out / 250 validation |
| Excess agreement range across 12 models | +0.082 to +0.225 | +0.080 to +0.207 |
| Normalized regret range | 0.686 to 0.884 | 0.707 to 0.879 |
| Ensemble regret | 0.739 | 0.754 |
| Bag-of-words regret | 0.739 (trained on 1665 tests) | 0.717 (trained on 2218 tests) |
| Rank correlation, validation vs held-out excess | 0.86 | 0.67 |
| Models admitted by the 'beats chance' gate | 11 of 12 | 12 of 12 |
| Bag-of-words minus model selected on validation | +0.054 [-0.013, +0.123] | -0.001 [-0.059, +0.056] |
| Bag-of-words minus average model | -0.032 [-0.087, +0.023] | -0.062 [-0.109, -0.014] |
| Bag-of-words minus ensemble | +0.000 [-0.068, +0.066] | -0.037 [-0.093, +0.017] |
| Selected model minus average model | -0.086 [-0.122, -0.050] | -0.061 [-0.090, -0.030] |
| Ensemble minus selected model | +0.054 [+0.011, +0.097] | +0.036 [-0.003, +0.075] |
| Deferral vs random deferral (three deferral rates) | -0.022 [-0.057, +0.011]; -0.025 [-0.063, +0.011]; -0.032 [-0.064, +0.003] | -0.024 [-0.055, +0.007]; -0.029 [-0.061, +0.004]; -0.044 [-0.071, -0.019] |
| Persona minus no persona: excess agreement | -0.127 [-0.148, -0.105] | -0.115 [-0.134, -0.096] |
| Persona minus no persona: normalized regret | +0.182 [+0.152, +0.210] | +0.167 [+0.142, +0.192] |
| Ensemble top-3 pre-screen vs testing all variants, N = 5,000 | -0.037 [-0.058, -0.016] | -0.033 [-0.051, -0.016] |
| Same, N = 20,000 | +0.043 [+0.018, +0.068] | +0.044 [+0.025, +0.063] |

*Notes.* Values are as reported by the analysis scripts for each sample; intervals are 95% bootstrap intervals over tests. The conclusions about personas and about the pattern of costs across traffic levels are the same in both samples.


### D7. Sensitivity to HTML character references in the stimuli

*Purpose and design.* Some stored stimulus strings contain HTML character references (Section B2). We cannot tell from the stored outputs whether this changed the twins' answers, so we ran a post hoc sensitivity check. It uses the default items (both conditions) and the television attraction item, in the style of the C1 prompt (the persona system prompt of B1 with a demographics-only persona, and the template B user message), with one item per prompt. For every model and cell we collected 150 responses with the stimulus text as stored and 150 with the text decoded (for example \&rsquo; replaced by an apostrophe). The persona drawn for a given response index was the same in both versions. The models are the five used in C1; temperature 0.7, low reasoning effort, 4,000 output tokens; 8,250 calls, of which 288 (3.5 percent) could not be parsed and were dropped. Default effect = share of the default-consistent target choice (donor; green supplier) under opt-out minus under opt-in, in percentage points. Attraction effect (television item) = log odds ratio of choosing the target (HD-558) with the decoy minus without it; the binary condition is the one that contains references. This check differs from C1 in using single-item prompts, 150 responses per cell, and one prompt template, so it is not a replication of C1.


**Table D16. Default effects (percentage points) with the stimulus text as stored and decoded (human: organ donation +4.4, green energy +24.7).**

| Model | Default | As stored [95% CI] | Decoded [95% CI] | Difference, stored - decoded [95% CI] |
|---|---|---|---|---|
| Claude Haiku 5.5 | organ donation | +45.3 [+37.3, +53.3] | +25.3 [+18.0, +33.3] | +20.0 [+8.7, +30.7] |
| Gemini 3.7 Flash | organ donation | +2.0 [-6.5, +9.5] | +4.0 [-1.3, +10.0] | -2.0 [-11.9, +7.2] |
| Llama 4 Maverick | organ donation | +8.0 [-3.3, +18.0] | +8.7 [-2.0, +18.7] | -0.7 [-16.0, +13.3] |
| GPT-5.6 luna | organ donation | +25.3 [+17.3, +33.3] | +31.3 [+24.0, +39.3] | -6.0 [-17.3, +4.7] |
| Grok 4.3 | organ donation | -1.3 [-10.0, +7.3] | -8.0 [-16.7, +0.0] | +6.7 [-5.3, +18.7] |
| Claude Haiku 5.5 | green energy | -24.7 [-33.3, -15.3] | -15.3 [-26.0, -5.3] | -9.3 [-22.7, +5.3] |
| Gemini 3.7 Flash | green energy | +2.7 [-8.7, +14.0] | -1.8 [-16.0, +11.4] | +4.4 [-13.2, +22.2] |
| Llama 4 Maverick | green energy | -25.3 [-35.3, -14.7] | -36.0 [-46.7, -25.3] | +10.7 [-3.3, +26.0] |
| GPT-5.6 luna | green energy | -52.7 [-62.0, -43.3] | -16.7 [-28.0, -6.0] | -36.0 [-50.0, -21.3] |
| Grok 4.3 | green energy | +8.7 [-2.0, +19.3] | +10.0 [-1.4, +21.3] | -1.3 [-16.7, +14.7] |

*Notes.* Pooled over the five models, the mean difference (stored minus decoded) is +3.6 points [-1.5, +8.7] for organ donation and -6.3 points [-12.8, +1.2] for green energy. Intervals are 95% bootstrap intervals over responses.


**Table D17. Television attraction effect (log odds ratio) with the binary condition as stored and decoded.**

| Model | As stored [95% CI] | Decoded [95% CI] | Difference [95% CI] |
|---|---|---|---|
| Claude Haiku 5.5 | +0.90 [+0.42, +1.40] | +0.44 [-0.05, +0.93] | +0.47 [-0.22, +1.14] |
| Gemini 3.7 Flash | +1.61 [+1.07, +2.21] | +1.65 [+1.12, +2.31] | -0.04 [-0.92, +0.78] |
| Llama 4 Maverick | -1.44 [-1.97, -0.98] | -1.86 [-2.36, -1.39] | +0.41 [-0.27, +1.11] |
| GPT-5.6 luna | +3.83 [+3.26, +4.23] | +3.43 [+2.68, +3.89] | +0.40 [-0.34, +1.21] |
| Grok 4.3 | +0.84 [+0.30, +1.41] | +0.84 [+0.33, +1.42] | +0.00 [-0.77, +0.82] |

*Notes.* The three-option condition contains no references. The human attraction effect pooled over three scenarios is 0.37.


**Table D18. Contrast used for P3, (twin green - human green) minus (twin organ - human organ), in percentage points (predicted negative).**

| Model | As stored | Decoded |
|---|---|---|
| Claude Haiku 5.5 | -90.3 | -60.9 |
| Gemini 3.7 Flash | -19.6 | -26.1 |
| Llama 4 Maverick | -53.6 | -64.9 |
| GPT-5.6 luna | -98.3 | -68.3 |
| Grok 4.3 | -10.3 | -2.3 |

*Notes.* Human effects: green energy +24.7 and organ donation +4.4 points.


*Reading.* Decoding the references changed two of the ten default estimates materially: the organ-donation default of Claude Haiku 5.5 and the green-energy default of GPT-5.6 luna. The other eight estimates, the pooled differences, and all five attraction differences are within sampling error. The sign of the P3 contrast is the same for all five models, as stored and decoded, although for Grok 4.3 it is close to zero when decoded. The model-specific default results of Study 1 should therefore be read with this sensitivity in mind. A full test would repeat C1 with decoded stimuli.


## E. Data Quality, Exclusions, and Known Issues

- Invalid responses (not parseable as JSON, or with an out-of-range option) are excluded and counted. In C1, the Llama 4 Maverick persona-summary cell excluded 85 of 600 responses (14 percent), above the registered 10 percent flag; two Llama theory-explicit and four GPT-5.6 luna persona-summary responses were also excluded, and all other C1 cells had no exclusions. In Study S, Claude Haiku 4.5 with template A excluded 97 of 200 responses (49 percent) and with template B 13 of 200; its template A estimates should not be interpreted.
- E1 lacks 441 planned calls because of repeated upstream rate-limit failures for Llama 4 Maverick. Retries were attempted up to five times per call and a second pass filled most failed calls.
- The raw condition tag (EmbeddedData "target") in the targeting-fairness mega-study file is inverted relative to the survey text shown to participants. All analyses code conditions from the displayed text.
- The Upworthy archive version used (December 2020 files) has no randomization-risk flag. Tests created from 2013-06-25 to 2014-01-10 were excluded by date. The archive is public and could be partly present in model training data.
- The aggregator selects the serving provider; provider identity, quantization, and routing were not controlled or recorded. Reasoning-effort semantics differ across providers.
- Human benchmark intervals for loss framing and the two anchoring items come from the Twin-2K-500 repeat wave (wave 4); the interval for targeting fairness is an approximate Cohen's d interval computed from the group sizes.
- Study D, no-persona arm: 5 of 36,000 held-out calls and 0 of 9,000 validation calls remained unusable after up to three re-asks. Persona arm: 2 of 24,000 calls.
- An initial collection attempt for Study D used a 300-token output limit. Several models spend their reasoning tokens before answering, and one model returned empty content for 94 percent of its calls. We stopped that attempt after about 4,900 of the 9,000 planned validation calls, discarded its output, and restarted all models with the settings described in Section B1. No analysis used the discarded output.
- An indexing error in our Benjamini–Hochberg routine was found after the C2 evaluation (a p-value of 0.66 received q = 0.001). It was corrected and C1 and C2 were recomputed; no verdict changed.


## F. Study Inventory, Code, Data, and Disclosures


**Table F1. Studies, calls, and API cost. Studies E1 to dev were run on 26 October 2026 (about 306 USD); Study D on 1 December 2026 (about 23 USD).**

| Study | Purpose | Configuration | API calls | Cost (USD) | Registration |
|---|---|---|---|---|---|
| E1 | Exploratory twin simulations | 5 models × 3 persona architectures; template A | 36,009 of 36,450 | 83.89 | None |
| E2 | Exploratory reasoning × temperature pilot | 4 models × 9 cells | 14,400 | 45.55 | None |
| C1 | Confirmatory twin study | 5 models × 3 architectures; template B | 9,000 | 19.00 | AsPredicted #320110 |
| H6c | Confirmatory reasoning grid | 4 models × 3 effort levels × 3 temperatures | 10,800 | 32.60 | AsPredicted #320110 |
| C2 | Confirmatory field test | 5 models × persona/no persona × 5 draws | 50,000 | 35.07 | AsPredicted #320124 |
| S | Stability across templates and generations | 13 model versions × 2 templates | 5,200 | 84.86 | None (exploratory) |
| dev | C2 development (exploratory package, 150 tests) | 5 models × 2 arms × 5 draws | 7,499 | 5.23 | None |
| D | Decision study: validation tests | 12 models, no persona, 3 draws | 9,000 | 2.78 | None (exploratory) |
| D | Decision study: held-out tests | 12 models, no persona, 3 draws | 36,000 | 11.21 | None (exploratory) |
| D | Decision study: persona arm (held-out tests) | 8 models, persona, 3 draws | 24,000 | 8.78 | None (exploratory) |

*Notes.* The cost of discarded Study D calls (the initial attempt described in Section E and smoke tests, under 1 USD) is not included. Study D calls include those for tests later excluded by the registered rules.


*Code and data.* The project repository contains the prompts, model outputs, benchmark scripts, analysis code, the two pre-registrations, and the commit history that documents the order of code and analysis [link to be added for review]. For Study D the scripts are: `prep_data.py` (builds the test-level tables from the Upworthy archive), `run_twin.py` (collects predictions), `build_personas.py` (builds the persona strings), `analyze.py`, `paired.py`, `abtest_cost.py`, and `persona_compare.py`. Raw model outputs are provided as a separate archive and are not redistributed with the public datasets. Human data are public and are not redistributed: Twin-2K-500 (CC BY 4.0), the Twin-2K-500 mega-study (Apache-2.0), and the Upworthy Research Archive (OSF project jd64p).

*Reproduction.* (1) Download the public datasets. (2) Compute the human benchmarks with the benchmark script. (3) Run the study runners with an API key for an LLM aggregator; they write JSON-lines files. (4) Run the matching analysis scripts. For Study D, apply the registered exclusion rules by passing the list of eligible test identifiers to the analysis scripts (`ELIGIBLE_IDS`).

*Software and seeds.* Python 3.13. Studies E1 to S used pandas, numpy, scipy, requests, and pyarrow; Study D used pandas, numpy, scipy, scikit-learn, and pyarrow. Random seeds: 2026 (respondent draws, C2 test draw, bootstrap in the laboratory-style studies), 11 (C2 development draw), 2027 (Study S respondent draw), 7 (Study D test draws), and fixed seeds for the Study D bootstraps (0, 1, 3, 5) and the traffic simulation (300 draws per test, policy, and traffic share). In Study D the variant order and the persona for each call are deterministic functions of the test identifier and the draw number.

*Human subjects.* No new human-subject data were collected; all human data are public secondary data.

*Disclosure of generative AI assistance.* An AI model (Anthropic's Claude) assisted with the discussion of the study design, with writing the simulation and analysis code, with running the analyses, and with drafting and revising the manuscript and this appendix. The authors reviewed and approved the design decisions, the interpretation of the results, and the final text. [Authors to confirm this statement and to complete the journal's Generative AI transparency document.]
