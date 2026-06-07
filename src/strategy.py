from dataclasses import dataclass
from src.detector import analyze_file


@dataclass
class CompressionPlan:
    codec: str
    level: int
    chunk_size: int


def choose_strategy(path, mode="auto"):

    if mode == "fast":
        return CompressionPlan(
            codec="zstd",
            level=3,
            chunk_size=1024 * 1024
        )

    if mode == "max":
        return CompressionPlan(
            codec="lzma",
            level=9,
            chunk_size=1024 * 1024
        )

    info = analyze_file(path)

    mime = info["mime"]
    stats = info["stats"]

    text_file = (
        stats["text_ratio"] > 0.7
    )

    if text_file:
        return CompressionPlan(
            codec="zstd",
            level=6,
            chunk_size=4 * 1024 * 1024
        )

    if mime.startswith("image/"):
        return CompressionPlan(
            codec="gzip",
            level=1,
            chunk_size=1024 * 1024
        )

    return CompressionPlan(
        codec="gzip",
        level=5,
        chunk_size=1024 * 1024
    )