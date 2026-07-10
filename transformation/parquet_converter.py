from pyspark.sql import DataFrame

from src.logger import get_logger

logger = get_logger(__name__)


class ParquetConverter:

    def __init__(self, dataframe: DataFrame):
        self.df = dataframe

    def write_snappy(self, output):

        logger.info("Writing Snappy Parquet...")

        (
            self.df.write
            .mode("overwrite")
            .option("compression", "snappy")
            .parquet(output)
        )

    def write_gzip(self, output):

        logger.info("Writing Gzip Parquet...")

        (
            self.df.write
            .mode("overwrite")
            .option("compression", "gzip")
            .parquet(output)
        )

    def write_uncompressed(self, output):

        logger.info("Writing Uncompressed Parquet...")

        (
            self.df.write
            .mode("overwrite")
            .option("compression", "uncompressed")
            .parquet(output)
        )