"""Step 1-2: load Epoch benchmark data, map benchmarks to capability dimensions,
and fit a dimension-restricted two-parameter latent capability model on logits.

y[m,b] = a_b * theta[m, d(b)] + c_b + e,   y = logit of baseline/ceiling-normalised score.

Outputs data/scores_long.csv and data/latent_capability.csv.
"""
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data"

DIMS = ["coding", "math", "knowledge", "agentic", "visual"]
DIM_OF = {
    # coding / AI R&D-like software work
    "Aider polyglot": "coding", "Cybench": "coding", "GSO-Bench": "coding", "Terminal Bench": "coding",
    "WeirdML": "coding", "WeirdML v3": "coding", "PostTrainBench": "coding", "METR Time Horizons": "coding",
    "FrontierCode": "coding", "FrontierSWE": "coding", "MirrorCode": "coding", "ExploitBench": "coding",
    "SWE-Bench verified": "coding",
    # mathematics
    "GSM8K": "math", "MATH level 5": "math", "OTIS Mock AIME 2024-2025": "math",
    "FrontierMath-2025-02-28-Private": "math", "FrontierMath-Tier-4-2025-07-01-Private": "math",
    "FrontierMath-Tiers-1-3-v2-Private": "math", "FrontierMath-Tier-4-v2-Private": "math",
    "ProofBench": "math", "Surface Evolver Bench": "math",
    # knowledge, language and scientific reasoning
    "GPQA diamond": "knowledge", "MMLU": "knowledge", "SimpleQA Verified": "knowledge", "TriviaQA": "knowledge",
    "ARC AI2": "knowledge", "OpenBookQA": "knowledge", "BBH": "knowledge", "ANLI": "knowledge",
    "HellaSwag": "knowledge", "Winogrande": "knowledge", "PIQA": "knowledge", "LAMBADA": "knowledge",
    "SuperGLUE": "knowledge", "SimpleBench": "knowledge", "Fiction.LiveBench": "knowledge",
    "CL-bench": "knowledge", "CL-bench Life": "knowledge", "DTBench": "knowledge",
    # agentic / long-horizon computer and economic tasks
    "OSWorld": "agentic", "OSWorld 2.0": "agentic", "The Agent Company": "agentic", "APEX-Agents": "agentic",
    "Remote Labor Index": "agentic", "GDPval": "agentic", "DeepResearch Bench": "agentic", "Balrog": "agentic",
    "SpireClimb": "agentic", "Mystery Game Puzzles": "agentic",
    # visual, spatial and physical reasoning
    "VPCT": "visual", "GeoBench": "visual", "CadEval": "visual", "Furniture Assembly": "visual",
    "ARC-AGI": "visual", "ARC-AGI-2": "visual",
}
EXTRA = {"SWE-Bench verified": ("swe_bench_verified.csv", "Best score (across scorers)")}
CLIP = 0.01


def load_long() -> pd.DataFrame:
    meta = pd.read_csv(RAW / "benchmark_metadata.csv")
    rows = []
    for _, r in meta.iterrows():
        name = r["benchmark"]
        if name not in DIM_OF:
            continue
        src, col = (r["source_file"], r["score_column"])
        if name in EXTRA:
            src, col = EXTRA[name]
        if not isinstance(src, str) or not (RAW / src).exists():
            continue
        d = pd.read_csv(RAW / src)
        if col not in d.columns:
            continue
        s = pd.to_numeric(d[col], errors="coerce") * float(r["scale"])
        if s.max(skipna=True) > 1.5:  # percent stored with scale 1
            s = s / 100.0
        base, ceil = float(r["random_baseline"]), float(r["score_ceiling"])
        p = ((s - base) / (ceil - base)).clip(CLIP, 1 - CLIP)
        out = pd.DataFrame({
            "model": d["Model version"].astype(str).str.strip(),
            "org": d.get("Organization", pd.Series(index=d.index, dtype=str)),
            "release": pd.to_datetime(d.get("Release date"), errors="coerce"),
            "benchmark": name, "dim": DIM_OF[name], "p": p,
        })
        rows.append(out)
    df = pd.concat(rows, ignore_index=True)
    df = df[df.model.ne("nan") & df.model.ne("") & df.p.notna() & df.release.notna()]
    # several scaffolds / settings per model: keep the best one, as Epoch does
    df = (df.sort_values("p").groupby(["model", "benchmark"], as_index=False).last())
    df["y"] = np.log(df.p / (1 - df.p))
    return df


def fit_latent(df: pd.DataFrame, iters: int = 300, ridge: float = 0.3, seed: int = 0):
    """Alternating least squares for y = a_b * theta[m,d] + c_b.

    Each dimension's theta is standardised to mean 0 / sd 1 over its models,
    so units are 'standard deviations of the cross-model capability spread'."""
    models = sorted(df.model.unique())
    bms = sorted(df.benchmark.unique())
    mi = {m: i for i, m in enumerate(models)}
    bi = {b: i for i, b in enumerate(bms)}
    di = {d: i for i, d in enumerate(DIMS)}
    M, B, D = len(models), len(bms), len(DIMS)
    m_idx = df.model.map(mi).to_numpy()
    b_idx = df.benchmark.map(bi).to_numpy()
    d_of_b = np.array([di[DIM_OF[b]] for b in bms])
    d_idx = d_of_b[b_idx]
    y = df.y.to_numpy()
    rng = np.random.default_rng(seed)
    theta = rng.normal(0, 0.1, (M, D))
    # warm start: per-model mean logit within dimension
    sums = np.zeros((M, D)); cnt = np.zeros((M, D))
    np.add.at(sums, (m_idx, d_idx), y); np.add.at(cnt, (m_idx, d_idx), 1)
    has = cnt > 0
    theta[has] = sums[has] / cnt[has]
    a = np.ones(B); c = np.zeros(B)
    for _ in range(iters):
        # benchmark parameters
        th = theta[m_idx, d_idx]
        for b in range(B):
            sel = b_idx == b
            X = np.c_[th[sel], np.ones(sel.sum())]
            if sel.sum() >= 3:
                coef = np.linalg.lstsq(X, y[sel], rcond=None)[0]
                a[b] = max(coef[0], 0.05); c[b] = coef[1]
            else:
                a[b] = 1.0; c[b] = np.mean(y[sel] - th[sel])
        # model abilities (ridge towards dimension mean 0)
        num = np.zeros((M, D)); den = np.full((M, D), ridge)
        np.add.at(num, (m_idx, d_idx), a[b_idx] * (y - c[b_idx]))
        np.add.at(den, (m_idx, d_idx), a[b_idx] ** 2)
        theta = num / den
        # standardise each dimension over models that have data there
        for d in range(D):
            h = has[:, d]
            mu, sd = theta[h, d].mean(), theta[h, d].std()
            theta[:, d] = (theta[:, d] - mu) / sd
            selb = d_of_b == d
            c[selb] += a[selb] * mu; a[selb] *= sd
    resid = y - (a[b_idx] * theta[m_idx, d_idx] + c[b_idx])
    info = df.groupby("model").agg(org=("org", "first"), release=("release", "min")).reindex(models)
    lat = pd.DataFrame(theta, index=models, columns=DIMS)
    nobs = pd.DataFrame(cnt, index=models, columns=DIMS).astype(int)
    lat = lat.where(has)
    out = info.join(lat).join(nobs.add_prefix("n_"))
    bpar = pd.DataFrame({"benchmark": bms, "dim": [DIMS[k] for k in d_of_b], "a": a, "c": c,
                         "n": np.bincount(b_idx, minlength=B)})
    return out, bpar, float(np.sqrt(np.mean(resid ** 2))), float(1 - resid.var() / y.var())


if __name__ == "__main__":
    df = load_long()
    df.to_csv(OUT / "scores_long.csv", index=False)
    lat, bpar, rmse, r2 = fit_latent(df)
    lat.to_csv(OUT / "latent_capability.csv", index_label="model")
    bpar.to_csv(OUT / "benchmark_params.csv", index=False)
    print(f"obs={len(df)} models={df.model.nunique()} benchmarks={df.benchmark.nunique()}")
    print(df.groupby("dim").agg(benchmarks=("benchmark", "nunique"), obs=("y", "size"), models=("model", "nunique")))
    print(f"logit RMSE={rmse:.3f}  R2={r2:.3f}")
