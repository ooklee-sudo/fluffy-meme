"""Step 11b: Study 2 -- capability profiles and agentic deployment on an AI platform.

Builds a model-level cross-section from OpenRouter's public statistics (platform_fetch.py) and
matches it to the latent capability estimates of Section 4 (data/latent_capability.csv).

Outcomes (last ~30 days):
  log_tokens      log total tokens served (adoption)
  tool_rate       tool calls per request (agentic use intensity)
  agent_share     share of the top-5 applications' tokens that come from agentic applications
                  (CLI, personal and cloud agents, IDE extensions, programming apps)

Regressors: latent coding, agentic and knowledge capability (Epoch base model, best reasoning
setting), log blended price, open weights, months since listing, log context length, developer
dummies. Heteroskedasticity-robust (HC1) standard errors.

Outputs data/platform_models.csv and data/platform_estimates.json.
"""
import json
import re
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "openrouter"
DATA = ROOT / "data"
AGENT_CATS = {"cli-agent", "personal-agent", "cloud-agent", "ide-extension", "programming-app", "coding-agent"}
DIMS = ["coding", "math", "knowledge", "agentic", "visual"]
NOW = pd.Timestamp("2026-12-05")


def norm(s):
    s = s.lower().split("/")[-1]
    s = re.sub(r"[:].*$", "", s)                    # :free, :beta variants
    s = re.sub(r"-(\d{8}|\d{4})$", "", s)           # trailing date stamps
    s = s.replace("preview", "")
    return re.sub(r"[^a-z0-9]", "", s)


def epoch_base():
    d = pd.read_csv(DATA / "latent_capability.csv", parse_dates=["release"])
    d["base"] = d.model.str.replace(r"_[a-z]+$", "", regex=True)
    d["base"] = d.base.str.replace(r"-(together|fallback|oss)$", "", regex=True)
    d["key"] = d.base.map(norm)
    agg = d.groupby("key").agg({**{k: "max" for k in DIMS},
                                **{f"n_{k}": "sum" for k in DIMS},
                                "org": "first", "release": "min", "base": "first"})
    return agg


def platform_table():
    cat = json.loads((RAW / "models.json").read_text())["data"]
    rows = []
    for m in cat:
        s = m.get("canonical_slug")
        if not s or m["id"].endswith(":free") or m["id"].startswith("~"):
            continue
        fn = s.replace("/", "__") + ".json"
        fa, fp = RAW / "activity" / fn, RAW / "apps" / fn
        if not fa.exists() or not fp.exists():
            continue
        act = json.loads(fa.read_text())["data"]["analytics"]
        apps = json.loads(fp.read_text())["data"]["top_apps"]
        if not act:
            continue
        a = pd.DataFrame(act)
        req = a["count"].sum()
        tok = (a.total_prompt_tokens + a.total_completion_tokens).sum()
        tools = a.total_tool_calls.sum()
        app_tok = np.array([float(x["total_tokens"]) for x in apps]) if apps else np.array([])
        is_agent = np.array([bool(set(x["app"].get("categories") or []) & AGENT_CATS) for x in apps])
        pr = m.get("pricing") or {}
        try:
            price = 0.75 * float(pr.get("prompt", 0)) + 0.25 * float(pr.get("completion", 0))
        except (TypeError, ValueError):
            price = np.nan
        rows.append({"slug": s, "id": m["id"], "name": m["name"], "author": s.split("/")[0],
                     "key": norm(m["id"]), "requests": req, "tokens": tok, "tool_calls": tools,
                     "days": len(a), "agent_share": app_tok[is_agent].sum() / app_tok.sum() if app_tok.sum() > 0 else np.nan,
                     "n_apps": len(apps), "price_per_m": price * 1e6,
                     "open_weights": bool(m.get("is_open_weight")) if m.get("is_open_weight") is not None else bool(m.get("hugging_face_id")),
                     "listed": pd.Timestamp(m["created"], unit="s"),
                     "context": m.get("context_length") or np.nan})
    df = pd.DataFrame(rows).drop_duplicates("slug")
    # several listings can map to one capability record (dated and undated aliases): pool them
    df["w"] = df.tokens
    g = df.groupby("key")
    agg = g.agg(slug=("slug", "first"), id=("id", "first"), name=("name", "first"), author=("author", "first"),
                requests=("requests", "sum"), tokens=("tokens", "sum"), tool_calls=("tool_calls", "sum"),
                n_apps=("n_apps", "sum"), price_per_m=("price_per_m", "min"), open_weights=("open_weights", "max"),
                listed=("listed", "min"), context=("context", "max"), n_listings=("slug", "size"))
    agg["agent_share"] = g.apply(lambda x: np.average(x.agent_share.fillna(0), weights=x.w) if x.agent_share.notna().any() else np.nan,
                                 include_groups=False)
    return agg.reset_index()


def ols(y, X, names):
    X = np.column_stack([np.ones(len(y)), X])
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ b
    n, k = X.shape
    XtXi = np.linalg.pinv(X.T @ X)
    V = XtXi @ (X.T * e**2) @ X @ XtXi * n / (n - k)
    se = np.sqrt(np.diag(V))
    r2 = 1 - e.var() / y.var()
    return {nm: {"b": float(b[i + 1]), "se": float(se[i + 1])} for i, nm in enumerate(names)} | {"n": int(n), "r2": float(r2)}


def design(df, caps, fe=True):
    X = df[caps].to_numpy(float)
    names = list(caps)
    ctrl = pd.DataFrame({"log_price": np.log(df.price_per_m.clip(lower=0.01)),
                         "open_weights": df.open_weights.astype(float),
                         "months_listed": (NOW - df.listed).dt.days / 30.4,
                         "log_context": np.log(df.context.fillna(df.context.median()))})
    X = np.column_stack([X, ctrl.to_numpy()]); names += list(ctrl.columns)
    if fe:
        dm = pd.get_dummies(df.author, drop_first=True, dtype=float)
        dm = dm.loc[:, dm.sum() >= 2]
        X = np.column_stack([X, dm.to_numpy()]); names += [f"fe_{c}" for c in dm.columns]
    return X, names


def main():
    ep = epoch_base()
    pf = platform_table()
    df = pf.merge(ep, left_on="key", right_index=True, how="inner")
    df = df[df.requests >= 1000].copy()
    df["log_tokens"] = np.log(df.tokens)
    df["tool_rate"] = df.tool_calls / df.requests
    df["log_tool_rate"] = np.log1p(df.tool_rate)
    df.to_csv(DATA / "platform_models.csv", index=False)
    print("platform models with usage:", len(pf), " matched:", len(df))
    print("coverage:", {k: int(df[k].notna().sum()) for k in DIMS})
    out = {"n_platform": int(len(pf)), "n_matched": int(len(df)),
           "coverage": {k: int(df[k].notna().sum()) for k in DIMS}}
    caps = ["coding", "agentic", "knowledge"]
    sub = df.dropna(subset=caps).copy()
    for c in caps:  # standardise within the estimation sample
        sub[c] = (sub[c] - sub[c].mean()) / sub[c].std()
    sub["coding_x_agentic"] = sub.coding * sub.agentic
    out["corr"] = sub[caps].corr().round(3).to_dict()
    out["n_developers"] = int(sub.author.nunique())
    out["descr"] = {y: {"mean": float(sub[y].mean()), "sd": float(sub[y].std())}
                    for y in ["log_tokens", "tool_rate", "agent_share"]}
    for y in ["log_tokens", "log_tool_rate", "agent_share"]:
        for spec, cc in (("main", caps), ("interaction", caps + ["coding_x_agentic"])):
            X, names = design(sub, cc, True)
            yy = sub[y].to_numpy(float)
            r = ols(yy, X, names)
            # developer-clustered standard errors
            Xc = np.column_stack([np.ones(len(sub)), X])
            bb, *_ = np.linalg.lstsq(Xc, yy, rcond=None); e = yy - Xc @ bb
            Bi = np.linalg.pinv(Xc.T @ Xc)
            idx = [np.where(sub.author.values == a)[0] for a in sub.author.unique()]
            M = sum(np.outer(Xc[g].T @ e[g], Xc[g].T @ e[g]) for g in idx)
            G = len(idx); sec = np.sqrt(np.diag(Bi @ M @ Bi * G / (G - 1)))
            for i, c in enumerate(names):
                if c in r:
                    r[c]["se_cluster"] = float(sec[i + 1])
            out[f"{y}|{spec}"] = {k: v for k, v in r.items() if not k.startswith("fe_")}
            print(f"{y:14s} {spec:11s} n={r['n']} r2={r['r2']:.2f} " +
                  " ".join(f"{c}={r[c]['b']:.3f}({r[c]['se']:.3f})" for c in cc))
    # robustness: subsamples (main specification with developer dummies)
    rob = {}
    for lab, mask in (("two_results_per_dim", (df.n_coding >= 2) & (df.n_agentic >= 2)),
                      ("listed_last_12m", df.listed >= NOW - pd.DateOffset(months=12))):
        s2 = df[mask].dropna(subset=caps).copy()
        for c in caps:
            s2[c] = (s2[c] - s2[c].mean()) / s2[c].std()
        s2["coding_x_agentic"] = s2.coding * s2.agentic
        for y in ["log_tokens", "log_tool_rate", "agent_share"]:
            for spec, cc in (("main", caps), ("interaction", caps + ["coding_x_agentic"])):
                X, names = design(s2, cc, True)
                r = ols(s2[y].to_numpy(float), X, names)
                rob[f"{lab}|{y}|{spec}"] = {k: v for k, v in r.items() if not k.startswith("fe_")}
                print("robust", lab, y, spec, r["n"], " ".join(f"{c}={r[c]['b']:.3f}({r[c]['se']:.3f})" for c in cc))
    out["robustness"] = rob
    (DATA / "platform_estimates.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
