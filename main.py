#!/usr/bin/env python3
"""The mailman lives: a one-line text a dog would send its human."""

import os
from pathlib import Path

ENTRY = (
    "hi. the bowl is empty. i checked twice and sat by it for drama. "
    "also the mailman lives. bring snacks and we forget both."
)
MAX_CHARS = 160


def validate(entry: str) -> str:
    """Enforce the bounty rules: one line, at most 160 characters."""
    if "\n" in entry or not entry.strip():
        raise ValueError("entry must be a single non-empty line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
