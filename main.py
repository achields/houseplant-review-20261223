#!/usr/bin/env python3
"""Houseplant performance review: writes the entry to entry.txt.

Gate: UTF-8 text of 1-200 characters on one line. The program
validates the line against the gate, writes it into the output
directory, and verifies the bytes it reads back.
"""
import os
import sys
from pathlib import Path

LINE = (
    "Annual review \u2014 exceeds expectations in pep talks, needs "
    "improvement in watering (19 dry days, one guilt-flood, 40% "
    "yellow): keep plant, replace manager."
)
LIMIT = 200


def check(text: str) -> list[str]:
    problems = []
    if not 1 <= len(text) <= LIMIT:
        problems.append(f"length {len(text)} outside 1-{LIMIT}")
    if "\n" in text or "\r" in text:
        problems.append("not a single line")
    if not text.strip():
        problems.append("only white space")
    if "://" in text:
        problems.append("contains a link")
    return problems


def main() -> int:
    problems = check(LINE)
    if problems:
        raise SystemExit("gate check failed: " + "; ".join(problems))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    blob = (LINE + "\n").encode("utf-8")
    target.write_bytes(blob)
    if target.read_bytes() != blob:
        raise SystemExit("read-back mismatch")
    print(f"{len(LINE)}/{LIMIT} chars, {len(blob)} bytes -> {target}")
    print(LINE)
    print("verdict: keep plant, replace manager")
    return 0


if __name__ == "__main__":
    sys.exit(main())
