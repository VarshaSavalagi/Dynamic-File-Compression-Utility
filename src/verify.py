import gzip
import bz2
import lzma
import brotli
import zstandard as zstd

import hashlib
import json
import os


def sha256_file(path):

    h = hashlib.sha256()

    with open(path, "rb") as f:

        while True:

            chunk = f.read(
                1024 * 1024
            )

            if not chunk:
                break

            h.update(chunk)

    return h.hexdigest()


def decompress_file(path):

    os.makedirs(
        "decompressed_files",
        exist_ok=True
    )

    filename = os.path.basename(path)

    if filename.endswith(".zst"):

        output = (
            "decompressed_files/"
            + filename[:-4]
        )

        dctx = zstd.ZstdDecompressor()

        with open(path, "rb") as fin:
            with open(output, "wb") as fout:
                dctx.copy_stream(
                    fin,
                    fout
                )

    elif filename.endswith(".gz"):

        output = (
            "decompressed_files/"
            + filename[:-3]
        )

        with gzip.open(
            path,
            "rb"
        ) as fin:
            with open(
                output,
                "wb"
            ) as fout:
                fout.write(fin.read())

    elif filename.endswith(".bz2"):

        output = (
            "decompressed_files/"
            + filename[:-4]
        )

        with bz2.open(
            path,
            "rb"
        ) as fin:
            with open(
                output,
                "wb"
            ) as fout:
                fout.write(fin.read())

    elif filename.endswith(".br"):

        output = (
            "decompressed_files/"
            + filename[:-3]
        )

        with open(path, "rb") as fin:
            data = brotli.decompress(
                fin.read()
            )

        with open(
            output,
            "wb"
        ) as fout:
            fout.write(data)

    else:

        output = (
            "decompressed_files/"
            + filename[:-3]
        )

        with lzma.open(
            path,
            "rb"
        ) as fin:
            with open(
                output,
                "wb"
            ) as fout:
                fout.write(fin.read())

    return output


def verify_manifest(manifest_path):

    with open(
        manifest_path,
        "r"
    ) as f:
        manifest = json.load(f)

    decompressed = decompress_file(
        manifest["compressed"]
    )

    current_hash = sha256_file(
        decompressed
    )

    return (
        current_hash ==
        manifest["sha256"]
    )