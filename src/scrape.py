from pathlib import Path
from re import error
from urllib.parse import quote
from click import pause
from click import pause
import pandas as pd
from fetcher import fetch, save_raw
from config import GOLD
top = pd.read_parquet(GOLD + "/top20")
most_read = pd.read_parquet(GOLD + "/most_read")
# Best score of each article, then 15 trending articles per edition
best = top.sort_values("score", ascending=False).drop_duplicates(["edition", "title"])
trending_pick = best.groupby("edition").head(15)[["edition", "title"]]
# Plus the 10 most read articles per edition
8
read_pick = most_read.sort_values("week_views", ascending=False).groupby("edition").head
(10)
read_pick = read_pick[["edition", "title"]]
picked = pd.concat([trending_pick, read_pick]).drop_duplicates()
print("Articles to fetch:", len(picked))
done = 0
for i, row in enumerate(picked.itertuples()):
    name = row.edition + "_" + str(i).zfill(4)
    if list(Path("data/bronze/source=wikipedia").rglob(name + ".json.gz")):
      continue 
    url = "https://" + row.edition + ".wikipedia.org/wiki/" + quote(row.title)
    try:
       response = fetch(url, pause=1.0) 
payload = {"edition": row.edition, "title": row.title, "url": url, "html": response
.text}
save_raw("wikipedia", name, payload)
done = done + 1
print(done, url)
except Exception as error:
print("FAILED", url, error)