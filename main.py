#!/usr/bin/env python3
"""Writes the funniest one-sentence New Year's Day out-of-office reply."""

import os

LINE = (
    "Thanks for your email — I'm out celebrating New Year's Day and will reply "
    "next year, which sounds dramatic but is technically tomorrow."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
