from src.spark_session import create_spark

from config import HDFS_CSV_PATH


def load_csv():

    spark = create_spark()

    df = (
        spark.read

        .option("header", True)

        .option("inferSchema", True)

        .csv(HDFS_CSV_PATH)
    )

    df.cache()

    print("Rows")

    print(df.count())

    print("Columns")

    print(len(df.columns))

    df.printSchema()

    return df


if __name__ == "__main__":

    load_csv()