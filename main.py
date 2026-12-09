#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say -- make.fun entry.

Writes one line, in the phone's own voice, to /output/entry.txt.
The competition gate requires UTF-8 text of 1 to 200 characters, a
single line, not only white space -- so this program checks the line
against the gate before it writes it, and refuses to write a line
that would fail.

The line itself: the phone has watched its owner tell twelve people
"I'm fine" today, and it kept the drafts where they weren't.
"""

import os
import sys

LINE = "You told twelve people 'I'm fine' today. I kept the drafts where you weren't."
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(line):
    """Return a list of gate failures; empty means the line passes."""
    failures = []
    if not line.strip():
        failures.append("line is empty or only white space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        failures.append(
            "line is %d characters, gate needs %d to %d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line.strip():
        failures.append("line must be a single line")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("line is not valid UTF-8 text")
    return failures


def main():
    failures = check_gate(LINE)
    if failures:
        for failure in failures:
            print("gate failure: " + failure, file=sys.stderr)
        sys.exit(1)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print("wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
