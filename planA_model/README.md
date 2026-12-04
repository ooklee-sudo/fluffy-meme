# Plan A: labeling model under free entry

Numerical companion to the "Plan A: Labeling model" draft.

- `binary.py`: closed-form equilibrium (homogeneous consumers, label on/off) with attention congestion.
- `model.py`: general equilibrium with a share `lam` of consumers who value human authorship and label coverage `d`.
- `nested.py`: nested logit extension (Proposition 5).
- `recommender.py`: slate-based recommendation microfoundation (Proposition 6).
- `steering.py`: strategic ranking tilt chosen by the platform (Propositions 7 and 8).
- `checks.py`: verifies Propositions 1, 2, 4(a), identity (5), the small-cost threshold gamma* = pi/(e^pi - 1), and the heterogeneity robustness checks.

```
pip install numpy scipy
python checks.py
```

## calibration.py (Section 5.8)

Calibrates the model with public market data: Suno prices (about $0.02 per generated song, about
$0.50 per releasable song under the 20-download cap), the Spotify payout of $0.003–0.005 per stream and its
1,000-stream threshold, Luminate 2025 totals, and the disclosure effect from Ghose et al. (2025), which gives π ≈ 0.38.
It prints break-even streams, the implied model F, naive bounds on γ from catalog and stream growth,
γ*, e^π, q* for k = 1, 5, 20, and the convergence of the label's welfare effect as F falls to market values.
Sources: suno.com/pricing; Luminate 2025 Year-End Music Report; Spotify for Artists (Nov 2023).

## structural.py (main text Sections 3.7 and 4.10)

Structural calibration with estimates from prior studies. It fits lognormal appeal distributions to the
shares of AI and human Spotify tracks reaching 1k, 100k and 10M plays (Wu et al. 2026b), checks the free-entry
condition against mean AI royalties, and maps freelance-market estimates (Hui et al. 2024; Demirci et al. 2025)
into κ = (σ − ε)/(σ − 1) from Proposition 7.
