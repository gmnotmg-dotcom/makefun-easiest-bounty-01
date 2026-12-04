#!/usr/bin/env python3
"""Entry for make.fun bounty "The Easiest Bounty in the World".

Writes exactly one word to /output/entry.txt, deterministically.
The word: syzygy — the alignment of three celestial bodies in a
straight line. Three y's, one breath, strange and beautiful at once:
it lands through strangeness and power, needs no explanation, and is
not the obvious first word anyone reaches for.
"""

import os

WORD = "syzygy"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard: the entry must be exactly one word, nothing else.
    assert WORD and not any(ch.isspace() for ch in WORD), "entry must be one word"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Verify: read back and confirm the file holds exactly the word.
    with open(OUTPUT_PATH, "rb") as f:
        assert f.read() == WORD.encode("utf-8"), "entry.txt mismatch"


if __name__ == "__main__":
    main()
