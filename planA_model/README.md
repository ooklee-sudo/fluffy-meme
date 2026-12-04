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
