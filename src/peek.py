import gzip
from pathlib import Path
from config import RAW_OWN, DOMAINS

files = sorted(Path(RAW_OWN).glob("*.gz"))
first = files[0]
print("File:", first.name)
count = 0
with gzip.open(first, "rt", encoding="utf-8", errors="replace") as f:
     for i, line in enumerate(f):
         if i < 5:
           print(line.strip())

parts = line.split(" ")
if parts[0] in DOMAINS:
   count = count + 1
print("Lines for our editions:", count)