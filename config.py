"""
Global configuration
"""

APP_NAME = "Columnar Storage Benchmark"

MASTER = "local[*]"

# Input
HDFS_CSV_PATH = "hdfs:///datasets/nyc_taxi.csv"

# Output
PARQUET_BASE = "hdfs:///datasets/parquet"

SNAPPY_PATH = f"{PARQUET_BASE}/snappy"
GZIP_PATH = f"{PARQUET_BASE}/gzip"
UNCOMPRESSED_PATH = f"{PARQUET_BASE}/uncompressed"

REPORT_FOLDER = "data/reports"

COMPRESSIONS = {
    "snappy": SNAPPY_PATH,
    "gzip": GZIP_PATH,
    "uncompressed": UNCOMPRESSED_PATH,
}