import subprocess


def hdfs_ls(path):

    cmd = [
        "hdfs",
        "dfs",
        "-ls",
        path
    ]

    return subprocess.run(
        cmd,
        capture_output=True,
        text=True
    )


def hdfs_du(path):

    cmd = [
        "hdfs",
        "dfs",
        "-du",
        "-s",
        path
    ]

    return subprocess.run(
        cmd,
        capture_output=True,
        text=True
    )


def hdfs_count(path):

    cmd = [
        "hdfs",
        "dfs",
        "-count",
        path
    ]

    return subprocess.run(
        cmd,
        capture_output=True,
        text=True
    )