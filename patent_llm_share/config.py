"""Settings shared by all steps. Every analysis choice that a reader may question is here."""

WEEKS = [  # publication dates of the weekly files
    "2021-04-08", "2021-10-07", "2022-01-13", "2022-03-31", "2022-06-09", "2022-10-06",
    "2023-04-06", "2023-10-05", "2024-04-04", "2024-10-03", "2025-04-03", "2025-10-02",
    "2026-01-08", "2026-04-09", "2026-10-08",
]
CHATGPT = "2022-11-30"

# Text. Every scored passage, human or machine, is cut to exactly TOKENS words,
# because the probability that a word occurs at all depends on passage length.
SOURCE_WORDS = 1100
TOKENS = 600           # some models stop well short of the requested length
MIN_CHARS = 3000

# Model
VOCAB = 6000
MIN_MACHINE_DOCS = 15
# Words whose pre-ChatGPT frequency in some CPC section exceeds TOPIC_RATIO times the pooled
# frequency are treated as topic words and dropped. Without this, topics that drift after the
# baseline weeks look like machine text and produce a false break (see README, "Checks").
TOPIC_RATIO = 1.5
SMOOTH = 0.5
MIN_STRATUM = 150      # baseline documents needed for a stratum's own human model
MIN_FLOOR = 100        # baseline documents needed for a cell's own human floor
SOURCE_FOLDS = 5
LARGE_ORG = 10         # applications in the same weekly file

# Smallest increase in slope, in share per year, that counts as a break. In samples this large a
# test against exactly zero also rejects drift of a few hundredths of a percent.
MIN_SLOPE = 0.0025

# Application types that carry a newly written U.S. specification.
ORIGINAL = ("no_priority", "provisional", "foreign_priority")

DRAFT_MODES = ("expansion", "drafting")
POLISH_MODES = ("polish_light", "polish_medium", "polish_heavy")

# Generators by the period in which practitioners could have used them. `base_url`
# points to any OpenAI-compatible server (e.g. vLLM) for models no longer hosted.
OPENROUTER = "https://openrouter.ai/api/v1"
LOCAL = "http://localhost:8000/v1"
# `extra` limits reasoning in models that otherwise spend the whole token budget on it.
GENERATORS = {
    "mistralai/Mistral-7B-Instruct-v0.1": {"era": "2023", "base_url": LOCAL},
    "meta-llama/Llama-2-13b-chat-hf": {"era": "2023", "base_url": LOCAL},
    "openai/gpt-4o-2024-05-13": {"era": "2024"},          # leaves OpenRouter 2027-01-13
    "openai/gpt-4o-mini-2024-07-18": {"era": "2024"},
    "meta-llama/llama-3.1-70b-instruct": {"era": "2024"},
    "qwen/qwen-2.5-72b-instruct": {"era": "2024"},
    "openai/gpt-4.1-mini": {"era": "2025"},               # leaves OpenRouter 2027-01-14
    "openai/gpt-4.1": {"era": "2025"},
    "deepseek/deepseek-chat-v3-0324": {"era": "2025"},
    "meta-llama/llama-4-maverick": {"era": "2025"},
    "qwen/qwen3.8-flash": {"era": "2026", "extra": {"reasoning": {"enabled": False}}},
    "deepseek/deepseek-v4.1-flash-1017": {"era": "2026", "extra": {"reasoning": {"enabled": False}}},
    "google/gemini-3.8-flash": {"era": "2026", "extra": {"reasoning": {"effort": "low"}}},
}
# The main machine model uses only generators that existed when the studied texts were written.
# Later ones enter as robustness checks: some write so much like patent attorneys that including
# them lowers the average response of the detector and so raises the estimated share.
MAIN_ERAS = ("2023", "2024", "2025")
HELPER = "openai/gpt-4o-mini-2024-07-18"   # writes the summaries and the invention disclosures
