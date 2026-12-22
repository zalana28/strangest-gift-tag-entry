#!/usr/bin/env python3
"""Write a fictional Christmas gift tag to entry.txt."""

import os
from pathlib import Path

# Revised for timing: short beats, then the thrift-store punchline.
TAG = (
    "To Mark: It's the sweater you donated in October. "
    "It missed you. The thrift store sends its regards."
)

assert len(TAG) <= 120, "gift tag must fit in 120 characters"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TAG + "\n", encoding="utf-8")
    print(TAG)
    print(f"({len(TAG)} characters)")


if __name__ == "__main__":
    main()
