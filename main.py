#!/usr/bin/env python3
"""The Internet in One Word — make.fun entry.

Writes a single word, 1-30 characters, to /output/entry.txt.
Deterministic, no network, no secrets, no dependencies.
"""

import os

ENTRY = "tabalanche"


def main() -> None:
    assert 1 <= len(ENTRY) <= 30, f"entry is {len(ENTRY)} chars, limit 1-30"
    assert ENTRY.isalpha(), "entry must be a single word"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
