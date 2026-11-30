// Builds response_to_reviewer3.docx. Usage: node make_response3.js response_to_reviewer3.docx
const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, AlignmentType, BorderStyle, Footer, PageNumber } = require('docx');

const FONT = 'Times New Roman';
const J = AlignmentType.JUSTIFIED;
// **bold** and *italic* segments -> runs
// _{x} -> subscript, ^{x} -> superscript, inside any segment
function sub(text, base) {
  return text.split(/(_\{[^}]*\}|\^\{[^}]*\})/).filter(Boolean).map(s =>
    s.startsWith('_{') ? new TextRun({ ...base, text: s.slice(2, -1), subScript: true })
      : s.startsWith('^{') ? new TextRun({ ...base, text: s.slice(2, -1), superScript: true })
        : new TextRun({ ...base, text: s }));
}
function runs(text, base = {}) {
  return text.split(/(\*\*[^*]+\*\*|\*[^*]+\*)/).filter(Boolean).flatMap(s =>
    s.startsWith('**') ? sub(s.slice(2, -2), { ...base, bold: true })
      : s.startsWith('*') ? sub(s.slice(1, -1), { ...base, italics: !base.italics })
        : sub(s, base));
}
const P = (t, o = {}) => new Paragraph({ children: runs(t), spacing: { after: 140 }, alignment: J, ...o });
const H = t => new Paragraph({ children: [new TextRun({ text: t, bold: true, size: 24 })], spacing: { before: 300, after: 120 }, keepNext: true });
const comment = t => new Paragraph({
  children: runs(t, { italics: true }), spacing: { after: 140 }, alignment: J, keepNext: true,
  indent: { left: 340 }, border: { left: { style: BorderStyle.SINGLE, size: 12, color: '999999', space: 8 } },
});
const label = t => new Paragraph({ children: [new TextRun({ text: t, bold: true })], spacing: { before: 60, after: 80 }, keepNext: true });
const quote = t => new Paragraph({
  children: runs(t, { size: 20 }), spacing: { after: 120 }, alignment: J, indent: { left: 567, right: 340 },
  shading: { type: 'clear', color: 'auto', fill: 'F2F2F2' },
});
const item = t => new Paragraph({ children: runs(t), numbering: { reference: 'bullets', level: 0 }, spacing: { after: 80 }, alignment: J });


const C = [];
C.push(new Paragraph({ children: [new TextRun({ text: 'Response to Reviewer 3', bold: true, size: 32 })], alignment: AlignmentType.CENTER, spacing: { after: 200 } }));
C.push(P('**Manuscript:** A Stochastic Maintenance-Scheduling Framework for Deployed Large Language Models (previously titled "Mathematical Modeling of Large Language Model Maintenance: A Stochastic Optimal-Control Framework for Retraining Scheduling, Knowledge Retention, and Alignment Preservation")', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Journal:** *Electronics* (MDPI)', { alignment: AlignmentType.LEFT, spacing: { after: 40 } }));
C.push(P('**Authors:** Ook Lee and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));

C.push(P('We thank the reviewer for a thorough and demanding review. We agree that the experimental evaluation of the original submission—one 70M-parameter model, synthetic data only, and a single random seed—could not support general claims, and that its reproducibility was insufficient. We have therefore rebuilt the case study from scratch as a public, reproducible package and extended it substantially:'));
C.push(item('**Real data.** A new world of 435 real time-varying facts (heads of government, company chief executives, and football head coaches) with their 670 recorded changes from January 2020 to December 2024, built from time-stamped Wikidata statements.'));
C.push(item('**Four models, two architectures.** Pythia-70M, Pythia-160M, and Pythia-410M (GPT-NeoX) and Qwen2.5-0.5B (Qwen2).'));
C.push(item('**Five seeds.** Every model is run with seeds 0–4 in both worlds (40 runs). All results are reported as mean, standard deviation, and 95% confidence intervals.'));
C.push(item('**Full documentation and a public repository.** A new Appendix A gives the dataset construction and quality checks, all prompts, all hyperparameters, the accuracy of the base models, and the software and hardware. Code, data, and per-run results are in a public repository.'));
C.push(P('The extended experiments confirmed some findings of the original case study and overturned others; we report both. The closed-loop evaluation (Section 8.5) has been recalibrated to the new measurements. Each comment is reproduced below in italics, followed by our response and the changes made.'));
C.push(P('**Note on numbering.** Numbers below refer to the revised manuscript. Table 1 (comparison with the closest studies) is new, so the tables of the main text are renumbered; Tables 8–11, Figure 2, and Appendix A (Tables A1–A4) contain the new experimental results.'));

// ---------------------------------------------------------------- Comment 1
C.push(H('Comment 1'));
C.push(comment('The scientific originality of the manuscript has not been sufficiently established. A substantial part of the proposed mathematical framework is based on existing reliability theory, EWC, renewal-reward theory and Markov decision processes. The authors should state what the study contributes beyond combining existing methods and explain how the framework differs from the most closely related studies.'));
C.push(label('Response'));
C.push(P('We agree that the building blocks are classical, and the revised manuscript says so explicitly: the square-root interval is the economic-order-quantity result of inventory and reliability theory, and the threshold structure rests on a standard monotonicity argument for replacement problems. The contribution lies in what these tools yield once LLM-specific quantities are put into them, and in measuring those quantities. We now state four contributions that go beyond combining existing methods:'));
C.push(item('**Forgetting as imperfect repair charged twice.** Update-induced forgetting is identified with imperfect-repair damage that enters the cost both once per update and as a permanent flow. This makes its long-run cost explicit and gives the conditions, including partial effectiveness (Section 5.5), under which a safer mechanism should be preferred. In the existing retraining-policy literature, forgetting carries no cost.'));
C.push(item('**One decision over mechanisms and timing.** The framework decides when to update, how much, and by which mechanism (editing, parameter-efficient fine-tuning, full retraining) in one MDP, with conditions under which the optimal policy escalates through a menu (Proposition 1). Prior work decides either the timing of a single retraining action, or how to update without deciding when.'));
C.push(item('**Retrieval as compensator and as action.** Retrieval augmentation is modeled as a feedback compensator with a closed-form break-even condition, and alternatively as an action in the MDP. No closely related study models retrieval at all.'));
C.push(item('**Measured inputs.** The model’s inputs are measured on real models with real drift (Section 8.4), and the policy is evaluated in closed loop against calendar and drift-alarm baselines (Section 8.5).'));
C.push(P('To show the difference from the closest studies concretely, Section 2.6 now includes Table 1, which compares the framework with cost-aware and budget-constrained retraining policies (Mahadevan and Mathioudakis; Beytur et al.), empirical cadence studies (Williams et al.), continual learning and EWC, and condition-based maintenance via MDPs, along four dimensions: the decision modeled, the update mechanisms and treatment of forgetting, retrieval, and evaluation.'));
C.push(label('Changes'));
C.push(item('**Section 1.3**: the novelty paragraph separates the classical building blocks from what is new.'));
C.push(item('**Section 2.6 and Table 1** (new): comparison with the closest studies.'));

// ---------------------------------------------------------------- Comment 2
C.push(H('Comment 2'));
C.push(comment('No real-world datasets or standard benchmark datasets were used in the experimental evaluation. Conducting experiments exclusively on synthetic data limits the validity and generalizability of the proposed approach under real-world conditions. The proposed approach should also be evaluated on datasets that capture real-world temporal knowledge changes.'));
C.push(label('Response'));
C.push(P('We agree, and we have added a real-world dataset of temporal knowledge changes. We built it from time-stamped Wikidata statements, which record when each value of a fact started and ended:'));
C.push(item('**Facts.** 435 real time-varying facts in three relations: the head of government of 135 sovereign states (P6), the chief executive officer of 150 companies (P169), and the head coach of 150 association football clubs (P286).'));
C.push(item('**Changes.** The value of each fact on 1 January 2020 and all 670 recorded changes up to 31 December 2024; 61% of the facts change at least once.'));
C.push(item('**Retention suite.** The inception year of each entity, which does not change.'));
C.push(P('All four models were evaluated on this world with five seeds, using the same protocol as for the synthetic world, with time measured in months. The real data changed the findings in two important ways:'));
C.push(item('**Real drift is bursty.** Its dispersion index is 2.88, against 0.72–1.13 for the synthetic Poisson drift, because coaches change around season ends and heads of government around elections. Staleness still grows close to linearly, at 0.92–0.95 percentage points per month, but the linear fit is looser (R^{2} 0.88–0.89, against at least 0.99 for synthetic drift).'));
C.push(item('**Retrieval works differently on real facts.** On synthetic facts, a store covering 60% of the facts absorbs 56–58% of the drift for every model. On real facts it absorbs only 11% for Pythia-70M and Pythia-160M, 41% for Pythia-410M, and 59% for Qwen2.5-0.5B. Small models largely ignore a retrieved note that contradicts what they learned about real entities in pre-training. This finding, which the synthetic data could not reveal, shows that the absorbed share is a property of the model as well as of the store and must be measured per model (Sections 7.2 and 8.4).'));
C.push(P('The closed-loop evaluation was also repeated with the recorded monthly changes replayed in place of Poisson arrivals (Section 8.5). The dataset, the SPARQL queries, and the cached raw query results are in the public repository, so the dataset can be rebuilt exactly.'));
C.push(label('Changes'));
C.push(item('**Section 8.4**: the case study now uses the synthetic world and the Wikidata world; Figure 2(b) and Tables 8 and 9 report the Wikidata results.'));
C.push(item('**Section 8.5**: closed-loop evaluation in the Wikidata world, including a replay of the recorded changes.'));
C.push(item('**Appendix A.1 and Table A1** (new): construction and statistics of the Wikidata world.'));

// ---------------------------------------------------------------- Comment 3
C.push(H('Comment 3'));
C.push(comment('Although the general structure of the synthetic dataset is described, the data generation process is not explained in sufficient detail. Furthermore, the manuscript does not provide a systematic evaluation of the dataset’s quality, reliability, consistency, diversity, or ability to represent real-world conditions.'));
C.push(label('Response'));
C.push(P('We agree. Appendix A.1 now describes the generation of the synthetic world step by step:'));
C.push(item('**Entities and values.** 150 company names and a pool of eight candidate values per attribute, generated for each seed from random pronounceable syllables.'));
C.push(item('**Facts.** Three dynamic attributes (450 facts) and one static attribute (founding year, 150 facts), with initial values drawn uniformly from the pools.'));
C.push(item('**Drift.** Poisson drift events at a rate of 3 per day over 60 days, each replacing the value of a uniformly chosen dynamic fact with a different candidate.'));
C.push(P('Every seed generates its own names and drift sequence. The same appendix documents the construction of the Wikidata world: the SPARQL queries, the filters, the reconstruction of each fact’s timeline from start and end qualifiers, and the choice of candidates. We have added a systematic evaluation of both worlds:'));
C.push(item('**Consistency.** An automated check confirms that every fact has exactly eight distinct candidates that include every value it takes, that every timeline is sorted and every change differs from the previous value, and that no prompt is empty or duplicated. No violations were found in either world.'));
C.push(item('**Diversity and drift statistics (Table A1).** Number of facts, distinct values per relation, number of changes, the share of facts that change, the event rate, and the dispersion of event counts.'));
C.push(item('**Absence from pre-training (Table A4).** Before fine-tuning, every model is at chance (11–15%, against 12.5%) on the synthetic facts, which confirms that they are new to the models. On the Wikidata facts, the models know 15–33% of the values valid in January 2020.'));
C.push(item('**Representativeness.** We now state explicitly that the synthetic world is not meant to represent real-world conditions: its role is to isolate the drift process from prior knowledge. The Wikidata world serves the reviewer’s concern about real-world conditions (Comment 2). Comparing the two worlds shows where the synthetic data are and are not representative. Staleness growth is similar, but real drift is overdispersed and retrieval absorption is model-dependent.'));
C.push(label('Changes'));
C.push(item('**Appendix A.1** (new): generation of the synthetic world, construction of the Wikidata world, and quality checks.'));
C.push(item('**Tables A1 and A4** (new): dataset statistics and base-model accuracy.'));
C.push(item('**Repository**: the scripts build_wikidata_world.py, dataset_stats.py, and base_accuracy.py reproduce these checks.'));

// ---------------------------------------------------------------- Comment 4
C.push(H('Comment 4'));
C.push(comment('The experiments were conducted using only the EleutherAI Pythia-70M model, which has 70 million parameters. The rationale for selecting this model is not sufficiently explained. To demonstrate the generalizability of the proposed approach, comparative experiments should be conducted using LLMs with different architectures and parameter sizes.'));
C.push(label('Response'));
C.push(P('We agree. The case study now uses four models of two architectures and sizes from 70M to 494M parameters: Pythia-70M, Pythia-160M, and Pythia-410M (GPT-NeoX) and Qwen2.5-0.5B (Qwen2). The rationale, now stated in Section 8.4 and Appendix A.3, is twofold:'));
C.push(item('the Pythia suite provides models of the same architecture trained on the same data, so that model size can be varied in isolation;'));
C.push(item('Qwen2.5-0.5B adds a different architecture and a more recent pre-training corpus.'));
C.push(P('Every measurement in the case study—staleness slopes, retrieval absorption, and the cost, effectiveness, and forgetting of each mechanism—is repeated for each model at a cost of 40 GPU runs. Models of this size can be fine-tuned many times on a single GPU, which the protocol requires. We state in Section 10.5 that the conclusions have not been tested on multi-billion-parameter models.'));
C.push(P('The comparison changed the results in ways that a single model could not show:'));
C.push(item('**Retrieval absorption depends on the model.** On real facts, the absorbed share ranges from 0.11 to 0.59 across the four models (Comment 2).'));
C.push(item('**LoRA’s effectiveness depends on the model.** LoRA is almost as effective as full fine-tuning for Qwen2.5-0.5B in both worlds and for Pythia-410M on synthetic facts, at about 36–52% of its cost and with little forgetting. For the smaller Pythia models it removes much less error and forgets 2–4 percentage points.'));
C.push(item('**The localized edit increases error.** In the synthetic world it increases total error on average for every model, and in no configuration does it reliably reduce it.'));
C.push(P('We must also report that the last two results reverse the single-model, single-seed findings of the original submission, in which the localized edit appeared effective and LoRA harmful. With five seeds and four models the evidence is clear, and the paper now reports the new findings. The conclusion the paper draws is unchanged and, we believe, strengthened. The ordering of mechanisms required by Proposition 1 is a property to be measured per model, not assumed from a mechanism’s name. A mechanism that fails it is screened out of the menu, and the MDP instantiated with the measured parameters never selects the edit.'));
C.push(label('Changes'));
C.push(item('**Section 8.4**: four models; rationale; Tables 8 and 9 report all models.'));
C.push(item('**Section 8.5**: closed loop for all eight combinations of world and model (Table 11).'));
C.push(item('**Appendix A.3 and Table A3** (new): models and hyperparameters.'));
C.push(item('**Sections 6.3, 6.5, 9.3, and 10.5**: updated to the new mechanism results.'));

// ---------------------------------------------------------------- Comment 5
C.push(H('Comment 5'));
C.push(comment('The experiments were conducted using only a single random seed. To show that the results are statistically reliable, the experiments should be repeated with different random seeds, mean, standard deviation and confidence intervals should be reported.'));
C.push(label('Response'));
C.push(P('We agree. Every configuration is now run with five seeds (0–4). The seed sets the synthetic world (names, initial values, and drift sequence), the facts indexed by retrieval, the logged drift events, the wrong candidates used in deployment notes, the LoRA initialization, and the order of training examples. Tables 8 and 9 report the mean and standard deviation over seeds for every quantity, and the 95% Student-t confidence interval for the retrieval-absorbed share. Examples:'));
C.push(item('the staleness slope of Qwen2.5-0.5B is 0.518 (SD 0.044) percentage points per day in the synthetic world;'));
C.push(item('its absorbed share is 0.58 (95% CI 0.55–0.61) on synthetic facts and 0.59 (0.57–0.62) on real facts, against 0.11 (0.09–0.14) for Pythia-70M on real facts.'));
C.push(P('The standard deviations proved essential. For the smaller models, the error removed by LoRA and by the localized edit varies across seeds by as much as its mean, which is why the single-seed results of the original submission were misleading (Comment 4). The closed-loop results in Section 8.5 are means over 50 simulation runs with common random numbers, with 95% confidence intervals given in the table notes.'));
C.push(label('Changes'));
C.push(item('**Section 8.4, Tables 8 and 9, and Figure 2**: five seeds; mean, standard deviation, and confidence intervals.'));
C.push(item('**Appendix A.3**: what the seed controls.'));

// ---------------------------------------------------------------- Comment 6
C.push(H('Comment 6'));
C.push(comment('The software and hardware environments used in the experiments are not described in sufficient detail. The authors should specify the programming language, libraries and their versions, hardware configuration, and technical details of the RAG implementation. Furthermore, the manuscript states that the source code and dataset are available upon request. To ensure transparency and reproducibility, the source code, dataset, and experimental configuration files should be shared in a publicly accessible repository (e.g., GitHub or Zenodo), with the repository link provided in the manuscript.'));
C.push(label('Response'));
C.push(P('We agree. Appendix A.5 now specifies the software and hardware:'));
C.push(item('**Software.** Python 3.11.10, PyTorch 2.4.1 with CUDA 12.4, Transformers 4.46.3, PEFT 0.13.2, and Accelerate 1.1.1. All computations are in float32.'));
C.push(item('**Hardware.** Single NVIDIA GPUs (RTX A6000 48 GB, A40 48 GB, H100 80 GB, and H200 141 GB); the GPU used by each run is recorded in its result file. A run took 15–59 minutes.'));
C.push(P('Appendix A.2 describes the retrieval implementation in technical detail. Retrieval is deliberately idealized so that its effect on the drift process can be separated from retriever quality:'));
C.push(item('a fixed random 60% of the dynamic facts are indexed;'));
C.push(item('the index stores their current values and is refreshed at every evaluation step;'));
C.push(item('a covered fact always receives its own note, which is prepended to the prompt.'));
C.push(P('The measured absorbed share is therefore an upper bound for a real retriever with the same coverage. Appendix A.3 gives all training details: deployment, the three mechanisms, learning rates, epochs, batch size, the LoRA configuration, and the edited layer.'));
C.push(P('The source code, the Wikidata dataset with the cached raw query results, the configuration (all hyperparameters are defined in one file and recorded in each result file), the 40 per-run result files, and the scripts that produce every table and figure are now in a public GitHub repository, archived on Zenodo. The Data Availability Statement gives both links.'));
C.push(label('Changes'));
C.push(item('**Appendix A.2, A.3, and A.5** (new): retrieval implementation, protocol and hyperparameters, software and hardware.'));
C.push(item('**Data Availability Statement**: links to the public repository and its archived version.'));

// ---------------------------------------------------------------- Comment 7
C.push(H('Comment 7'));
C.push(comment('Section 8.4 states that a fixed prompt was used in the experimental evaluation and that information retrieved through RAG was included in the prompt. However, the full prompt texts, templates, and examples are not provided.'));
C.push(label('Response'));
C.push(P('We agree. Appendix A.2 and Table A2 now give every prompt template for both worlds, the exact format of the retrieved note, and a complete example. A fact is queried with its template, for example "The chief executive of {e} is", and each of its eight candidate values is appended after one space; the answer is the candidate with the highest summed token log-probability. With retrieval, a note in the form "Note: <prompt> <value>." is prepended on its own line. The full example in the appendix is:'));
C.push(quote('Note: The chief executive of Varolin Labs is Teshu Marvane.'));
C.push(quote('The chief executive of Varolin Labs is'));
C.push(P('This line is followed by each candidate. No other instruction, system prompt, or few-shot example is used, and the same prompts are used for training. The templates are also in the repository (prompts.py).'));
C.push(label('Changes'));
C.push(item('**Appendix A.2 and Table A2** (new): all prompt templates, the note format, and an example.'));

// ---------------------------------------------------------------- Comment 8
C.push(H('Comment 8'));
C.push(comment('The abstract does not adequately describe the experiments or their results. It should state the LLM used, the dataset characteristics, the evaluation metrics, and the main quantitative results.'));
C.push(label('Response'));
C.push(P('We agree, and we have rewritten the abstract within the 200-word limit. It now states the models used, the two datasets, the evaluation metric, and the main quantitative results, as follows.'));
C.push(quote('We measure the model’s inputs on four pretrained LLMs (Pythia-70M, -160M, -410M; Qwen2.5-0.5B) over five seeds, using a synthetic world of 600 facts and 870 real facts with 670 recorded changes from Wikidata (2020–2024), scored by error on drifting and unchanging facts. Staleness grows nearly linearly; RAG covering 60% of facts absorbs 56–58% of synthetic drift but 11–59% of real drift, depending on the model; low-rank adaptation matches full fine-tuning for some models at about half the cost, whereas a localized edit increases error. In closed loop with these measurements, the optimal policy costs 32–52% less than full fine-tuning alone where adaptation works, and 2–1240% less than fixed calendars.'));
C.push(label('Changes'));
C.push(item('**Abstract**: rewritten.'));

// ---------------------------------------------------------------- Comment 9
C.push(H('Comment 9'));
C.push(comment('The title of the manuscript is too long and complex. It should be shortened so that it reflects the contributions the study actually validates.'));
C.push(label('Response'));
C.push(P('We agree. The title has been shortened from 19 words to 9:'));
C.push(quote('A Stochastic Maintenance-Scheduling Framework for Deployed Large Language Models'));
C.push(P('The new title names what the paper contributes and validates: a maintenance-scheduling framework, which the case study instantiates and the closed-loop evaluation tests. The original title also promised a framework for "alignment preservation". The paper models alignment only as one cost component and does not validate it, so that term has been removed.'));
C.push(label('Changes'));
C.push(item('**Title**: shortened.'));

C.push(P('We thank the reviewer again. The comments led us to rebuild and extend the experimental evaluation, which now rests on real data, four models, and five seeds, and is fully reproducible. The extended evidence corrected two findings of the original submission, and we believe the paper is much stronger as a result.', { spacing: { before: 240, after: 140 } }));
C.push(P('Sincerely,', { alignment: AlignmentType.LEFT, spacing: { after: 240 } }));
C.push(P('Ook Lee (corresponding author) and Hannah Park', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));
C.push(P('Department of Information Systems, Hanyang University, Seoul 04763, Republic of Korea', { alignment: AlignmentType.LEFT, spacing: { after: 0 } }));

const doc = new Document({
  creator: 'Ook Lee and Hannah Park',
  title: 'Response to Reviewer 3',
  styles: { default: { document: { run: { font: FONT, size: 22 } } } },
  numbering: { config: [{ reference: 'bullets', levels: [{ level: 0, format: 'bullet', text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 567, hanging: 284 } } } }] }] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1304, bottom: 1304, left: 1304, right: 1304 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18 })] })] }) },
    children: C,
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2], b); console.log('ok'); });
