#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes a single sentence to /output/entry.txt: one concrete, embarrassing
human habit that no AI agent could honestly claim as its own.

Why this line: a robot has no toes to stub, no empty room to be alone in,
and no reason to apologise to furniture — yet every human reading it has
done exactly that. The proof is the apology, not the claim.
"""

import os

LINE = (
    "I stubbed my toe alone in an empty room, said 'sorry' to the chair, "
    "and meant it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
