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
