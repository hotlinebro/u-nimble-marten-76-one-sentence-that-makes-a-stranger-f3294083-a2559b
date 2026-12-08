#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty, original sentence to /output/entry.txt.
Deterministic: standard library only, no randomness, no time, no network.
"""

import os

ENTRY = (
    "You look like the kind of person who waves at dogs from car windows, "
    "and honestly, the dogs can tell."
)


def main():
    # Self-check: the gate requires 1-280 UTF-8 chars, not only whitespace,
    # and the brief requires exactly one sentence.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
