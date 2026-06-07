import argparse

from src.compress import compress_file

from src.verify import (
    decompress_file,
    verify_manifest
)

from src.benchmark import benchmark_codec

from src.visualizer import (
    create_benchmark_chart
)


def main():

    parser = argparse.ArgumentParser()

    sub = parser.add_subparsers(
        dest="command"
    )

    # -------------------------
    # COMPRESS
    # -------------------------

    compress_cmd = sub.add_parser(
        "compress"
    )

    compress_cmd.add_argument(
        "path"
    )

    compress_cmd.add_argument(
        "--mode",
        default="auto",
        choices=[
            "auto",
            "fast",
            "max"
        ]
    )

    # -------------------------
    # DECOMPRESS
    # -------------------------

    decompress_cmd = sub.add_parser(
        "decompress"
    )

    decompress_cmd.add_argument(
        "path"
    )

    # -------------------------
    # VERIFY
    # -------------------------

    verify_cmd = sub.add_parser(
        "verify"
    )

    verify_cmd.add_argument(
        "manifest"
    )

    # -------------------------
    # BENCHMARK
    # -------------------------

    benchmark_cmd = sub.add_parser(
        "benchmark"
    )

    benchmark_cmd.add_argument(
        "path"
    )

    args = parser.parse_args()

    # -------------------------
    # COMPRESS
    # -------------------------

    if args.command == "compress":

        result = compress_file(
            args.path,
            args.mode
        )

        print("\nCompression Complete\n")

        for k, v in result.items():
            print(f"{k}: {v}")

    # -------------------------
    # DECOMPRESS
    # -------------------------

    elif args.command == "decompress":

        output = decompress_file(
            args.path
        )

        print(
            f"\nDecompressed: {output}"
        )

    # -------------------------
    # VERIFY
    # -------------------------

    elif args.command == "verify":

        result = verify_manifest(
            args.manifest
        )

        if result:

            print(
                "\nVerification Passed"
            )

        else:

            print(
                "\nVerification Failed"
            )

    # -------------------------
    # BENCHMARK
    # -------------------------

    elif args.command == "benchmark":

        benchmark_codec(
            args.path
        )

        create_benchmark_chart()

        print(
            "\nBenchmark Complete"
        )

    else:

        parser.print_help()


if __name__ == "__main__":
    main()