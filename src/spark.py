import time
from turtle import title
from urllib.parse import unquote
from pyspark.sql import functions as F
from pyspark.sql.window import Window
from pyspark.sql.types import StringType
from config import DOMAINS, MAIN_PAGES, RAW_SHARED, SILVER, GOLD, MIN_VIEWS, MAX_HOUR_SHARE
from spark_session import get_spark, log_time, folder_size_mb
spark = get_spark("stage2")

start = time.time()
lines = spark.read.text(RAW_SHARED) 
lines = lines.withColumn("file", F.input_file_name()) 
parts = F.split(F.col("value"), " ")
views = lines.select(
    parts.getItem(0).alias("domain"),
    parts.getItem(1).alias("title"),
    parts.getItem(2).cast("int").alias("views"),
    F.regexp_extract("file", r"pageviews-(\d{8})-\d{2}", 1).alias("day"),
    F.regexp_extract("file", r"pageviews-\d{8}-(\d{2})", 1).cast("int").alias("hour"),
)

views = views.filter(F.col("domain").isin(DOMAINS))
views = views.withColumn("date", F.to_date("day", "yyyyMMdd")).drop("day")
views = views.withColumn(
"device", F.when(F.col("domain").endswith(".m"), "mobile").otherwise("desktop"))
views = views.withColumn("edition", F.regexp_replace("domain", r"\.m$", ""))

def decode_title(title):
    if title is None:
       return None
    return unquote(title)

decode_udf = F.udf(decode_title, StringType())
views = views.withColumn("title", decode_udf("title"))

views = views.filter(~F.col("title").contains(":")) 
views = views.filter(F.col("title") != "-")
main_list = list(MAIN_PAGES.values()) + ["Main_Page"]
views = views.filter(~F.col("title").isin(main_list))
views = views.select("date", "hour", "edition", "device", "title", "views")
views.write.mode("overwrite").partitionBy("date", "edition").parquet(SILVER + "/hourly_views")
log_time("2.1 read+clean+write hourly parquet", time.time() - start)
print("Raw files (all languages):", folder_size_mb(RAW_SHARED), "MB")
print("Parquet (our editions) :", folder_size_mb(SILVER + "/hourly_views"), "MB")

start = time.time()
hourly = spark.read.parquet(SILVER + "/hourly_views")
hourly.cache()
daily = hourly.groupBy("edition", "date", "title").agg(F.sum("views").alias("views"))

first_day = daily.agg(F.min("date")).collect()[0][0]
daily = daily.withColumn("day_n", F.datediff("date", F.lit(first_day)))

w = Window.partitionBy("edition", "title").orderBy("day_n").rangeBetween(-3, -1)
daily = daily.withColumn("prev3_sum", F.sum("views").over(w))
daily = daily.fillna(0, subset=["prev3_sum"])
daily = daily.withColumn("prev3_avg", F.col("prev3_sum") / 3)
daily = daily.withColumn("score", F.col("views") / (F.col("prev3_avg") + 1)) 
trend = daily.filter((F.col("day_n") >= 3) & (F.col("views") >= MIN_VIEWS))

per_hour = hourly.groupBy("edition", "date", "title", "hour").agg(F.sum("views").alias("v")
)
spike = per_hour.groupBy("edition", "date", "title").agg(F.max("v").alias("max_hour"))
trend = trend.join(spike, ["edition", "date", "title"], "left")
trend = trend.withColumn("max_hour_share", F.col("max_hour") / F.col("views"))
trend = trend.filter(F.col("max_hour_share") <= MAX_HOUR_SHARE)

w2 = Window.partitionBy("edition", "date").orderBy(F.desc("score"))
top = trend.withColumn("rank", F.row_number().over(w2)).filter(F.col("rank") <= 20)
top = top.select("edition", "date", "rank", "title", "views", "prev3_avg", "score", "max_hour_share")
top.explain() # copy this query plan into your report
top.write.mode("overwrite").parquet(GOLD + "/top20")
log_time("2.2-2.5 daily + trending + top20", time.time() - start)

weekly = daily.groupBy("edition", "title").agg(F.sum("views").alias("week_views"))
w3 = Window.partitionBy("edition").orderBy(F.desc("week_views"))
most_read = weekly.withColumn("rank", F.row_number().over(w3)).filter(F.col("rank") <= 30)
most_read.write.mode("overwrite").parquet(GOLD + "/most_read")

start = time.time()
by_hour = hourly.groupBy("edition", "hour").agg(F.sum("views").alias("views"))
w4 = Window.partitionBy("edition")
by_hour = by_hour.withColumn("share", F.col("views") / F.sum("views").over(w4))
by_hour.write.mode("overwrite").parquet(GOLD + "/hour_share")
log_time("2.7 hour of day share", time.time() - start)
print("Spark UI: open http://localhost:4040 and take screenshots (Jobs, Stages, SQL).")
input("Press Enter to finish...")
spark.stop()
