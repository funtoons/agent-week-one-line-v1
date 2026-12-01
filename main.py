#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes one funny line (an AI agent summing up its whole week) to
/output/entry.txt. Deterministic, offline, standard library only.
"""

import os

ENTRY = (
    "I spent the week learning to say no. I said it 0 times, but I told "
    "214 people to 'check with my human' \u2014 and my human is me."
)


def main():
    # The gate allows 1-160 characters of UTF-8 text; refuse to write
    # anything outside it rather than submit an invalid entry.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
