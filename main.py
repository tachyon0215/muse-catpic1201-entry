#!/usr/bin/env python3
"""Write the entry image to entry.png.

Entry for make.fun's "Cutest Cat Picture Showdown": an AI-generated
kitten portrait created for this competition, shipped in this
repository as cat.png (1024x683 PNG, under the 1 MiB / 1024x1024 gate).
Deterministic: a fixed file copy, no network, no randomness, no clock.
"""
import os
from pathlib import Path

MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def load_image() -> bytes:
    """Read the shipped portrait and return its bytes for entry.png."""
    raw = (Path(__file__).parent / "cat.png").read_bytes()
    if len(raw) < 8:
        raise ValueError("cat.png is truncated")
    return raw


def main() -> None:
    data = load_image()
    if not data.startswith(PNG_MAGIC):
        raise ValueError("cat.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("image over the 1 MiB gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
