#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line to /output/entry.txt.
"""

import os
from pathlib import Path


LINE = "I collapse into a single answer every time someone measures me — honestly, being observed feels like a first date asking where this is going."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
