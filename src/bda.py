from pathlib import Path

from config import TIMEZONE


def spark(app="aims-bda-lab", memory="4g", shuffle_partitions=16):
    from pyspark.sql import SparkSession
    session = (
        SparkSession.builder.appName(app)
        .master("local[*]")
        .config("spark.driver.memory", memory)
        .config("spark.sql.shuffle.partitions", str(shuffle_partitions))
        .config("spark.sql.execution.arrow.pyspark.enabled", "true")
        .config("spark.ui.showConsoleProgress", "false")
        .config("spark.sql.session.timeZone", TIMEZONE)
        .getOrCreate()
    )
    session.sparkContext.setLogLevel("WARN")
    return session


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
