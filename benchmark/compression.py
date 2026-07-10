from src.hdfs import hdfs_du


class CompressionBenchmark:

    @staticmethod
    def get_hdfs_size(path):

        result = hdfs_du(path)

        if result.returncode != 0:
            return 0

        size = int(result.stdout.split()[0])

        return size

    @staticmethod
    def compression_ratio(original, compressed):

        return original / compressed