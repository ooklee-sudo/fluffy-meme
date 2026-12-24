"""Weekly XML -> one row per utility application: type, earliest priority date, groups, passages."""
import argparse
import collections
import concurrent.futures as cf
import io
import pathlib
import re
import zipfile

import pandas as pd
from lxml import etree

import config as C
import text as T

_SUFFIX = re.compile(r"\b(INC|INCORPORATED|LLC|LTD|LIMITED|CORP|CORPORATION|CO|COMPANY|GMBH|AG|SA|BV|NV|KK|PLC|LP|THE)\b")


def documents(path):
    """Yield each XML document of a weekly file, which is a plain concatenation."""
    z = zipfile.ZipFile(path) if str(path).endswith(".zip") else None
    names = [n for n in z.namelist() if n.lower().endswith(".xml")] if z else [path]
    for n in names:
        with (z.open(n) if z else open(n, "rb")) as f:
            buf = []
            for line in io.BufferedReader(f):
                if line.startswith(b"<?xml") and buf:
                    yield b"".join(buf)
                    buf = []
                buf.append(line)
            if buf:
                yield b"".join(buf)


def _date(s):
    s = (s or "").strip()
    if not re.fullmatch(r"(19|20)\d{6}", s):
        return None
    # A few records use 00 for an unknown day or month.
    m, d = s[4:6], s[6:]
    return f"{s[:4]}-{'01' if m == '00' else m}-{'01' if d == '00' else d}"


def application_type(b):
    """Type of the application, and every date from which it claims benefit or priority.

    Order matters: a continuation of a national-phase entry is a continuation. A continuation
    whose only parents are PCT applications ("bypass" route) is a first U.S. filing of a
    foreign-drafted text, so it is grouped with national-phase entries, not continuations.
    """
    dates, parents = [], collections.defaultdict(list)
    for rel in b.xpath("./us-related-documents/*"):
        if rel.tag == "related-publication":      # the applicant's own earlier publication
            continue
        ds = [_date(x) for x in rel.xpath(".//parent-doc/document-id/date/text()|./document-id/date/text()")]
        dates += [d for d in ds if d]
        nums = rel.xpath(".//parent-doc/document-id/doc-number/text()")
        parents[rel.tag] += nums or [""]
    pct = b.xpath("./pct-or-regional-filing-data/document-id/date/text()")
    dates += [d for d in map(_date, pct) if d]
    prio = b.xpath("./priority-claims/priority-claim")
    dates += [d for d in (_date(p.findtext("date")) for p in prio) if d]

    chain = [n for t in ("continuation", "division", "continuation-in-part") for n in parents[t]]
    if any(t in parents for t in ("reissue", "continuing-reissue", "us-divisional-reissue", "us-reexamination-reissue-merger", "substitution")):
        kind = "reissue_other"
    elif chain and all(n.upper().startswith("PCT") for n in chain) and not pct:
        kind = "pct_bypass"
    elif parents["continuation-in-part"]:
        kind = "continuation_in_part"
    elif parents["division"]:
        kind = "divisional"
    elif parents["continuation"]:
        kind = "continuation"
    elif pct or b.find("us-371c12-date") is not None:
        kind = "national_phase"
    elif prio:
        kind = "foreign_priority"
    elif parents["us-provisional-application"]:
        kind = "provisional"
    else:
        kind = "no_priority"
    return kind, dates


def parse(xml):
    """Return a row, or None for anything that is not a first (A1) utility publication."""
    if b"<us-patent-application" not in xml[:3000]:
        return None
    root = etree.fromstring(xml, etree.XMLParser(recover=True, resolve_entities=False, no_network=True, huge_tree=True))
    b = root.find("us-bibliographic-data-application")
    pub, app = b.find("publication-reference/document-id"), b.find("application-reference")
    if app.get("appl-type") != "utility" or pub.findtext("kind") != "A1":
        return None
    filed = _date(app.findtext("document-id/date"))
    kind, dates = application_type(b)

    applicants = b.xpath("./us-parties/us-applicants/us-applicant|./parties/applicants/applicant")
    countries = {x.strip().upper() for a in applicants for x in a.xpath("./addressbook/address/country/text()")}
    org = next((o.strip() for a in applicants[:1] for o in a.xpath("./addressbook/orgname/text()")), "")
    org = " ".join(_SUFFIX.sub(" ", re.sub(r"[^A-Z0-9 ]", " ", org.upper().replace(".", ""))).split())
    cpc = b.xpath("./classifications-cpc/main-cpc/classification-cpc/section/text()")

    row = dict(id=pub.findtext("doc-number"), pub=_date(pub.findtext("date")), filed=filed, type=kind,
               earliest=min(dates + [filed]) if filed else None, org=org,
               loc="US" if countries == {"US"} else "nonUS" if countries else None,
               cpc=cpc[0].strip() if cpc else None, a=None, b=None)
    desc = root.find("description")
    if desc is not None:
        paras = [re.sub(r"\s+", " ", "".join(p.itertext())) for p in desc.iter("p")]
        s = T.normalize("\n".join(paras))
        if len(s) >= C.MIN_CHARS:
            row["a"], row["b"] = T.passage(s, row["id"] + "a"), T.passage(s, row["id"] + "b")
    return row


def _safe(xml):
    try:
        return parse(xml)
    except (etree.XMLSyntaxError, AttributeError, TypeError):
        return "error"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", default="data/apps.pkl")
    ap.add_argument("--per-week", type=int, default=0, help="random sample per week; 0 keeps every application")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    frames, flow = [], []
    with cf.ProcessPoolExecutor(a.jobs) as ex:
        for f in sorted(a.files):
            rows, bad, batch = [], 0, []

            def drain():
                nonlocal bad
                for r in ex.map(_safe, batch, chunksize=32):
                    if r == "error":
                        bad += 1
                    elif r:
                        rows.append(r)
                batch.clear()
            for x in documents(f):          # bounded batches keep memory flat
                batch.append(x)
                if len(batch) == 2000:
                    drain()
            drain()
            d = pd.DataFrame(rows)
            d["org_n"] = d["org"].map(d["org"].value_counts())     # counted before any exclusion
            n0 = len(d)
            d = d[d.a.notna() & d.b.notna() & d.earliest.notna()]
            n1 = len(d)
            d = d[d["loc"].notna() & d.cpc.notna()]
            n2 = len(d)
            if a.per_week and len(d) > a.per_week:
                d = d.loc[d.id.map(lambda i: T.rng_int("sample", i)).sort_values().index[:a.per_week]]
            frames.append(d)
            flow.append(dict(file=pathlib.Path(f).name, utility_A1=n0, unparseable=bad, usable_text=n1,
                             complete_metadata=n2, kept=len(d)))
            print(flow[-1], flush=True)
    df = pd.concat(frames, ignore_index=True)
    df["size"] = "large"
    df.loc[df.org_n < C.LARGE_ORG, "size"] = "small"
    df.loc[df.org == "", "size"] = "individual"
    pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    df.to_pickle(a.out)
    pd.DataFrame(flow).to_csv(pathlib.Path(a.out).with_name("sample_flow.csv"), index=False)
    print(df.groupby(["type"]).size())


if __name__ == "__main__":
    main()
