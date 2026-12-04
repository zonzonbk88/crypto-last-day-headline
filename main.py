#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline (one line) to /output/entry.txt.
Device: a mock newspaper obituary — the death notice's "in lieu of
flowers" line is swapped for crypto's seed phrase.
"""
import os

HEADLINE = "Crypto Dies at 17; Family Requests That in Lieu of Flowers, You Send Seed Phrases"


def verify_length():
    """Guard the one-line limit: the headline must stay 81 chars."""
    assert len(HEADLINE) == 81, f"headline is {len(HEADLINE)} chars, expected 81"


def main():
    verify_length()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
