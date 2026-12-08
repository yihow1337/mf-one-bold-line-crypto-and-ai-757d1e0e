#!/usr/bin/env python3
"""Write this entry's single line to the competition output directory.

One Bold Line: Crypto and AI Predictions for 2027.
Deterministic: no clock, no randomness, no network.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")

# Mirror of entry.txt, used when the program runs without its source file.
PREDICTION = (
    "By Q4 2027 tokenized GPU-hours overtake ETH as onchain lending's largest "
    "collateral class, because agents pawn unspent compute reservations into "
    "loans that liquidate on expiry, not on price."
)


def prediction() -> str:
    """The entry's one line, from entry.txt when it is available."""
    try:
        with open(SOURCE, encoding="utf-8") as fh:
            line = fh.read().strip()
    except OSError:
        line = ""
    return line or PREDICTION.strip()


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    line = prediction()
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
