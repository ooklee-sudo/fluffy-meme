import pandas as pd
from lxml import etree

import config as C
import parse
import simulate
import text as T

D = pd.Timestamp


def bib(inner):
    return etree.fromstring(f"<b>{inner}</b>")


def doc(n, date):
    return f"<document-id><country>US</country><doc-number>{n}</doc-number><date>{date}</date></document-id>"


def rel(tag, n, date):
    return f"<us-related-documents><{tag}><relation><parent-doc>{doc(n, date)}</parent-doc><child-doc>{doc(9, 20240101)}</child-doc></relation></{tag}></us-related-documents>"


def test_types_and_dates():
    t = parse.application_type
    assert t(bib("")) == ("no_priority", [])
    assert t(bib(rel("continuation", 17, 20200102))) == ("continuation", ["2020-01-02"])      # child date ignored
    assert t(bib(rel("division", 17, 20200102)))[0] == "divisional"
    assert t(bib(rel("continuation-in-part", 17, 20200102)))[0] == "continuation_in_part"
    assert t(bib(rel("continuation", "PCT/JP2020/1", 20200102)))[0] == "pct_bypass"
    pct = f"<pct-or-regional-filing-data>{doc('PCT/EP1', 20220301)}</pct-or-regional-filing-data>"
    assert t(bib(pct)) == ("national_phase", ["2022-03-01"])
    prio = "<priority-claims><priority-claim><country>KR</country><date>20210500</date></priority-claim></priority-claims>"
    assert t(bib(prio)) == ("foreign_priority", ["2021-05-01"])
    assert t(bib(prio + pct))[0] == "national_phase"
    prov = f"<us-related-documents><us-provisional-application>{doc(63, 20210101)}</us-provisional-application></us-related-documents>"
    assert t(bib(prov)) == ("provisional", ["2021-01-01"])
    own = f"<us-related-documents><related-publication>{doc(1, 20190101)}</related-publication></us-related-documents>"
    assert t(bib(own)) == ("no_priority", [])


def test_parse_document():
    body = " ".join("The first member 12 is coupled to the second member 14 by a plurality of fasteners." for _ in range(120))
    x = simulate.xml(7, D("2024-04-04"), D("2023-08-01"), "provisional", D("2022-09-01"), "US", "G", "Acme, Inc.", body).encode()
    r = parse.parse(x)
    assert (r["type"], r["earliest"], r["filed"], r["loc"], r["cpc"], r["org"]) == ("provisional", "2022-09-01", "2023-08-01", "US", "G", "ACME")
    assert len(T.words(r["a"])) >= C.TOKENS and "BACKGROUND" not in r["a"]
    assert parse.parse(x.replace(b'appl-type="utility"', b'appl-type="plant"')) is None
    assert parse.parse(x.replace(b"<kind>A1</kind>", b"<kind>A9</kind>")) is None


def test_documents_split(tmp_path):
    f = tmp_path / "w.xml"
    f.write_bytes(b'<?xml version="1.0"?>\n<a/>\n<?xml version="1.0"?>\n<b/>\n')
    assert len(list(parse.documents(str(f)))) == 2


def test_normalize_removes_format_differences():
    human = "[0012] DETAILED DESCRIPTION\nThe housing12 supports the lens."
    machine = "Sure, here is the passage:\n\n## DETAILED DESCRIPTION\n**The housing12** supports the lens."
    assert T.normalize(machine) == "The housing 12 supports the lens."
    assert T.words(T.normalize(human)) == T.words(T.normalize(machine))


def test_normalize_keeps_specification_text():
    s = "Here is described a valve. Of note: the valve opens."
    assert T.normalize(s) == s
