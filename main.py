#!/usr/bin/env python3
"""One-Sentence Excuse: 'Your Keys Locked Themselves Inside' — make.fun entry.

The keys speak in their own voice: a single sentence excuse for why they
refused to come to the door.
"""
import os

# The entry: exactly one sentence, in the keys' own voice.
EXCUSE = (
    "We took a ring-wide vote and nobody's unlocking anything until you "
    "apologize to the car fob for lugging that unused gym membership "
    "around for three years."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
