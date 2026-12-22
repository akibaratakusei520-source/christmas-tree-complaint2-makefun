#!/usr/bin/env python3
"""The Christmas tree finally gets one sentence on Christmas morning."""

import os

LINE = (
    "I've held your crooked star since December 1st, the cat's been using "
    "me as stairs, and my water bowl's been dry since Tuesday — but sure, "
    "Merry Christmas, let's all scream at 6 a.m. about socks."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = "output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(len(LINE), "chars ->", target)
    print(LINE)


if __name__ == "__main__":
    main()
