# Plan A: labeling model under free entry

Numerical companion to the "Plan A: Labeling model" draft.

- `binary.py`: closed-form equilibrium (homogeneous consumers, label on/off) with attention congestion.
- `model.py`: general equilibrium with a share `lam` of consumers who value human authorship and label coverage `d`.
- `checks.py`: verifies Propositions 1, 2, 4(a), identity (5), the small-cost threshold gamma* = pi/(e^pi - 1), and the heterogeneity robustness checks.

```
pip install numpy scipy
python checks.py
```
