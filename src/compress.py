import gzip
import bz2
import lzma
import brotli
import zstandard as zstd

import os
import json
import hashlib

from pathlib import Path

from src.strategy import choose_strategy

from src.reporting import (
    save_compression_report,
    save_text_summary
)

from src.visualizer import (
    create_ratio_chart
)


def sha256_file(path):
    """
    Generate SHA256 hash of a file.
    """

    sha = hashlib.sha256()

    with open(path, "rb") as file:

        while True:

            chunk = file.read(1024 * 1024)

            if not chunk:
                break

            sha.update(chunk)

    return sha.hexdigest()


def compress_file(path, mode="auto"):
    """
    Compress a file using the selected strategy.
    """

    os.makedirs(
        "compressed_files",
        exist_ok=True
    )

    os.makedirs(
        "outputs",
        exist_ok=True
    )

    os.makedirs(
        "images",
        exist_ok=True
    )

    plan = choose_strategy(
        path,
        mode
    )

    input_path = Path(path)

    print("\n========== Compression Started ==========")
    print(f"File      : {input_path.name}")
    print(f"Codec     : {plan.codec}")
    print(f"Level     : {plan.level}")
    print("=========================================\n")

    # ------------------------------------
    # ZSTANDARD
    # ------------------------------------

    if plan.codec == "zstd":

        output = (
            f"compressed_files/{input_path.name}.zst"
        )

        compressor = zstd.ZstdCompressor(
            level=plan.level
        )

        with open(path, "rb") as fin:

            with open(output, "wb") as fout:

                compressor.copy_stream(
                    fin,
                    fout
                )

    # ------------------------------------
    # GZIP
    # ------------------------------------

    elif plan.codec == "gzip":

        output = (
            f"compressed_files/{input_path.name}.gz"
        )

        with open(path, "rb") as fin:

            with gzip.open(
                output,
                "wb",
                compresslevel=plan.level
            ) as fout:

                fout.write(
                    fin.read()
                )

    # ------------------------------------
    # BZ2
    # ------------------------------------

    elif plan.codec == "bz2":

        output = (
            f"compressed_files/{input_path.name}.bz2"
        )

        with open(path, "rb") as fin:

            with bz2.open(
                output,
                "wb"
            ) as fout:

                fout.write(
                    fin.read()
                )

    # ------------------------------------
    # BROTLI
    # ------------------------------------

    elif plan.codec == "brotli":

        output = (
            f"compressed_files/{input_path.name}.br"
        )

        with open(path, "rb") as fin:

            data = fin.read()

        compressed = brotli.compress(
            data
        )

        with open(output, "wb") as fout:

            fout.write(
                compressed
            )

    # ------------------------------------
    # LZMA
    # ------------------------------------

    else:

        output = (
            f"compressed_files/{input_path.name}.xz"
        )

        with open(path, "rb") as fin:

            with lzma.open(
                output,
                "wb"
            ) as fout:

                fout.write(
                    fin.read()
                )

    # ------------------------------------
    # Statistics
    # ------------------------------------

    original_size = os.path.getsize(
        path
    )

    compressed_size = os.path.getsize(
        output
    )

    compression_ratio = round(
        compressed_size /
        original_size,
        4
    )

    # ------------------------------------
    # Manifest
    # ------------------------------------

    manifest = {
        "source": path,
        "compressed": output,
        "codec": plan.codec,
        "compression_level": plan.level,
        "original_size": original_size,
        "compressed_size": compressed_size,
        "ratio": compression_ratio,
        "sha256": sha256_file(path)
    }

    manifest_path = (
        output +
        ".manifest.json"
    )

    with open(
        manifest_path,
        "w"
    ) as file:

        json.dump(
            manifest,
            file,
            indent=4
        )

    # ------------------------------------
    # Reports
    # ------------------------------------

    save_compression_report(
        manifest
    )

    save_text_summary(
        manifest
    )

    # ------------------------------------
    # Chart Generation
    # ------------------------------------

    try:

        create_ratio_chart(
            manifest
        )

        print(
            "Chart saved: images/compression_ratio.png"
        )

    except Exception as error:

        print(
            f"Chart generation failed: {error}"
        )

    # ------------------------------------
    # Console Output
    # ------------------------------------

    print(
        "Compression Successful\n"
    )

    print(
        f"Original Size   : {original_size} bytes"
    )

    print(
        f"Compressed Size : {compressed_size} bytes"
    )

    print(
        f"Ratio           : {compression_ratio}"
    )

    print("\nGenerated Files:")

    print(
        f"Compressed File : {output}"
    )

    print(
        f"Manifest File   : {manifest_path}"
    )

    print("\nReports Saved:")

    print(
        "outputs/compression_report.csv"
    )

    print(
        "outputs/compression_summary.txt"
    )

    print(
        "images/compression_ratio.png"
    )

    print(
        "\n=========================================\n"
    )

    return manifest