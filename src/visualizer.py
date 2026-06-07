import os
import pandas as pd
import matplotlib.pyplot as plt


def create_ratio_chart(manifest):

    os.makedirs(
        "images",
        exist_ok=True
    )

    labels = [
        "Original",
        "Compressed"
    ]

    values = [
        manifest["original_size"],
        manifest["compressed_size"]
    ]

    plt.figure(figsize=(6, 4))

    plt.bar(labels, values)

    plt.title(
        "Compression Size Comparison"
    )

    plt.ylabel("Bytes")

    plt.tight_layout()

    plt.savefig(
        "images/compression_ratio.png"
    )

    plt.close()


def create_benchmark_chart():

    csv_file = (
        "outputs/benchmark_results.csv"
    )

    if not os.path.exists(csv_file):
        return

    df = pd.read_csv(csv_file)

    plt.figure(figsize=(8, 5))

    plt.bar(
        df["codec"],
        df["compression_ratio"]
    )

    plt.title(
        "Codec Compression Ratio Comparison"
    )

    plt.ylabel(
        "Compression Ratio"
    )

    plt.tight_layout()

    plt.savefig(
        "images/benchmark_comparison.png"
    )

    plt.close()