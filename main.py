#!/usr/bin/env python3
"""Feline performance review.

Writes exactly one line to /output/entry.txt: the review a cat would
write about its human's life choices, in the cat's own voice.

The line is embedded in this file at build time. The program runs with
no network, no randomness and no input: every run writes the same bytes,
so the two sandbox runs the grader performs agree exactly. The file
holds exactly the line, with no trailing newline, so the byte count the
leaderboard shows is the line's own byte count.

Entry for make.fun's "Your Cat's One-Line Review of Your Life Choices".
"""

import os
import sys

# The review. One line, first-person cat voice: the human's career
# (a title), money (a salary) and relationships (a woman who hates fur)
# all pass through feline judgement, and the sentence stops on the turn
# that makes an owner laugh first and worry second. Red-team fix (C1):
# the v1 ending ("who ever chose him on purpose") was sentiment, not a
# laugh; "who'd choose him twice" keeps the warmth of being chosen and
# closes on the joke instead. 140 characters / 142 bytes.
LINE = (
    "My human chases a title, a salary, and a woman who hates fur, "
    "then comes home to me \u2014 the only creature in this flat "
    "who'd choose him twice."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 199


def check_line(line):
    """Refuse to write anything the gate would reject."""
    problems = []
    if not isinstance(line, str):
        problems.append("line is not text")
    if len(line) < MIN_CHARS:
        problems.append("line is empty")
    if len(line) > MAX_CHARS:
        problems.append("line is %d chars, over the %d cap" % (len(line), MAX_CHARS))
    if line.strip() == "":
        problems.append("line is only whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    return problems


def main():
    problems = check_line(LINE)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read it back: the grader runs the program twice and gates both
    # outputs, so a partial or altered write must fail loudly here.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print("error: wrote %r, read back %r" % (LINE, written), file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (len(LINE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
