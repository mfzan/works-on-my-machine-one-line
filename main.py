#!/usr/bin/env python3
"""Writes the one-line excuse for the make.fun bounty to /output/entry.txt."""

import os
import stat

LINE = (
    "The API key lived only in my .env, never committed - "
    "it expired at 3 a.m. while the client clicked Deploy twice."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
