import numpy as np
import pandas as pd
import pytest
import torch

import analyze
import data
import extension
import quantize
import recalibrate
import run


def test_rtn_error_bound_and_monotone():
    w = torch.randn(8, 300)
    err = [(quantize.rtn(w, b) - w).abs().max().item() for b in (8, 4, 3, 2)]
    assert err == sorted(err)
    step = (w.amax() - w.amin()).item() / 15
    assert err[1] <= step
    assert all(len(row.unique()) <= 8 for row in quantize.rtn(w[:, :128], 3))


def test_bad_condition():
    with pytest.raises(ValueError):
        quantize.parse_condition("rtn9")


def test_batches_cover_all_and_fit():
    lengths = [5, 100, 7, 50, 50, 3]
    b = run.make_batches(lengths, 120, 3)
    assert sorted(i for x in b for i in x) == list(range(6))
    assert all(max(lengths[i] for i in x) * len(x) <= 120 for x in b)


def test_sampling_drops_mismatched_answers():
    en = pd.DataFrame(dict(sample_id=list("abcd"), answer=list("ABCD")))
    ko = pd.DataFrame(dict(sample_id=list("dcba"), answer=list("DCAA")))
    s = data.sample_parallel({"en": en, "ko": ko}, 3, 0)
    assert list(s["en"].sample_id) == list(s["ko"].sample_id)
    assert set(s["en"].sample_id) == set("acd")


def test_metrics_known_values():
    conf = np.array([.9, .9, .6, .6])
    ok = np.array([True, True, False, True])
    assert analyze.ece(conf, ok, 2) == pytest.approx(.1)
    assert analyze.auroc(conf, ok) == pytest.approx((1 + 1 + .5) / 3)
    assert analyze.holm(np.array([.01, .04, .03])) == pytest.approx([.03, .06, .06])


def fake(rng, n, acc, conf):
    """Answers 'A' always keyed; predictions right with prob acc at mean confidence conf."""
    ok = rng.random(n) < acc
    c = np.clip(conf + rng.normal(0, .05, n), .3, .99)
    p = np.repeat(((1 - c) / 3)[:, None], 4, 1)
    p[np.arange(n), np.where(ok, 0, 1)] = c
    return pd.DataFrame(p, columns=analyze.P).assign(
        sample_id=[f"q{i:05d}" for i in range(n)], answer="A", option_mass=1.)


@pytest.mark.parametrize("shift", [0.0, 0.15])
def test_recovers_injected_effect(tmp_path, shift):
    rng = np.random.default_rng(1)
    for cond in ("bf16", "nf4"):
        for lang in ("en", "ko"):
            extra = shift if (cond, lang) == ("nf4", "ko") else 0
            fake(rng, 4000, .6, .6 + extra).to_csv(tmp_path / f"o__m@{cond}@{lang}.csv", index=False)
    (row,) = analyze.contrasts("o/m", analyze.load(tmp_path)["o/m"], 50)
    assert row["gap_lo"] < shift < row["gap_hi"]
    assert row["did_from_confidence"] == pytest.approx(shift, abs=.01)
    assert row["did_from_confidence"] + row["did_from_accuracy"] == pytest.approx(row["gap_did"])


def test_float32_head_and_padding_invariance():
    from transformers import LlamaConfig, LlamaForCausalLM
    torch.manual_seed(0)
    m = LlamaForCausalLM(LlamaConfig(vocab_size=64, hidden_size=32, intermediate_size=64, num_hidden_layers=2,
                                     num_attention_heads=4, tie_word_embeddings=True)).eval()
    x = torch.randint(1, 64, (1, 9))
    before = m(x).logits[:, -1]
    quantize.float32_head(m.to(torch.bfloat16))
    assert m.get_input_embeddings().weight.dtype == torch.bfloat16
    assert m(x).logits.dtype == torch.float32
    assert torch.allclose(m(x).logits[:, -1], before, atol=.05)

    class Tok:  # one id per character; the option follows "Answer:" as one token
        def __call__(self, s, add_special_tokens=True):
            ids = [ord(c) % 60 + 1 for c in s.replace(" ", "")]
            return type("E", (), {"input_ids": ids})
    items = pd.DataFrame(dict(sample_id=["a", "b"], subject="s", answer="A", prompt=["Answer:", "longer text Answer:"]))
    m = m.float()
    one = run.score(m, Tok(), items, "en", 1000, 1)
    two = run.score(m, Tok(), items, "en", 1000, 2)
    assert np.allclose(one[analyze.P], two[analyze.P], atol=1e-5)


def test_exclusion_leaves_no_overlap():
    t = pd.DataFrame(dict(sample_id=[f"q{i}" for i in range(50)], answer="A"))
    tables = {"en": t, "ko": t}
    pilot = data.sample_parallel(tables, 10, 0)["en"].sample_id
    rest = data.sample_parallel(tables, None, 0, pilot)
    assert len(rest["ko"]) == 40 and not set(rest["ko"].sample_id) & set(pilot)
    assert list(rest["ko"].sample_id) == list(rest["en"].sample_id)


def synthetic(rng, n, sharpness):
    """True probabilities softmax(z); the model reports them over-sharpened."""
    z = rng.normal(0, 1, (n, 4))
    y = (rng.random((n, 1)) > recalibrate.softmax(z).cumsum(1)).sum(1).clip(max=3)
    return z * sharpness, y


def test_temperature_recovered():
    z, y = synthetic(np.random.default_rng(0), 40000, 2.5)
    beta = recalibrate.fit_beta(z, y)
    assert 1 / beta == pytest.approx(2.5, rel=.05)
    assert abs(recalibrate.gap(z, y, beta)) < .01 < recalibrate.gap(z, y, 1)


@pytest.mark.parametrize("extra", [1.0, 1.6])
def test_transfer_contrast(extra):
    rng = np.random.default_rng(2)
    a = {}
    for lang in ("en", "ko"):
        z, y = synthetic(rng, 6000, 2)
        a["bf16", lang] = z, y
        a["nf4", lang] = z * (extra if lang == "ko" else 1), y
    row = recalibrate.transfer_contrast("m", a, "nf4", np.arange(3000), np.arange(3000, 6000), 40, rng)
    if extra == 1:
        assert abs(row["gap_did"]) < 1e-9
    else:
        assert row["gap_lo"] > .02 and abs(row["en_change"]) < 1e-9


def test_partial_drops_torn_line(tmp_path):
    f = tmp_path / "x.partial"
    f.write_text('{"3": [0.1, 7]}\n{"5": [0.')
    assert run.read_partial(f) == {3: [0.1, 7]}
    assert f.read_text() == '{"3": [0.1, 7]}\n'
    assert run.read_partial(tmp_path / "none") == {}


def test_soft_labels_recover_quantized_temperature():
    rng = np.random.default_rng(4)
    z, y = synthetic(rng, 20000, 2.0)
    zq = z * 1.5  # quantization only sharpens: the right temperature is 2 * 1.5
    b = extension.betas(z, zq, y)
    assert 1 / b["soft"] == pytest.approx(3.0, rel=.05) and 1 / b["labels"] == pytest.approx(3.0, rel=.05)
    assert 1 / b["transfer"] == pytest.approx(2.0, rel=.05)


@pytest.mark.parametrize("sharpen", [1.0, 1.5])
def test_primary_endpoint(sharpen):
    rng = np.random.default_rng(5)
    a = {}
    for m in "ab":
        z, y = synthetic(rng, 3000, 2.0)
        a[m] = {("bf16", "en"): (z, y), ("nf4", "en"): (z * sharpen, y)}
    r = extension.primary(extension.cells(a), np.arange(1500), np.arange(1500, 3000), 50)
    assert r["success"] == (sharpen > 1)
