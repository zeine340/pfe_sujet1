from pyspark.sql import SparkSession

from config import APP_NAME, MASTER


def create_spark():

    spark = (
        SparkSession.builder
        .appName(APP_NAME)
        .master(MASTER)

        # Performance
        .config(
            "spark.sql.parquet.filterPushdown",
            "true"
        )

        .config(
            "spark.sql.parquet.enableVectorizedReader",
            "true"
        )

        .config(
            "spark.sql.shuffle.partitions",
            "8"
        )

        .config(
            "spark.sql.adaptive.enabled",
            "true"
        )

        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")

    return spark