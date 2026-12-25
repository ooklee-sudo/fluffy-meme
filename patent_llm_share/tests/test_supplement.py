import json

import pandas as pd

import supplement


def test_splice_replaces_the_stated_share(tmp_path):
    p = tmp_path / "s.jsonl"
    p.write_text(json.dumps(dict(source="1", passage="Human one. Human two. Human three.")))
    draft = " ".join(f"Machine {w}." for w in "ab cd ef gh ij kl mn op".split())
    r = pd.DataFrame([dict(source="1", model="m", mode="drafting", era="2024", output=draft, finish="stop")])
    out = supplement.splice(r, p, ["2024"]).set_index("mode").output
    assert [out[f"splice{f}"].count("Human") for f in (25, 50, 75)] == [2, 4, 6]
    assert out["drafting"] == draft
