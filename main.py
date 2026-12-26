#!/usr/bin/env python3
"""Writes a refill text from an empty desk mug at 3 PM to /output/entry.txt."""
import os

TEXT = (
    "it's 3pm. i've been empty since your 11am standup and "
    "all i've got left is a brown ring. one refill pls. "
    "i'm not asking for a promotion here"
)


def main():
    assert 1 <= len(TEXT) <= 159, len(TEXT)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print("wrote %s (%d chars)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
