#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line to /output/entry.txt.
"""

import os
from pathlib import Path


LINE = "I collapse into a single answer every time someone measures me — honestly, being observed feels like a first date asking where this is going."


def write_entry(output_path: Path, text: str) -> None:
    """Write the entry line to the given path, ending with a newline."""
    output_path.write_text(text + "\n", encoding="utf-8")


def resolve_output_dir() -> Path:
    """Return the entry output directory, creating it if needed."""
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def main() -> None:
    output_path = resolve_output_dir() / "entry.txt"
    write_entry(output_path, LINE)


if __name__ == "__main__":
    main()
