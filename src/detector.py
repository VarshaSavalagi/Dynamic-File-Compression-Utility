import mimetypes
import math
from collections import Counter


def guess_mime(path):
    mime, _ = mimetypes.guess_type(path)
    return mime or "application/octet-stream"


def sample_stats(path, sample_size=1024 * 256):
    with open(path, "rb") as f:
        data = f.read(sample_size)

    if not data:
        return {
            "entropy": 0,
            "text_ratio": 0,
            "newlines": 0
        }

    total = len(data)
    freq = Counter(data)

    entropy = -sum(
        (count / total) * math.log2(count / total)
        for count in freq.values()
    )

    text_ratio = sum(
        32 <= b <= 126 or b in (9, 10, 13)
        for b in data
    ) / total

    return {
        "entropy": round(entropy, 3),
        "text_ratio": round(text_ratio, 3),
        "newlines": data.count(b"\n")
    }


def analyze_file(path):
    return {
        "mime": guess_mime(path),
        "stats": sample_stats(path)
    }