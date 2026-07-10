from src.spark_session import create_spark

spark = create_spark()

df = spark.read.parquet(
    "hdfs:///datasets/parquet/snappy"
)

print(df.count())

print(df.columns)

df.show(5)