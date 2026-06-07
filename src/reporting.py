import csv
import os
from datetime import datetime


def save_compression_report(manifest):

    os.makedirs("outputs", exist_ok=True)

    csv_file = "outputs/compression_report.csv"

    file_exists = os.path.exists(csv_file)

    with open(csv_file, "a", newline="") as f:

        writer = csv.writer(f)

        if not file_exists:
            writer.writerow([
                "timestamp",
                "source_file",
                "codec",
                "original_size",
                "compressed_size",
                "compression_ratio"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            manifest["source"],
            manifest["codec"],
            manifest["original_size"],
            manifest["compressed_size"],
            manifest["ratio"]
        ])


def save_text_summary(manifest):

    os.makedirs("outputs", exist_ok=True)

    with open(
        "outputs/compression_summary.txt",
        "w"
    ) as f:

        f.write("DYNAMIC FILE COMPRESSION REPORT\n")
        f.write("=" * 40 + "\n\n")

        for key, value in manifest.items():
            f.write(f"{key}: {value}\n")