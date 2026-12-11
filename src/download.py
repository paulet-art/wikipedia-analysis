import sys
import time
from pathlib import Path

from config import RAW_SHARED, DAYS, HOURS
from fetcher import fetch

BASE = "https://dumps.wikimedia.org/other/pageviews/"

names = ["pageviews-" + d + "-" + h + "0000.gz" for d in DAYS for h in HOURS]
if len(sys.argv) > 1:
    part, total = (int(x) for x in sys.argv[1].split("/"))
    names = names[part - 1::total]

folder = Path(RAW_SHARED)
folder.mkdir(parents=True, exist_ok=True)

for name in names:
    day = name[10:18]
    url = BASE + day[0:4] + "/" + day[0:4] + "-" + day[4:6] + "/" + name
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
