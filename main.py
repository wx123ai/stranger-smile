#!/usr/bin/env python3
"""Write one sentence that would make a complete stranger smile.

Writes the sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only: no network, no clock, no randomness, so two
runs are byte-identical.
"""
import os
from pathlib import Path

SENTENCE = (
    "You look like someone who has survived a hundred hard days and still "
    "showed up kind today \u2014 thank you for making the world a little "
    "softer just by being in it."
)


def main():
    if not 1 <= len(SENTENCE) <= 280 or "\n" in SENTENCE:
        raise SystemExit("entry must be one line of 1-280 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(SENTENCE, encoding="utf-8")
    # Read back and verify: the file on disk must be exactly the sentence.
    if target.read_text(encoding="utf-8") != SENTENCE:
        raise SystemExit("entry.txt read-back mismatch")
    print(SENTENCE)


if __name__ == "__main__":
    main()
