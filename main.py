#!/usr/bin/env python3
"""Write the strangest Christmas gift tag to entry.txt."""

import os
from pathlib import Path

TAG = (
    "TO: The Cat FROM: The Ornaments — We forgive you. "
    "Inside: one decoy bauble. The rest are armed."
)

assert len(TAG) <= 120, f"gift tag is {len(TAG)} chars, limit is 120"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TAG + "\n", encoding="utf-8")
    print(TAG)


if __name__ == "__main__":
    main()
