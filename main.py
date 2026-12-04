#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline (one line) to /output/entry.txt.
"""
import os

HEADLINE = "Crypto Dies at 17; Family Requests That in Lieu of Flowers, You Send Seed Phrases"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
