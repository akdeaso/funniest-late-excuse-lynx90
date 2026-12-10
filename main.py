#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry I'm late — Mrs. Chen's escaped parrot perched on my scooter "
    "mirror, gave the street directions to my house, then argued with "
    "a taxi driver who suggested a shortcut."
)


def validate(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    return text


def main() -> int:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
