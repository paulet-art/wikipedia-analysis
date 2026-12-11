import time
from pathlib import Path
from fetcher import fetch
from config import RAW_OWN
BASE = "https://dumps.wikimedia.org/other/pageviews/"
DAY = "20261130" # CHANGE: a day inside the shared week (YYYYMMDD)
HOURS = ["00", "08", "18"] # 3 hours
folder = Path(RAW_OWN)
folder.mkdir(parents=True, exist_ok=True)
for hour in HOURS:
    name = "pageviews-" + DAY + "-" + hour + "0000.gz"
    url = BASE + DAY[0:4] + "/" + DAY[0:4] + "-" + DAY[4:6] + "/" + name
    path = folder / name
    if path.exists():
       print("Already downloaded:", name)
       continue
    print("Downloading", url)
    start = time.time()
    response = fetch(url, pause=2)
    path.write_bytes(response.content)
    size = round(path.stat().st_size / 1000000, 1)
    print("Saved", name, size, "MB in", round(time.time() - start), "s")