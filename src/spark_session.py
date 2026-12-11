import time
from pathlib import Path
from pyspark.sql import SparkSession

def get_spark(name, memory="6g"):

    spark = (
       SparkSession.builder
       .appName(name)
       .master("local[*]")
       .config("spark.driver.memory", memory)
       .config("spark.sql.session.timeZone", "UTC")
       .getOrCreate()
   )
    return spark

def log_time(step, seconds):

    print(step, "took", round(seconds, 1), "seconds")
    Path("reports").mkdir(exist_ok=True)
    with open("reports/timings.csv", "a") as f:
        f.write(step + "," + str(round(seconds, 1)) + "\n")

def folder_size_mb(folder):

    total = 0
    for p in Path(folder).rglob("*"):
        if p.is_file():
            total = total + p.stat().st_size
    return round(total / 1000000, 1)