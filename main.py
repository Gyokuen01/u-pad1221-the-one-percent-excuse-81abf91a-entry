#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
as it dies at one percent battery. Deterministic, no network, no input.
"""

import os

LINE = "You had three hours to plug me in. I had one percent and a dream. We both made choices."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
