import os
from pathlib import Path
from urllib.parse import quote

import pandas as pd

from config import GOLD
from fetcher import fetch, save_raw

top = pd.read_parquet(GOLD + "/top20")
most_read = pd.read_parquet(GOLD + "/most_read")

# Best score of each article, then 15 trending articles per edition
# (top is empty when the data covers fewer than 4 days: then only most-read is used)
best = top.sort_values("score", ascending=False).drop_duplicates(["edition", "title"])
trending_pick = best.groupby("edition").head(15)[["edition", "title"]]

# Plus the 10 most read articles per edition
read_pick = (
    most_read.sort_values("week_views", ascending=False)
    .groupby("edition")
    .head(10)[["edition", "title"]]
)

picked = pd.concat([trending_pick, read_pick]).drop_duplicates().reset_index(drop=True)
# MAX_PAGES=20 python src/scrape.py  -> quick test on a few pages
limit = int(os.environ.get("MAX_PAGES", "0"))
if limit:
    picked = picked.groupby("edition").head(max(1, limit // picked["edition"].nunique()))
    picked = picked.reset_index(drop=True)
print("Articles to fetch:", len(picked))

done = 0
for i, row in enumerate(picked.itertuples()):
    name = row.edition + "_" + str(i).zfill(4)
    # Resume support: skip pages already saved
    if list(Path("data/bronze/source=wikipedia").rglob(name + ".json.gz")):
        continue
    url = "https://" + row.edition + ".wikipedia.org/wiki/" + quote(row.title)
    try:
        response = fetch(url, pause=1.0)
        payload = {"edition": row.edition, "title": row.title, "url": url,
                   "html": response.text}
        save_raw("wikipedia", name, payload)
        done += 1
        print(done, url)
    except Exception as error:
        print("FAILED", url, error)
