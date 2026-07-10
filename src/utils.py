import os

import time


def timer(function):

    def wrapper(*args, **kwargs):

        start = time.perf_counter()

        result = function(*args, **kwargs)

        end = time.perf_counter()

        print(
            f"{function.__name__} took "
            f"{end-start:.2f} seconds"
        )

        return result

    return wrapper


def get_size(path):

    total = 0

    for root, _, files in os.walk(path):

        for f in files:

            total += os.path.getsize(
                os.path.join(root, f)
            )

    return total


def bytes_to_gb(size):

    return size / (1024 ** 3)