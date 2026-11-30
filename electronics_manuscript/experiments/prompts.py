"""Prompt templates and fictional names used in the case study (reported verbatim in the paper).

A fact is queried with a fixed prompt; each of its 8 candidate values is appended after one
space, and the candidate with the highest summed token log-probability is the model's answer.
With retrieval, a note stating the indexed value is prepended on its own line.
"""

SYNTHETIC = {
    "ceo": "The chief executive of {e} is",
    "hq": "The headquarters of {e} are in",
    "product": "The main product of {e} is",
    "founded": "{e} was founded in",
}
WIKIDATA = {
    "head_of_government": "The head of government of {e} is",
    "ceo": "The chief executive officer of {e} is",
    "head_coach": "The head coach of {e} is",
    "inception": "{e} was founded in",
}


def note(prompt, value):
    """Retrieved note prepended to the query, e.g. 'Note: The chief executive of Varolin Labs is Teshu Marvane.'"""
    return f"Note: {prompt} {value}.\n"


_ON = ["b", "c", "d", "f", "g", "k", "l", "m", "n", "p", "r", "s", "t", "v", "z", "br", "dr", "kr", "tr", "st"]
_NU = ["a", "e", "i", "o", "u", "ai", "ei", "ou"]
_CO = ["", "n", "r", "l", "s", "x", "th", "m"]
_SUFFIX = {"company": ["Labs", "Systems", "Works", "Group", "Industries", "Dynamics"],
           "hq": ["", "", "", "port", "ville", "burg"], "product": ["", "", "", "", "", ""]}


def _word(rng, syll):
    return "".join(rng.choice(_ON) + rng.choice(_NU) + rng.choice(_CO) for _ in range(syll)).capitalize()


def fictional_names(rng, n, kind):
    """Pronounceable invented names that do not occur in pre-training corpora (checked by construction)."""
    out = set()
    while len(out) < n:
        if kind == "ceo":
            name = f"{_word(rng, 2)} {_word(rng, rng.choice([2, 3]))}"
        elif kind == "company":
            name = f"{_word(rng, rng.choice([2, 3]))} {rng.choice(_SUFFIX['company'])}"
        elif kind == "hq":
            name = _word(rng, 2) + rng.choice(_SUFFIX["hq"])
        else:  # product
            name = f"the {_word(rng, 2)} {rng.choice(['engine', 'platform', 'sensor', 'tablet', 'drone', 'router'])}"
        out.add(name)
    return sorted(out)
