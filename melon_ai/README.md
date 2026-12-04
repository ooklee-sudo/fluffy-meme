# Melon chart evidence on the first AI-assisted No. 1

Data and code for Section 4.5 of the paper "Good Enough and Cheap".

- `scrape_weekly.py`: collects Melon weekly Top 100 charts (Mon-Sun weeks).
- `scrape_albums.py`: adds release date and genre for each charted album.
- `analyze.py`: paths to No. 1 and an event study around each song's first week at No. 1.

Reproduce:

```bash
python scrape_weekly.py 2024-01-01 2026-11-23 data/melon_weekly.csv
python scrape_albums.py data/melon_weekly.csv data/albums.csv
python analyze.py
```

Data collected on 2026-12-04 from melon.com. 152 weeks (2024-01-01 to 2026-11-29), 15,200 chart slots, 495 songs.
The AI-assisted track is identified from press reports (song ID 602290711); Melon does not label AI provenance.
