from ingestion.ingest_csv import load_csv

from transformation.parquet_converter import ParquetConverter

from config import *

def main():

    df = load_csv()

    df = df.repartition(16)

    converter = ParquetConverter(df)

    converter.write_snappy(SNAPPY_PATH)

    converter.write_gzip(GZIP_PATH)

    converter.write_uncompressed(UNCOMPRESSED_PATH)

if __name__ == "__main__":

    main()