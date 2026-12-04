"""Fetch release date and genre for every album in the weekly panel.

Usage: python scrape_albums.py data/melon_weekly.csv data/albums.csv
"""
import csv, re, sys, time, urllib.request

URL = "https://www.melon.com/album/detail.htm?albumId={}"


def main(panel, out):
    ids = sorted({r["album_id"] for r in csv.DictReader(open(panel, encoding="utf-8"))})
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["album_id", "release_date", "genre"])
        for i, a in enumerate(ids):
            req = urllib.request.Request(URL.format(a), headers={"User-Agent": "Mozilla/5.0"})
            try:
                page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
            except Exception as e:  # keep going; a missing album stays blank
                print(a, "error", e, flush=True)
                page = ""
            rd = re.search(r"<dt>발매일</dt>\s*<dd>([\d.]+)</dd>", page)
            g = re.search(r"<dt>장르</dt>\s*<dd>(.*?)</dd>", page, re.S)
            w.writerow([a, rd.group(1).replace(".", "-") if rd else "", g.group(1).strip() if g else ""])
            if i % 50 == 0:
                print(i, len(ids), flush=True)
            time.sleep(0.7)


if __name__ == "__main__":
    main(*sys.argv[1:3])
