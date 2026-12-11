"""Trending-topics explorer: trending(edition, date, k) and related(title, edition)."""
import pandas as pd

from config import GOLD, SILVER
from related import related  # noqa: F401  (re-exported for the notebook)

top = pd.read_parquet(GOLD + "/top20")
most_read = pd.read_parquet(GOLD + "/most_read")
articles = pd.read_parquet(SILVER + "/articles.parquet")[["edition", "title", "topic", "lead"]]


def trending(edition, date, k=10):
    """Top-k trending articles of an edition on a date, with topic, lead and views.

    If the data covers too few days for a trending score (needs 3 previous days),
    falls back to the most-read articles and says so.
    """
    day = pd.to_datetime(date).date()
    rows = top[(top["edition"] == edition) & (pd.to_datetime(top["date"]).dt.date == day)]
    if rows.empty:
        print(f"No trending score for {edition} on {date} (needs 3 earlier days): "
              "showing most read instead.")
        rows = (most_read[most_read["edition"] == edition]
                .sort_values("week_views", ascending=False)
                .rename(columns={"week_views": "views"}).assign(score=float("nan")))
    else:
        rows = rows.sort_values("rank")
    out = rows.head(k).merge(articles, on=["edition", "title"], how="left")
    out["topic"] = out["topic"].fillna("(not scraped)")
    out["lead"] = out["lead"].fillna("").str.slice(0, 160)
    return out[["title", "topic", "views", "score", "lead"]].reset_index(drop=True)
