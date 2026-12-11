import gzip
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote
import pandas as pd
from bs4 import BeautifulSoup
from fetcher import lead_and_categories
from topics import label_topic
from config import SILVER
def language_links(html):

    soup = BeautifulSoup(html, "html.parser")
    links = {}
    for a in soup.select("li.interlanguage-link a[hreflang]"):  # language menu only
        lang = a.get("hreflang")
        href = a.get("href", "")
        if "/wiki/" in href:
            links[lang] = unquote(href.split("/wiki/")[-1])
    return links
rows = []
for path in Path("data/bronze/source=wikipedia").rglob("*.json.gz"):
    with gzip.open(path, "rt", encoding="utf-8") as f:
        record = json.load(f)
    page = record["payload"]
    lead, categories = lead_and_categories(page["html"])
    links = language_links(page["html"])
    rows.append({
       "edition": page["edition"],
       "title": page["title"],
       "lead": lead,
       "categories": " | ".join(categories),
       "topic": label_topic(page["title"], categories),
       "en_title": links.get("en"), # English title: same subject in all editions
       "n_languages": len(links),
       "language_links": json.dumps(links, ensure_ascii=False),
             })
articles = pd.DataFrame(rows)
Path(SILVER).mkdir(parents=True, exist_ok=True)
Path("reports").mkdir(exist_ok=True)
articles.to_parquet(SILVER + "/articles.parquet", index=False)
print(articles["topic"].value_counts())
# Help for building keyword lists: most common category words per edition
for edition in articles["edition"].unique():
    words = Counter()
    for cats in articles[articles["edition"] == edition]["categories"]:
        words.update(re.findall(r"\w+", cats.lower()))
    print(edition, words.most_common(25))
# Sample of 30 articles to check by hand (fill the manual_topic column in Excel)
sample = articles.sample(min(30, len(articles)), random_state=1)
sample["manual_topic"] = ""
sample[["edition", "title", "categories", "topic", "manual_topic"]].to_csv(
"reports/topic_check.csv", index=False)