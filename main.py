#!/usr/bin/env python3
"""Texts From Your Future Self — make.fun entry.

Writes one funny text message from the writer's future self to
/output/entry.txt (UTF-8, under 200 characters).
"""

import os

ENTRY = "Be nice to the neighbour's annoying kid. He grows up to be my dentist and he remembers everything."


def main() -> None:
    # Entry text, reproduced fresh in this session:
    # "Be nice to the neighbour's annoying kid. He grows up to be my dentist and he remembers everything."
    if not ENTRY or len(ENTRY) >= 200:
        raise ValueError("entry must be non-empty and under 200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
