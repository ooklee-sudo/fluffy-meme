"""Section 8.2-8.3 / Online Appendix E: tacitness tiers, test infrastructure, and acceptance in AIDev (v3, AIDev-pop).

Usage: python -I aidev_test.py <data_dir> <out_dir>
data_dir must hold the v3 tables: pull_request, pr_task_type, human_pull_request,
human_pr_task_type, repository, pr_commit_details (or files_light) as parquet.
"""
import json, os, re, sys
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

DATA, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
TIER = {"docs": 0, "style": 0, "test": 1, "build": 1, "ci": 1, "chore": 1,
        "feat": 2, "fix": 2, "refactor": 2, "perf": 2}          # revert, other excluded
TEST_RE = re.compile(r"(^|/)(tests?|__tests__|spec|specs)/|(^|/)test_[^/]*$|_test\.[a-z]+$|\.test\.[a-z]+$|\.spec\.[a-z]+$|Test\.java$|Tests?\.cs$", re.I)

rd = lambda f, **k: pd.read_parquet(os.path.join(DATA, f + ".parquet"), **k)
repo = rd("repository", columns=["id", "url", "full_name", "stars"])
ag = rd("pull_request", columns=["id", "agent", "state", "merged_at", "repo_id", "repo_url", "user", "created_at"]).merge(
    rd("pr_task_type", columns=["id", "type"]), on="id")
hu = rd("human_pull_request", columns=["id", "state", "merged_at", "repo_url", "user", "created_at"]).merge(
    rd("human_pr_task_type", columns=["id", "type"]), on="id")
hu["agent"] = "Human"

files = rd("files_light") if os.path.exists(os.path.join(DATA, "files_light.parquet")) else \
    rd("pr_commit_details", columns=["pr_id", "filename", "status", "additions", "deletions"])
files = files.dropna(subset=["filename"])
files["is_test"] = files.filename.map(lambda f: bool(TEST_RE.search(f)))
files["existing_test"] = files.is_test & files.status.eq("modified")
per_pr = files.groupby("pr_id").agg(n_files=("filename", "nunique"), lines=("additions", "sum"),
                                     dels=("deletions", "sum"), touches_existing_test=("existing_test", "any"),
                                     touches_test=("is_test", "any")).reset_index().rename(columns={"pr_id": "id"})
per_pr["log_size"] = np.log1p(per_pr.lines + per_pr.dels)
ag = ag.merge(per_pr, on="id", how="left")

# repository-level test-infrastructure proxy: share of the repository's agent PRs that modify an
# existing test file, leave-one-out for agent PRs so the focal PR does not enter its own measure
g = ag.groupby("repo_url")
ag["_n"] = g.id.transform("size")
ag["_k"] = g.touches_existing_test.transform(lambda x: x.fillna(False).astype(float).sum())
ag["cov"] = (ag._k - ag.touches_existing_test.fillna(False).astype(float)) / (ag._n - 1)
rcov = (g.touches_existing_test.apply(lambda x: x.fillna(False).mean())).rename("cov_repo")
hu = hu.merge(rcov, left_on="repo_url", right_index=True, how="left").rename(columns={"cov_repo": "cov"})

# owner vs non-owner human authors
own = repo.assign(owner=repo.full_name.str.split("/").str[0], repo_url=repo.url)[["repo_url", "owner"]]
hu = hu.merge(own, on="repo_url", how="left")
hu["author_kind"] = np.where(hu.user == hu.owner, "owner", "nonowner")
ag["author_kind"] = "agent"

d = pd.concat([ag, hu], ignore_index=True)
d = d[d.state.eq("closed") & d.type.isin(TIER)].copy()
d["tier"] = d.type.map(TIER)
d["merged"] = d.merged_at.notna().astype(float)
d["is_agent"] = (d.agent != "Human").astype(float)
res = {}

# --- E.1 merge rates by tier
tab = d.groupby(["agent", "tier"]).merged.agg(["mean", "size"]).unstack("tier")
res["merge_by_agent_tier"] = {a: {int(t): [float(tab.loc[a, ("mean", t)]), int(tab.loc[a, ("size", t)])] for t in range(3)} for a in tab.index}
pooled = d[d.is_agent == 1].groupby("tier").merged.agg(["mean", "size"])
human = d[d.is_agent == 0].groupby("tier").merged.agg(["mean", "size"])
res["pooled_agents"] = pooled.reset_index().values.tolist()
res["human"] = human.reset_index().values.tolist()

def fit(formula, data, cluster="repo_url"):
    data = data.dropna(subset=[c for c in ["cov", "log_size"] if c in formula]).copy()
    m = smf.ols(formula, data=data).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(data[cluster])[0]})
    return m, len(data), data[cluster].nunique()

def coefs(m, names):
    return {n: dict(b=float(m.params[n]), se=float(m.bse[n]), p=float(m.pvalues[n])) for n in names if n in m.params}

# --- E.2 agent PRs: tier gradient, with agent and repository fixed effects and size
A = d[d.is_agent == 1]
m1, n1, r1 = fit("merged ~ tier + C(agent) + log_size", A)
m2, n2, r2 = fit("merged ~ tier + C(agent) + log_size + C(repo_url)", A)
res["agent_tier"] = dict(pooled=coefs(m1, ["tier"]), repoFE=coefs(m2, ["tier"]), n=[n1, n2], repos=[r1, r2])

# --- E.3 agent PRs: does test infrastructure flatten the gradient? (Prop. 1)
A2 = A.copy(); A2["covc"] = A2["cov"] - A2["cov"].mean()
m3, n3, r3 = fit("merged ~ tier*covc + C(agent) + log_size", A2)
m4, n4, r4 = fit("merged ~ tier + tier:covc + C(agent) + log_size + C(repo_url)", A2)
res["agent_tier_cov"] = dict(pooled=coefs(m3, ["tier", "covc", "tier:covc"]), repoFE=coefs(m4, ["tier", "tier:covc"]),
                             n=[n3, n4], repos=[r3, r4], cov_mean=float(A2["cov"].mean()), cov_sd=float(A2["cov"].std()))

# --- E.4 agent vs human in the same repositories (Prop. 1 relative to in-house authors; Prop. 2)
B = d[d.repo_url.isin(d.loc[d.is_agent == 0, "repo_url"])].copy()
B["covc"] = B["cov"] - B["cov"].mean()
m5, n5, r5 = fit("merged ~ is_agent*tier + C(repo_url)", B)
m6, n6, r6 = fit("merged ~ is_agent*tier*covc + C(repo_url)", B)
res["agent_vs_human"] = dict(gap_gradient=coefs(m5, ["is_agent:tier", "tier", "is_agent"]),
                             with_cov=coefs(m6, ["is_agent:tier", "is_agent:tier:covc", "tier:covc", "tier"]),
                             n=[n5, n6], repos=[r5, r6])
# owner vs non-owner humans as comparison groups
B["nonowner"] = (B.author_kind == "nonowner").astype(float)
B["agent_d"] = (B.author_kind == "agent").astype(float)
H = B[B.author_kind != "unknown"]
m7, n7, r7 = fit("merged ~ (agent_d + nonowner)*tier*covc + C(repo_url)", H)
res["three_groups"] = dict(coefs=coefs(m7, ["agent_d:tier", "nonowner:tier", "agent_d:tier:covc", "nonowner:tier:covc", "tier", "tier:covc"]),
                           n=n7, repos=r7, n_by_kind=B.author_kind.value_counts().to_dict())

# --- E.5 Jonckheere-Terpstra on agent-by-tier cells (comparable to earlier aggregate test)
def jt(groups):
    S = 0
    for i in range(len(groups)):
        for j in range(i + 1, len(groups)):
            for x in groups[i]:
                for y in groups[j]:
                    S += int(y < x) - int(y > x)   # decreasing alternative
    return S
cells = [[res["merge_by_agent_tier"][a][t][0] for a in res["merge_by_agent_tier"] if a != "Human"] for t in range(3)]
S = jt(cells)
rng = np.random.default_rng(0); allv = np.concatenate(cells); sizes = [len(c) for c in cells]
perm = []
for _ in range(20000):
    p = rng.permutation(allv); k = 0; gs = []
    for s in sizes: gs.append(p[k:k + s]); k += s
    perm.append(jt(gs))
res["jt_agent_cells"] = dict(S=int(S), p_one_sided=float(np.mean(np.array(perm) >= S)), cells=cells)

json.dump(res, open(os.path.join(OUT, "aidev_results.json"), "w"), indent=1, default=float)
print(json.dumps(res, indent=1, default=lambda x: round(float(x), 4)))
