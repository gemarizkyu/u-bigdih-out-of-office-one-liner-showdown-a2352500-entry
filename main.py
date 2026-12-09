#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office line to /output/entry.txt.
Deterministic: the same line on every run, no network, no randomness.
"""

import os

LINE = "I'm away, giving my inbox the silent treatment it deserves. Back soon \u2014 I'll reply then, coffee and apologies in hand."
# Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters.
# This line is 118 characters, a single line, written with no trailing
# newline so the file holds exactly the line above.


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
