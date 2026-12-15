#!/usr/bin/env python3
"""Write a one-line excuse for missing a 9 AM call to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, missed the 9 AM call — locked myself out in pajamas on a "
    "trash run, climbed in the kitchen window."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
