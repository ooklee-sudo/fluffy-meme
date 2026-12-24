"""Synthetic weekly XML files and rewrites with known shares, to check the whole pipeline.

Documents mix common words, topic words that differ by CPC section, and location-specific
habits. Topics drift over time. Drafted text shifts the common-word rates; polished text shifts
them part of the way. Drafting starts at START and is more frequent for U.S. and small applicants.
"""
import argparse
import json
import pathlib
import zipfile

import numpy as np
import pandas as pd

import config as C

START = pd.Timestamp("2023-06-01")
GENS = {"sim/old": "2024", "sim/new": "2026"}


def true_share(date, loc, size, peak):
    years = max(0, (date - START).days / 365.25)
    return min(1, peak * years / 2) * (1.3 if loc == "US" else 0.7) * (1.3 if size == "small" else 0.7)


class World:
    def __init__(self, seed, drift=0.15):
        self.r = r = np.random.default_rng(seed)
        nc, nt = 700, 100
        lab = lambda i: "".join(chr(97 + (i // 26 ** k) % 26) for k in range(4))
        self.words = np.array(["w" + lab(i) for i in range(nc + 8 * nt)])
        base = np.r_[1 / np.arange(5, nc + 5) ** 0.9, np.zeros(8 * nt)]
        self.human = {}
        habit = np.r_[r.normal(0, .25, nc), np.zeros(8 * nt)]
        for l, sgn in (("US", 1), ("nonUS", -1)):
            for k, c in enumerate("ABCDEFGH"):
                p = base * np.exp(sgn * habit)
                p[nc + k * nt: nc + (k + 1) * nt] = p.sum() * .25 / nt * r.lognormal(0, .7, nt)
                self.human[l, c] = p
        self.drift = np.r_[np.zeros(nc), r.normal(0, drift, 8 * nt)]
        core = r.normal(0, .9, nc)
        self.style = {g: np.r_[core + r.normal(0, .3, nc), np.zeros(8 * nt)] for g in GENS}

    def text(self, l, c, gen=None, strength=0.0, years=0.0, n=1000):
        p = self.human[l, c] * np.exp(self.drift * years)
        if gen:
            p = p * np.exp(strength * self.style[gen])
        p = p / p.sum() * self.r.gamma(60, 1 / 60, len(p))          # documents differ
        w = self.r.choice(self.words, n, p=p / p.sum())
        return " ".join(" ".join(w[i:i + 20]).capitalize() + "." for i in range(0, n, 20))


def xml(i, pub, filed, kind, earliest, loc, cpc, org, body):
    d = lambda x: x.strftime("%Y%m%d")
    doc = lambda n, x, c="US": f"<document-id><country>{c}</country><doc-number>{n}</doc-number><date>{d(x)}</date></document-id>"
    rel = prio = pct = ""
    if kind in ("continuation", "division", "continuation-in-part"):
        rel = f"<{kind}><relation><parent-doc>{doc(17000000 + i, earliest)}</parent-doc><child-doc>{doc(18000000 + i, filed)}</child-doc></relation></{kind}>"
    elif kind == "provisional":
        rel = f"<us-provisional-application>{doc(63000000 + i, earliest)}</us-provisional-application>"
    elif kind in ("foreign_priority", "national_phase"):
        prio = f'<priority-claims><priority-claim sequence="01" kind="national"><country>JP</country><doc-number>1</doc-number><date>{d(earliest)}</date></priority-claim></priority-claims>'
        if kind == "national_phase":
            pct = f"<pct-or-regional-filing-data>{doc('PCT/JP2020/1', earliest + pd.DateOffset(months=11), 'WO')}</pct-or-regional-filing-data>"
    rel = f"<us-related-documents>{rel}</us-related-documents>" if rel else ""
    who = f"<orgname>{org}</orgname>" if org else "<last-name>Doe</last-name>"
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE us-patent-application SYSTEM "us-patent-application-v46-2022-02-17.dtd" [ ]>
<us-patent-application lang="EN" country="US">
<us-bibliographic-data-application lang="EN" country="US">
<publication-reference><document-id><country>US</country><doc-number>{i:011d}</doc-number><kind>A1</kind><date>{d(pub)}</date></document-id></publication-reference>
<application-reference appl-type="utility">{doc(18000000 + i, filed)}</application-reference>
{prio}<classifications-cpc><main-cpc><classification-cpc><section>{cpc}</section></classification-cpc></main-cpc></classifications-cpc>
{rel}<us-parties><us-applicants><us-applicant sequence="00"><addressbook>{who}<address><country>{'US' if loc == 'US' else 'JP'}</country></address></addressbook></us-applicant></us-applicants></us-parties>{pct}
</us-bibliographic-data-application>
<description id="description"><heading id="h-1" level="1">BACKGROUND</heading><p id="p-1" num="0001">{body}</p></description>
</us-patent-application>
"""


KINDS = ["no_priority", "provisional", "foreign_priority", "national_phase", "continuation", "division"]


def build(out, per_week=700, sources=150, peak=0.10, polished=0.0, seed=0, drift=0.15):
    out = pathlib.Path(out)
    (out / "raw").mkdir(parents=True, exist_ok=True)
    W, r, i, truth = World(seed, drift), np.random.default_rng(seed + 1), 0, []
    for week in C.WEEKS:
        pub, docs = pd.Timestamp(week), []
        for _ in range(per_week):
            i += 1
            loc = "US" if r.random() < .5 else "nonUS"
            size = "large" if r.random() < .4 else "small"
            org = f"BIG {r.integers(10)} INC" if size == "large" else f"SMALL {r.integers(4000)} LLC"
            kind = r.choice(KINDS, p=[.15, .3, .15, .15, .2, .05]) if loc == "US" else r.choice(KINDS, p=[.1, .05, .4, .35, .08, .02])
            cpc = r.choice(list("ABCGH"), p=[.15, .15, .1, .3, .3])
            earliest = pub - pd.DateOffset(months=18) - pd.Timedelta(days=int(r.integers(5, 40)))
            filed = earliest
            if kind in ("provisional", "foreign_priority"):
                filed = earliest + pd.DateOffset(months=11)
            elif kind == "national_phase":
                filed = earliest + pd.DateOffset(months=15)
            elif kind in ("continuation", "division"):
                filed, earliest = pub - pd.DateOffset(months=5), pub - pd.DateOffset(months=int(r.integers(30, 70)))
            pr = true_share(earliest, loc, size, peak)
            u = r.random()
            gen, strength, lab = None, 0.0, "H"
            if u < pr:
                gen, strength, lab = r.choice(list(GENS)), 1.0, "D"
            elif earliest > START and u < pr + polished:
                gen, strength, lab = r.choice(list(GENS)), 0.3, "P"
            body = W.text(loc, cpc, gen, strength, (earliest - pd.Timestamp("2020-01-01")).days / 365.25)
            docs.append(xml(i, pub, filed, kind, earliest, loc, cpc, org, body))
            truth.append(dict(id=f"{i:011d}", label=lab))
        with zipfile.ZipFile(out / "raw" / f"ipa{pub:%y%m%d}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr(f"ipa{pub:%y%m%d}.xml", "".join(docs))
    pd.DataFrame(truth).to_csv(out / "truth.csv", index=False)
    return W


def rewrites(W, sources, path):
    """Stand-in for generate.py run."""
    with open(path, "w") as f:
        for l in open(sources):
            s = json.loads(l)
            for g, era in GENS.items():
                for mode in C.DRAFT_MODES + C.POLISH_MODES:
                    k = {"polish_light": .05, "polish_medium": .3, "polish_heavy": .5}.get(mode, 1.0)
                    f.write(json.dumps(dict(source=s["source"], model=g, era=era, mode=mode,
                                            output=W.text(s["loc"], s["cpc"], g, k, 1.0))) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default="data/sim")
    build(**vars(ap.parse_args()))
