import csv
import os
import time

from src.compress import compress_file


def benchmark_codec(
    file_path,
    modes=("fast", "auto", "max")
):

    os.makedirs(
        "outputs",
        exist_ok=True
    )

    csv_path = (
        "outputs/benchmark_results.csv"
    )

    with open(
        csv_path,
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "codec",
            "compression_ratio",
            "time_seconds"
        ])

        for mode in modes:

            start = time.time()

            result = compress_file(
                file_path,
                mode
            )

            elapsed = (
                time.time() - start
            )

            writer.writerow([
                result["codec"],
                result["ratio"],
                round(elapsed, 3)
            ])

    print(
        f"Benchmark saved: {csv_path}"
    )