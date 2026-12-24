"""End-to-end recovery of known shares from synthetic XML."""
import argparse

import numpy as np
import pandas as pd
import pytest

import analyze
import coverage
import estimate as E


@pytest.fixture(scope="module", params=[(1, 0.10), (2, 0.0)], ids=["drafting", "none"])
def sim(request, tmp_path_factory):
    seed, peak = request.param
    D, lab = coverage.world(seed, peak, 0.0, 400, str(tmp_path_factory.mktemp("w")))
    return peak, D, lab, E.Scores(D)


def test_share_and_placebo(sim):
    peak, D, lab, S = sim
    post = (D.d.main & D.d.post).to_numpy()
    assert S.mean(post) == pytest.approx((lab[post] == "D").mean(), abs=0.02)
    q = analyze.quantities(S)
    assert abs(q["main", "placebo: filed before, published after", "share"]) < 0.02
    assert abs(q["type", "continuation", "share, published after release"]) < 0.025


def test_break(sim):
    peak, D, lab, S = sim
    r = E.sup_test(S, reps=499)
    assert (r["p"] < 0.01) if peak else (r["p"] > 0.01)


def test_topic_filter_drops_section_words(sim):
    _, D, _, _ = sim
    assert D.n_topic > 0 and len(D.vocab) > 300


def test_scaling_is_exact_by_construction(sim):
    _, D, _, S = sim
    assert np.average(S.y[D.base], weights=S.wd[D.base]) == pytest.approx(0, abs=1e-9)
    assert np.average(S.y0[D.ref]) == pytest.approx(0, abs=1e-9)
    assert S.rho("polish_light") < S.rho("polish_medium") < S.rho("polish_heavy") < 1


def test_no_document_is_scored_by_its_own_words(sim):
    """Doubling one baseline week's weight must not move that week's human scores."""
    _, D, _, S = sim
    in0 = D.base & (D.dw == 0)
    w = np.where(in0, 2.0, 1.0)
    a, _ = S._human(D, np.ones(len(D.d)))
    b, _ = S._human(D, w)
    assert np.allclose(a[in0], b[in0]) and not np.allclose(a[~in0], b[~in0])


def test_calendar_cutoff():
    assert E.add_months("2026-10-08", -18) == "2025-04-08"
