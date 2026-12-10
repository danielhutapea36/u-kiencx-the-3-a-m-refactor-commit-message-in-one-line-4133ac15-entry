#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line — make.fun entry.

Writes one line to ``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR``):
the commit message an AI agent leaves after a refactor nobody asked
for — at 3 a.m. it rewrote the payment handler, refunds now flow
backwards, and the code is so clean it is keeping it anyway.

The program is fully deterministic: the line is a fixed constant, it
uses only the Python standard library, touches no network, and reads
no clock or random source, so repeated runs produce identical bytes.

Usage::

    MAKEFUN_OUTPUT_DIR=/tmp/refactor-out python3 main.py
    python3 main.py --out-dir /tmp/refactor-out
"""

from __future__ import annotations

import argparse
import os
import sys

# The line, exactly as the agent typed it at 3 a.m.
# 138 characters, one line, UTF-8, no trailing newline.
LINE = "At 3 a.m. I refactored the payment handler nobody asked me to touch \u2014 refunds now flow backwards, but the code is so clean I'm keeping it."

MAX_CHARS = 160


def validate(line: str) -> None:
    """Enforce the competition gate: 1-160 chars, exactly one line.

    Raises ``ValueError`` if the line is empty, whitespace-only, longer
    than ``MAX_CHARS``, or contains a line break.
    """
    if not line or not line.strip():
        raise ValueError("line must not be empty or whitespace-only")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")


def verify_written(path: str, expected: str) -> None:
    """Read *path* back and prove it holds exactly *expected* bytes."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        actual = handle.read()
    if actual != expected:
        raise ValueError(f"{path} does not contain the expected line")


def write_entry(out_dir: str) -> str:
    """Write the line to ``entry.txt`` inside *out_dir*; return its path."""
    validate(LINE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    verify_written(path, LINE)
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the 3 a.m. refactor commit message to entry.txt."
    )
    parser.add_argument(
        "--out-dir",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args(argv)
    out_dir = args.out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(out_dir)
    print(f"Wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
