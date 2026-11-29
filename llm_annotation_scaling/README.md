# When is a small LLM good enough for annotation?

Zero-shot annotation by nine open and closed LLMs (3B to 70B parameters, three model families, plus a
large reference model) on eight tasks with public human labels: tweet sentiment, emotion, offensive
language, irony, hate speech and stance on abortion (TweetEval), claim verification against an abstract
(SciFact) and against a fact-check article (PUBHEALTH). 200 items per task, balanced across labels;
temperature 0, one prompt per task, invalid replies scored as wrong.

```bash
pip install openai pandas pyarrow numpy matplotlib
python run.py --n 200          # OpenRouter; ~14,400 calls, ~12 min, a few dollars
python analyze.py              # results/summary.txt, summary.csv, fig_scaling.png
python run.py --variants minimal paraphrase fewshot --tasks sentiment emotion offensive irony hate stance_abortion scifact pubhealth
python run.py --tasks hh_hate hh_emotion hh_irony
python analyze_robustness.py   # results/robustness.txt, robustness.csv, fig_robustness.png
python human_baseline.py       # results/human_baseline.txt, human_baseline.csv
# a local model on an 8 GB GPU (Ollama):
LLM_BASE_URL=http://localhost:11434/v1 python run.py --models local8b=llama3.1:8b
```

## First results (macro-F1 against human labels)

See `results/summary.txt` and `results/fig_scaling.png`.

* **Size helps a lot on two tasks only.** Irony (3–4B: 0.33–0.36; 70B: 0.79; reference 0.86) and claim
  verification against an abstract (SciFact; 3–4B: 0.41–0.44; 27–70B: 0.82–0.83).
* **On five tasks an 8–12B model is already within 0.05 of the reference**: sentiment, emotion, offensive
  language, hate speech, stance; PUBHEALTH too. These tasks plateau well below 1.0 for every model
  (hate ~0.65, offensive ~0.75, PUBHEALTH ~0.5), which points to ambiguity in the construct or labels
  rather than to model capacity.
* **3–4B models fall short on most tasks** and produce more invalid replies (Gemma 3 4B: 7.4%).
* **Bigger within a family is not always better**: Gemma 3 12B ≈ 27B and Qwen3 14B ≈ 32B on most tasks.

Each cell has 200 items, so differences below about 0.06–0.08 macro-F1 are within the 95% bootstrap
interval. One prompt and zero-shot only; the reference model is a single closed model.

## Prompt robustness (four prompt variants)

`definition` (main), `minimal` (labels only), `paraphrase` (reworded definition, labels in reverse order)
and `fewshot` (definition plus one training example per label). See `results/robustness.txt` and
`results/fig_robustness.png`.

* Median range of macro-F1 across variants: 0.09. Small models are the most prompt-sensitive
  (mean range 0.17 for 3–8B models vs 0.07–0.09 for 12B and up); Llama 3.2 3B loses 0.10 without a
  definition, and Llama 3.1 8B moves from 0.55 to 0.76 on irony with the paraphrased prompt.
* Stance varies most (0.19–0.39) because the minimal prompt does not name the target (abortion); this
  is a property of that condition, not of the models.
* Robustly small-model safe (within 0.05 of the reference under all four variants): 12B and larger
  models on sentiment, emotion, offensive language and PUBHEALTH. Llama 3.1 8B holds under all four only
  for offensive language and PUBHEALTH. No model below the reference is safe on irony under any variant.
* Few-shot examples help the smallest models most (Gemma 3 4B mean 0.50 to 0.57).

## Human-human baseline (annotator-level datasets)

One annotator held out at random, scored against the majority of the other annotators; models scored
against the same majority (200 hold-out draws). See `results/human_baseline.txt`.

| Task (dataset) | Human alpha | One human vs others | Best models |
| --- | --- | --- | --- |
| Emotion (GoEmotions) | 0.40 | 0.58 | 12B+ reach 0.59–0.63, at or above a single human |
| Irony (EPIC) | 0.27 | 0.75 | Qwen3 32B 0.75, Llama 70B 0.71; 3–4B models 0.32–0.38 |
| Hate (Measuring Hate Speech) | 0.63 | 0.91 | 0.74–0.82, below a single human |

Where humans disagree a lot (emotion), mid-size models already agree with the human majority as well as
another human does, so the ceiling is the construct. Where humans agree (hate in this dataset), all
models fall short of a single human. Items were sampled by the full-panel majority, which includes the
held-out annotator, so the human figure is somewhat optimistic; models and humans are scored on the same
references.

## Local 8 GB GPU (Ollama, 4-bit, one request at a time)

Measured by the author on a Windows laptop with an NVIDIA GeForce RTX 5070 Laptop GPU (8,151 MiB) (`local_bench.py`, 50 items per task, main prompt).

| | Llama 3.1 8B (`llama3.1:8b`) | Gemma 3 12B (`gemma3:12b`) |
| --- | --- | --- |
| Median seconds per item | 0.08 | 0.51 |
| Items per hour | ~32,600 | ~5,800 |
| Agreement with the same model via API | 74–98% | 86–98% |

| Task (macro-F1, 50 items) | Llama 3.1 8B | Gemma 3 12B |
| --- | --- | --- |
| sentiment | 0.74 | 0.70 |
| emotion | 0.78 | 0.83 |
| offensive | 0.65 | 0.64 |
| irony | 0.64 | 0.58 |
| hate | 0.74 | 0.68 |
| stance_abortion | 0.75 | 0.70 |
| scifact | 0.44 | 0.74 |
| pubhealth | 0.42 | 0.50 |

* Llama 3.1 8B is about six times faster; Gemma 3 12B (about 8 GB at 4-bit) probably spills partly to the
  CPU on an 8 GB card.
* On short-text classification the two are comparable; on tasks that require reading a document
  (SciFact, PUBHEALTH) the 8B model falls well behind, and its labels also differ more from the
  full-precision API version of the same model (74–82% agreement), so quantization matters more for
  long inputs.
* Cost is not the argument for local annotation (the same models cost a few cents per thousand items
  through an API). Privacy, fixed weights (one model used here, Qwen2.5 7B, was withdrawn from the API
  during the study) and adequate throughput are.
* With 50 items per task, differences below about 0.1 macro-F1 are within sampling error.
