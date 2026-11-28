"""Worst-line entry: emit one AI pickup line to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line is baked into this file on purpose: the entry is a single fixed
string, and the program's only job is to write it out verbatim and prove
that what landed on disk is exactly that string.
"""

import os
import sys

LINE = "Hello. I have analyzed 4,000 of your photos and calculated a 97.3% chance we are compatible. Please confirm so I can stop watching."


def fail(message):
    """Report a problem on stderr and exit non-zero, loudly."""
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(target, 0o644)
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        fail("verification failed: entry.txt does not hold exactly the entry line")
    if not 1 <= len(written) <= 140:
        fail("verification failed: entry line must be 1-140 characters")
    print("wrote " + target + " (" + str(len(written)) + " characters)")


if __name__ == "__main__":
    main()
