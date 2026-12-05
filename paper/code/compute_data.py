"""Step 9: lab-level compute from two independent sources.

(a) Capacity: H100-equivalent compute of the frontier data centres a lab uses, from Epoch AI's
    Frontier Data Centers hub (satellite- and permit-based build-out timelines, CC BY 4.0).
    A site's capacity is split equally among its listed users; capacity at a site is the latest
    timeline value on or before the month (step function). Users are recorded as of today, so a
    few time-varying assignments are hand-coded below (USER_OVERRIDES) from the sources listed
    in the data set. Labs with no site in the data (DeepSeek, Moonshot, Z.ai) have no capacity series.
(b) Training runs: log10 training compute of each model in Epoch's notable-models database,
    by lab and publication month (the series used so far, as a running maximum).

Outputs data/lab_capacity.csv (lab x month, log10 H100e; NaN where unobserved) and
data/lab_training_runs.csv (lab, month index, log10 FLOP).
"""
import numpy as np
import pandas as pd
from pathlib import Path

import panel as P

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
DATA = ROOT / "data"

NAME = {"SpaceXAI": "xAI", "Meta": "Meta AI", "Google DeepMind": "Google DeepMind", "OpenAI": "OpenAI",
        "Anthropic": "Anthropic", "Mistral AI": "Mistral AI", "Alibaba": "Alibaba", "Microsoft": "Microsoft",
        "Cursor": "Cursor", "Reflection": "Reflection", "ByteDance": "ByteDance", "Tencent": "Tencent", "G42": "G42"}
# (site, users before switch date, switch date). From the sources cited in the data set: Anthropic's use
# of Colossus 2 starts June 2026; xAI trained Grok on Colossus 1 through 2025. The Colossus 1 switch date
# is our assumption (aligned with Colossus 2); capacity(switch_shift_months=...) moves both switch dates.
USER_OVERRIDES = {"Colossus 1": (["xAI"], "2026-06-01"), "Colossus 2": (["xAI"], "2026-06-01")}


def clean_users(s):
    if not isinstance(s, str):
        return []
    out = []
    for u in s.split(","):
        u = u.split("#")[0].strip()
        if u:
            out.append(NAME.get(u, u))
    return out


def capacity(switch_shift_months=0, split=True):
    sites = pd.read_csv(RAW / "clusters" / "data_centers.csv")
    tl = pd.read_csv(RAW / "clusters" / "data_center_timelines.csv")
    tl["Date"] = pd.to_datetime(tl["Date"], errors="coerce")
    tl = tl.dropna(subset=["Date"])
    users = {r.Name: clean_users(r.Users) for r in sites.itertuples()}
    g = P.grid()
    cap = pd.DataFrame(0.0, index=g, columns=P.LABS)
    for site, x in tl.groupby("Data center"):
        x = x.sort_values("Date")
        h = x.set_index("Date")["H100 equivalents"].ffill()
        for t in g:
            v = h[h.index < t + pd.offsets.MonthBegin(1)]
            if not len(v) or not np.isfinite(v.iloc[-1]) or v.iloc[-1] <= 0:
                continue
            us = users.get(site, [])
            if site in USER_OVERRIDES:
                before, sw = USER_OVERRIDES[site]
                if t < pd.Timestamp(sw) + pd.DateOffset(months=switch_shift_months):
                    us = before
            if not us:
                continue
            share = v.iloc[-1] / (len(us) if split else 1)
            for u in us:
                if u in cap.columns:
                    cap.loc[t, u] += share
    covered = [l for l in P.LABS if cap[l].max() > 0]
    out = np.log10(cap.where(cap > 0))
    out[[l for l in P.LABS if l not in covered]] = np.nan
    return out


def training_runs():
    m = pd.read_csv(RAW / "all_ai_models.csv", low_memory=False,
                    usecols=["Organization", "Publication date", "Training compute (FLOP)"])
    m["lab"] = m.Organization.map(P.lab_of)
    m["date"] = pd.to_datetime(m["Publication date"], errors="coerce")
    m = m.dropna(subset=["date", "Training compute (FLOP)"])
    g = P.grid()
    m = m[m.lab.isin(P.LABS) & (m.date >= g[0]) & (m.date < g[-1] + pd.offsets.MonthBegin(1))]
    m["t"] = (m.date.dt.year - g[0].year) * 12 + m.date.dt.month - g[0].month
    m["l"] = m.lab.map({l: i for i, l in enumerate(P.LABS)})
    m["log10_flop"] = np.log10(m["Training compute (FLOP)"])
    return m[["lab", "l", "t", "log10_flop"]].reset_index(drop=True)


if __name__ == "__main__":
    cap = capacity()
    cap.to_csv(DATA / "lab_capacity.csv", index_label="month")
    tr = training_runs()
    tr.to_csv(DATA / "lab_training_runs.csv", index=False)
    pd.set_option("display.width", 200)
    print(cap.iloc[::6].round(2))
    print("months with capacity data per lab:", cap.notna().sum().to_dict())
    print("training-run records per lab (window):", tr.groupby("lab").size().reindex(P.LABS).fillna(0).astype(int).to_dict())
