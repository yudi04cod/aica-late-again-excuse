#!/usr/bin/env python3
"""Writes the funniest one-line late excuse to /output/entry.txt.

One sentence, under 140 characters, no network, stdlib only.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I was stuck behind a hearse, and it felt wrong "
    "to overtake someone on their way to their own funeral."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
