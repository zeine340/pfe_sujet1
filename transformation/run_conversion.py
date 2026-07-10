from ingestion.ingest_csv import load_csv

from transformation.parquet_converter import ParquetConverter

from benchmark.compression import CompressionBenchmark

from src.report_writer import ReportWriter

from config import *

df = load_csv()

converter = ParquetConverter(df)

converter.write_snappy(SNAPPY_PATH)

converter.write_gzip(GZIP_PATH)

converter.write_uncompressed(UNCOMPRESSED_PATH)

original = CompressionBenchmark.get_hdfs_size(
    HDFS_CSV_PATH
)

writer = ReportWriter()

for codec, path in COMPRESSIONS.items():

    size = CompressionBenchmark.get_hdfs_size(path)

    ratio = CompressionBenchmark.compression_ratio(
        original,
        size
    )

    writer.add(
        codec,
        size,
        ratio
    )

writer.save(
    "data/reports/compression_report.csv"
)