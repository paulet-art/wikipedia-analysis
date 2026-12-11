"""related(): articles whose hourly views rise and fall together (computed in Spark)."""
import pandas as pd
from pyspark.sql import functions as F

from config import SILVER
from spark_session import get_spark


def related(title, edition, k=10, min_points=12, min_views=20, cross_edition=False):
    """Top-k articles whose hourly view series correlate best with `title`.

    min_points: a series needs this many hours in common with the target
    (a correlation over 3 points means nothing). min_views drops tiny articles.
    cross_edition=True also compares with other editions.
    """
    spark = get_spark("related")
    hourly = spark.read.parquet(SILVER + "/hourly_views")
    # one number per (edition, title, hour): desktop + mobile together
    hourly = hourly.withColumn("t", F.datediff("date", F.lit("2000-01-01")) * 24 + F.col("hour"))
    series = hourly.groupBy("edition", "title", "t").agg(F.sum("views").alias("v"))

    target = series.filter((F.col("edition") == edition) & (F.col("title") == title))
    if target.limit(1).count() == 0:
        print(f"No hourly data for {edition}:{title}")
        return pd.DataFrame(columns=["edition", "title", "corr", "n_hours", "views"])
    target = target.select("t", F.col("v").alias("v0"))

    others = series.filter(~((F.col("edition") == edition) & (F.col("title") == title)))
    if not cross_edition:
        others = others.filter(F.col("edition") == edition)
    # hours where the other article has no row had 0 views, but we only see rows >0:
    # compare on the hours both appear (documented limit of this approach)
    joined = others.join(target, "t")
    result = (joined.groupBy("edition", "title")
              .agg(F.corr("v", "v0").alias("corr"),
                   F.count("*").alias("n_hours"),
                   F.sum("v").alias("views"))
              .filter((F.col("n_hours") >= min_points) & (F.col("views") >= min_views))
              .filter(F.col("corr").isNotNull())
              .orderBy(F.desc("corr"))
              .limit(k))
    return result.toPandas()
