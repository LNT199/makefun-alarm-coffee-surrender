#!/usr/bin/env python3
"""Write a one-line alarm-clock review to /output/entry.txt."""

import os

ENTRY = "★★★★★ Three 6:47s through the wall and my neighbor now leaves coffee at my door, in surrender."


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"Entry must be 1-140 characters, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
