"""Descriptive analysis and event study of the first AI-assisted Melon No. 1.

Inputs: data/melon_weekly.csv, data/albums.csv. Outputs: printed tables and
results/*.csv used in the paper.
"""
import os
import numpy as np
import pandas as pd

AI_SONG = "602290711"  # MEOMURU, "Did You Become the Adult You Dreamed Of?"
os.makedirs("results", exist_ok=True)

d = pd.read_csv("data/melon_weekly.csv", dtype={"song_id": str, "album_id": str})
d["week_start"] = pd.to_datetime(d.week_start)
alb = pd.read_csv("data/albums.csv", dtype={"album_id": str})
alb["release_date"] = pd.to_datetime(alb.release_date, errors="coerce")
d = d.merge(alb, on="album_id", how="left")
weeks = sorted(d.week_start.unique())
widx = {w: i for i, w in enumerate(weeks)}
d["t"] = d.week_start.map(widx)
first_w, last_w = 0, len(weeks) - 1

# ---- 1. AI presence in the panel
print("weeks", len(weeks), "chart slots", len(d), "unique songs", d.song_id.nunique())
print("AI chart-week slots", (d.song_id == AI_SONG).sum())

# ---- 2. Paths to No. 1
rows = []
for sid, g in d.groupby("song_id"):
    if (g["rank"] == 1).sum() == 0:
        continue
    g = g.sort_values("t")
    t_entry = g.t.min()
    t_one = g.loc[g["rank"] == 1, "t"].min()
    rel = g.release_date.iloc[0]
    rows.append({
        "song_id": sid, "title": g.title.iloc[0], "artist": g.artist.iloc[0],
        "ai": sid == AI_SONG,
        "left_censored": t_entry == first_w,
        "entry_rank": int(g.loc[g.t == t_entry, "rank"].iloc[0]),
        "weeks_entry_to_no1": int(t_one - t_entry),
        "weeks_release_to_entry": (weeks[t_entry] - rel).days / 7 if pd.notna(rel) else np.nan,
        "weeks_at_no1": int((g["rank"] == 1).sum()),
        "t_no1": int(t_one),
    })
p = pd.DataFrame(rows).sort_values("t_no1")
p.to_csv("results/paths_to_no1.csv", index=False)
u = p[~p.left_censored]
print("\nNo.1 songs:", len(p), "not left-censored:", len(u))
print(u[["title", "artist", "entry_rank", "weeks_entry_to_no1", "weeks_release_to_entry"]].to_string())
for c in ["entry_rank", "weeks_entry_to_no1", "weeks_release_to_entry"]:
    ctrl = u.loc[~u.ai, c].dropna()
    ai = u.loc[u.ai, c].iloc[0]
    print(f"{c}: AI={ai:.1f} controls median={ctrl.median():.1f} "
          f"IQR=[{ctrl.quantile(.25):.1f},{ctrl.quantile(.75):.1f}] max={ctrl.max():.1f} "
          f"share of controls >= AI: {(ctrl >= ai).mean():.3f}")

# ---- 3. Event study around the first week at No. 1
# Event time k = t - t_no1. The AI track's first No. 1 week (Nov 9-15, 2026) contains
# Nov 13, when national media first reported widely that the song was AI-made.
K_PRE, K_POST = 8, 2
ev = []
for _, r in p.iterrows():
    g = d[d.song_id == r.song_id].set_index("t")["rank"]
    if r.t_no1 - K_PRE < first_w or r.t_no1 + K_POST > last_w:
        continue
    for k in range(-K_PRE, K_POST + 1):
        t = r.t_no1 + k
        ev.append({"song_id": r.song_id, "ai": r.ai, "k": k,
                   "rank": g.get(t, np.nan)})  # NaN = outside Top 100
ev = pd.DataFrame(ev)
ev["rank_filled"] = ev["rank"].fillna(101)
ev.to_csv("results/event_panel.csv", index=False)
ctrl_ids = ev.loc[~ev.ai, "song_id"].unique()
print("\nEvent-study controls:", len(ctrl_ids))
summ = (ev[~ev.ai].groupby("k").rank_filled
        .agg(median="median", q25=lambda s: s.quantile(.25), q75=lambda s: s.quantile(.75),
             share_no1=lambda s: (s == 1).mean()))
summ["ai_rank"] = ev[ev.ai].set_index("k").rank_filled
print(summ.to_string())
summ.to_csv("results/event_summary.csv")

# Post-event outcome: mean rank over k = 1..K_POST (lower is better).
post = ev[ev.k.between(1, K_POST)].groupby(["song_id", "ai"]).rank_filled.mean().reset_index()
ai_post = post.loc[post.ai, "rank_filled"].iloc[0]
ctrl_post = post.loc[~post.ai, "rank_filled"]
print(f"\nPost mean rank: AI={ai_post:.2f}; controls mean={ctrl_post.mean():.2f}; "
      f"permutation p (controls at least as good as AI) = {(ctrl_post <= ai_post).mean():.3f}")

# Matched controls: songs that, like the AI track, climbed (rank > 1 in each of k=-2,-1).
pre = ev[ev.k.isin([-2, -1])].pivot(index="song_id", columns="k", values="rank_filled")
climbers = pre[(pre > 1).all(axis=1)].index
cp = post[post.song_id.isin(climbers) & ~post.ai].rank_filled
print(f"Climber controls: n={len(cp)} mean post rank={cp.mean():.2f}; "
      f"share at least as good as AI = {(cp <= ai_post).mean():.3f}")
still_no1 = ev[(ev.k == K_POST) & ~ev.ai].rank_filled.eq(1)
print(f"Share of controls still No. 1 at k=+{K_POST}: {still_no1.mean():.3f}")
