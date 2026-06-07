import tarfile
import zstandard as zstd
from pathlib import Path


def compress_folder(folder_path, output_file=None):

    folder = Path(folder_path)

    if output_file is None:
        output_file = f"{folder.name}.tar.zst"

    compressor = zstd.ZstdCompressor(level=6)

    with open(output_file, "wb") as fout:

        with compressor.stream_writer(fout) as writer:

            with tarfile.open(
                mode="w|",
                fileobj=writer
            ) as tar:

                tar.add(
                    folder_path,
                    arcname=folder.name
                )

    return output_file