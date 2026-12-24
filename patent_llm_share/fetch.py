"""Download the weekly full-text files from the USPTO Open Data Portal.

The portal needs an API key in the X-API-KEY header. Set USPTO_API_KEY, or leave it unset
when a proxy adds the header. Files can also be downloaded by hand into data/raw/.
"""
import argparse
import datetime as dt
import os
import pathlib

import requests

import config as C

API = "https://api.uspto.gov/api/v1/datasets/products/appxml"


def entries(node):
    if isinstance(node, dict):
        if "fileDownloadURI" in node:
            yield node
        for v in node.values():
            yield from entries(v)
    elif isinstance(node, list):
        for v in node:
            yield from entries(v)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/raw")
    ap.add_argument("--weeks", nargs="*", default=C.WEEKS)
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    s = requests.Session()
    if os.environ.get("USPTO_API_KEY"):
        s.headers["X-API-KEY"] = os.environ["USPTO_API_KEY"]
    for w in a.weeks:
        stem = "ipa" + dt.date.fromisoformat(w).strftime("%y%m%d")
        if (out / f"{stem}.zip").exists():
            continue
        r = s.get(API, params={"fileDataFromDate": w, "fileDataToDate": w, "includeFiles": "true"}, timeout=60)
        r.raise_for_status()
        # Reissued files carry a suffix (_r1); the highest one is current.
        hits = sorted((e for e in entries(r.json()) if e.get("fileName", "").startswith(stem)),
                      key=lambda e: e["fileName"])
        if not hits:
            raise SystemExit(f"{w}: no file named {stem}* in the portal's answer")
        tmp = out / f"{stem}.part"
        with s.get(hits[-1]["fileDownloadURI"], stream=True, timeout=300) as d:
            d.raise_for_status()
            with open(tmp, "wb") as f:
                for b in d.iter_content(1 << 20):
                    f.write(b)
        tmp.rename(out / f"{stem}.zip")
        print(w, hits[-1]["fileName"], (out / f"{stem}.zip").stat().st_size, flush=True)


if __name__ == "__main__":
    main()
