# How to get the data

The data is **not** in the repository. Our instructor does not share files, so we download them ourselves.

Sample: 5 days (2026-11-25 to 2026-11-29) x 4 hours (00, 06, 12, 18 UTC) = 20 hourly files, about 1 GB.
Source: https://dumps.wikimedia.org/other/pageviews/ (Wikimedia, CC0 / see their terms).

```
python src/download.py        # all 20 files into data/bronze/pageviews_shared
python src/download.py 1/2    # or split between two teammates (1/2 and 2/2), then merge the folders
```
Files already present are skipped, so the script can be restarted. It is polite: our User-Agent, robots.txt check, one request at a time, 2 s pause.
