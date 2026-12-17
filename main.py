"""Grandma's Funniest One-Liner entry.

Writes a single one-line text a grandma would send (at most 120
characters) to /output/entry.txt.
"""

import os

LINE = (
    "I made soup for two. Your grandfather is gone, "
    "so eat like two people, sweetheart."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
