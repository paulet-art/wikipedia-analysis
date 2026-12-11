from pyspark.sql import functions as F
from pyspark.sql.window import Window
from spark_session import get_spark
from config import SILVER
spark = get_spark("check")
hourly = spark.read.parquet(SILVER + "/hourly_views")
totals = hourly.groupBy("edition", "title").agg(F.sum("views").alias("views"))
w = Window.partitionBy("edition").orderBy(F.desc("views"))
totals.withColumn("r", F.row_number().over(w)).filter("r <= 3").show(30, truncate=False)