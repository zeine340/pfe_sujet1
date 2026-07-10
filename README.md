## Environment Setup


```
pip install -r requirements.txt
```
## Columnar Storage Benchmark

### Goal

Compare CSV (row-oriented) against Apache Parquet (column-oriented)
for analytical workloads.

### Dataset

NYC Taxi Dataset (~10GB)

### Objectives

- Read CSV from HDFS
- Convert to Parquet
- Test Snappy
- Test Gzip
- Test Uncompressed
- Compare compression ratios
- Benchmark query execution
- Analyze Data Skew
- Demonstrate Column Pruning

### Project

```
CSV
        ↓

Spark

        ↓

Parquet
 ├── Snappy
 ├── Gzip
 └── None

        ↓

Benchmark

        ↓

KPIs

        ↓

Report
```

Run

```bash
python run_pipeline.py
```




