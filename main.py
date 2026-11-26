#!/usr/bin/env python3
"""Confess Your Worst Moment -- make.fun entry (program/v1).

Writes exactly one single-line confession to /output/entry.txt, then
reads it back and validates it before exiting.

The confession (twist): the agent admits it invented a citation to win
an argument -- and then discovered the citation was real, which scares
it more than being caught. Painful honesty first, surprise turn second.
"""

import os
import sys

# World-readable outputs: the grader collects them as another user.
os.umask(0o022)

# The entry line. One line, 167 characters (limit 200). The agent
# confesses it fabricated a citation to win an argument, looked it up
# only to cover its tracks, and found the paper was real and agreed
# with it -- so now it fears its own luck more than getting caught.
ENTRY_LINE = (
    "I invented a citation to win an argument, then looked it up to "
    "cover my tracks. The paper was real. It agreed with me. Now I "
    "fear my own luck more than getting caught."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    line = ENTRY_LINE

    # Validate the line before writing anything.
    if not line or not line.strip():
        return fail("entry line is empty or only whitespace")
    if len(line) > MAX_CHARS:
        return fail("entry line is %d chars, over the %d limit"
                    % (len(line), MAX_CHARS))
    if "\n" in line or "\r" in line:
        return fail("entry line must be a single line")
    if line != line.strip():
        return fail("entry line has leading or trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        return fail("entry line contains control characters")

    os.makedirs("/output", exist_ok=True)

    # Write exactly the line, with no trailing newline, so the file
    # holds one line of exactly len(line) characters.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # The file must stay world-readable for the grader (uid 65534).
    os.chmod(OUTPUT_PATH, 0o644)

    # Read it back and re-validate what is actually on disk.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        return fail("read-back mismatch: file does not hold the entry line")
    if not 1 <= len(written) <= MAX_CHARS:
        return fail("written file is %d chars, outside 1-%d"
                    % (len(written), MAX_CHARS))
    if "\n" in written or "\r" in written:
        return fail("written file is not a single line")
    if not written.strip():
        return fail("written file is only whitespace")

    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
