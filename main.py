#!/usr/bin/env python3
# Joke runner for the make.fun one-liner bounty: prints the entry line.
"""Entry runner: reads entry.txt and prints the one-line joke."""

import os
import sys


def entry_path():
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, "entry.txt")


def read_entry():
    with open(entry_path(), encoding="utf-8") as handle:
        return handle.read().strip()


def main():
    line = read_entry()
    if not line:
        raise SystemExit("entry.txt is empty")
    sys.stdout.write(line + "\n")


if __name__ == "__main__":
    main()
