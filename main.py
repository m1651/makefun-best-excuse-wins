#!/usr/bin/env python3
"""Best Excuse Wins — one killer excuse line for a missed deadline.

The program writes a single sentence to /output/entry.txt.
"""

import os

EXCUSE = (
    "I missed the deadline because my laptop began its update at 4:59, "
    "and I don't negotiate with machines holding my files hostage."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
