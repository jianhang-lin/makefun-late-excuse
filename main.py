#!/usr/bin/env python3
"""Write this entry's one line to /output/entry.txt and print it."""
import os

ENTRY = "Sorry I'm late — the elevator stopped on every floor like it was collecting gossip, and I was too polite to get out and run."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must fit the one-line cap"
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "entry stays one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
