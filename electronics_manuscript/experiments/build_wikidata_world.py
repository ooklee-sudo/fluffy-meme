"""Build the real-world temporal-fact dataset from Wikidata (time-stamped statements).

Three relations whose values change over time, each with start/end qualifiers:
  P6   head of government   (sovereign states)
  P169 chief executive officer (companies with many Wikipedia sitelinks)
  P286 head coach            (association football clubs with many sitelinks)
Static retention fact for every entity: inception year (P571).

For each fact we keep the value valid at T0 = 2020-01-01 and every change up to T1 = 2024-12-31,
and draw a candidate set of 8 values: all values the fact takes in [T0, T1] plus distractors from
the same relation. Output: data/wikidata_world.json (the dataset used in the experiments).

Usage: python3 build_wikidata_world.py [--seed 0]
"""
import argparse
import datetime as dt
import json
import random
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

ENDPOINT = "https://query.wikidata.org/sparql"
UA = "llm-maintenance-research/1.0 (academic research; reproducibility package)"
T0, T1 = dt.date(2020, 1, 1), dt.date(2024, 12, 31)
N_CAND = 8

QUERIES = {
    "head_of_government": """
SELECT ?e ?eLabel ?v ?vLabel ?start ?end ?inc WHERE {
  ?e wdt:P31 wd:Q3624078 .
  ?e p:P6 ?st . ?st ps:P6 ?v .
  OPTIONAL { ?st pq:P580 ?start } OPTIONAL { ?st pq:P582 ?end }
  OPTIONAL { ?e wdt:P571 ?inc }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}""",
    "ceo": """
SELECT ?e ?eLabel ?v ?vLabel ?start ?end ?inc WHERE {
  ?e wdt:P31 wd:Q891723 ; wikibase:sitelinks ?sl . FILTER(?sl >= 25)
  ?e p:P169 ?st . ?st ps:P169 ?v .
  OPTIONAL { ?st pq:P580 ?start } OPTIONAL { ?st pq:P582 ?end }
  OPTIONAL { ?e wdt:P571 ?inc }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}""",
    "head_coach": """
SELECT ?e ?eLabel ?v ?vLabel ?start ?end ?inc WHERE {
  ?e wdt:P31 wd:Q476028 ; wikibase:sitelinks ?sl . FILTER(?sl >= 30)
  ?e p:P286 ?st . ?st ps:P286 ?v .
  OPTIONAL { ?st pq:P580 ?start } OPTIONAL { ?st pq:P582 ?end }
  OPTIONAL { ?e wdt:P571 ?inc }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}""",
}


def sparql(q, cache=None):
    if cache is not None and cache.exists():
        return json.load(open(cache))
    url = ENDPOINT + "?" + urllib.parse.urlencode({"query": q, "format": "json"})
    for i in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/sparql-results+json"})
            with urllib.request.urlopen(req, timeout=120) as r:
                rows = json.load(r)["results"]["bindings"]
            if cache is not None:
                json.dump(rows, open(cache, "w"))
            return rows
        except Exception as e:  # rate limits / timeouts: back off and retry
            print("retry", i, e)
            time.sleep(65)
    raise RuntimeError("query failed")


def date(b, k):
    if k not in b:
        return None
    s = b[k]["value"][:10]
    try:
        y, m, d = s.lstrip("+").split("-")
        return dt.date(int(y), max(1, int(m)), max(1, int(d)))
    except ValueError:
        return None


def ok_label(s):
    return s and not (s[0] == "Q" and s[1:].isdigit()) and len(s) <= 40


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--per_relation", type=int, default=150)
    args = ap.parse_args()
    rng = random.Random(args.seed)
    out = {"source": "Wikidata SPARQL endpoint", "retrieved": str(dt.date.today()), "T0": str(T0), "T1": str(T1),
           "relations": {}, "facts": [], "static": []}
    for rel, q in QUERIES.items():
        rows = sparql(q, Path(__file__).parent / "data" / f"raw_{rel}.json")
        stmts = defaultdict(list)
        names, inc = {}, {}
        for b in rows:
            e, v = b["e"]["value"].split("/")[-1], b["v"]["value"].split("/")[-1]
            el, vl = b["eLabel"]["value"], b["vLabel"]["value"]
            if not (ok_label(el) and ok_label(vl)):
                continue
            names[e] = el
            s, en = date(b, "start"), date(b, "end")
            if s is None:
                continue
            stmts[e].append((s, en, vl))
            if "inc" in b:
                y = b["inc"]["value"].lstrip("+").split("-")[0]
                if y.isdigit() and 1000 <= int(y) <= 2019:
                    inc[e] = min(inc.get(e, 9999), int(y))
        facts, pool = [], set()
        for e, ss in stmts.items():
            ss = sorted(set(ss), key=lambda x: (x[0], x[1] or dt.date.max, x[2]))
            # value at a date: the statement with the latest start <= date that has not ended
            def value_at(d):
                cur = [x for x in ss if x[0] <= d and (x[1] is None or x[1] > d)]
                return max(cur, key=lambda x: (x[0], x[2]))[2] if cur else None
            v0 = value_at(T0)
            if v0 is None or e not in inc:
                continue
            changes = sorted({(x[0], x[2]) for x in ss if T0 < x[0] <= T1})
            timeline = [(str(T0), v0)]
            for d, v in changes:
                if v != timeline[-1][1]:
                    timeline.append((str(d), v))
            vals = sorted({v for _, v in timeline})
            if len(vals) > N_CAND:
                continue
            pool.update(x[2] for x in ss)
            facts.append({"entity": e, "entity_label": names[e], "relation": rel, "timeline": timeline, "inception": inc[e]})
        rng.shuffle(facts)
        facts = sorted(facts[:args.per_relation], key=lambda f: f["entity"])
        pool = sorted(pool)
        for f in facts:
            vals = sorted({v for _, v in f["timeline"]})
            distract = [p for p in pool if p not in vals]
            f["candidates"] = vals + rng.sample(distract, N_CAND - len(vals))
            rng.shuffle(f["candidates"])
        n_changed = sum(len(f["timeline"]) > 1 for f in facts)
        n_changes = sum(len(f["timeline"]) - 1 for f in facts)
        out["relations"][rel] = {"facts": len(facts), "facts_changed": n_changed, "changes": n_changes, "rows": len(rows)}
        out["facts"].extend(facts)
        print(f"{rel}: {len(rows)} rows -> {len(facts)} facts, {n_changed} changed, {n_changes} changes in {T0}..{T1}", flush=True)
        if not (Path(__file__).parent / "data" / f"raw_{rel}.json").exists():
            time.sleep(65)
    # static facts: inception year with 8 candidate years
    for f in out["facts"]:
        y = f["inception"]
        years = sorted({y} | set(rng.sample([z for z in range(y - 40, y + 41) if z != y], N_CAND - 1)))
        rng.shuffle(years)
        out["static"].append({"entity": f["entity"], "entity_label": f["entity_label"], "relation": "inception",
                              "value": str(y), "candidates": [str(z) for z in years]})
    seen, st = set(), []
    for s in out["static"]:
        if s["entity"] not in seen:
            seen.add(s["entity"]); st.append(s)
    out["static"] = st
    p = Path(__file__).parent / "data" / "wikidata_world.json"
    json.dump(out, open(p, "w"), indent=1, ensure_ascii=False)
    print("wrote", p, "facts", len(out["facts"]), "static", len(out["static"]))


if __name__ == "__main__":
    main()
