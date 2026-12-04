"""Collect Melon weekly Top 100 charts (Mon-Sun weeks) into a CSV panel.

Usage: python scrape_weekly.py 2024-01-01 2026-11-23 data/melon_weekly.csv
Requests one page per week, one second apart.
"""
import csv, datetime as dt, html, re, sys, time, urllib.request

URL = ("https://www.melon.com/chart/week/index.htm?classCd=GN0000&moved=Y"
       "&startDay={s}&endDay={e}")
ROW = re.compile(r'<tr class="lst(?:50|100)"[^>]*data-song-no="(\d+)">(.*?)</tr>', re.S)


def field(pat, s, default=""):
    m = re.search(pat, s, re.S)
    return html.unescape(m.group(1).strip()) if m else default


def parse(page):
    rows = []
    for song_id, body in ROW.findall(page):
        rows.append({
            "rank": int(field(r'<span class="rank ?">(\d+)</span>', body, "0")),
            "song_id": song_id,
            "title": field(r'class="ellipsis rank01"><span>.*?<a[^>]*>(.*?)</a>', body),
            "artist": field(r'class="ellipsis rank02">\s*<a[^>]*>(.*?)</a>', body),
            "artist_id": field(r'artistId=(\d+)', body),
            "album_id": field(r'albumId=(\d+)', body),
            "album_img_date": field(r'/\d+_(\d{8})\d*_500\.jpg', body),
        })
    return rows


def main(start, end, out):
    d = dt.date.fromisoformat(start)
    last = dt.date.fromisoformat(end)
    assert d.weekday() == 0, "start must be a Monday"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["week_start", "rank", "song_id", "title", "artist",
                                          "artist_id", "album_id", "album_img_date"])
        w.writeheader()
        while d <= last:
            e = d + dt.timedelta(days=6)
            req = urllib.request.Request(URL.format(s=d.strftime("%Y%m%d"), e=e.strftime("%Y%m%d")),
                                         headers={"User-Agent": "Mozilla/5.0"})
            page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
            rows = parse(page)
            for r in rows:
                w.writerow({"week_start": d.isoformat(), **r})
            print(d, len(rows), rows[0]["title"] if rows else "-", flush=True)
            d += dt.timedelta(days=7)
            time.sleep(1)


if __name__ == "__main__":
    main(*sys.argv[1:4])
