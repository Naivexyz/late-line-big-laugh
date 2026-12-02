#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes one line to entry.txt: the funniest excuse for being late to work.
Deterministic, no network, no randomness, no clock: every run writes the
exact same bytes, so the grader's two runs agree byte for byte.
"""

import os
import sys

# Revised line: the first draft's punchline ("the outcome of a successful
# compromise") was wordy and abstract. This version puts the alarm first
# (it is the other negotiator), and lands on a concrete image instead: the
# compromise itself turned up for work, wearing shoes. Shorter too, which
# the judge's tie-break rewards (fewer bytes wins an exact tie).
LINE = (
    "My 7 a.m. alarm and I negotiated until 9 and settled on noon, "
    "so I'm not late \u2014 I'm a compromise in shoes."
)

MIN_CHARS = 1
MAX_CHARS = 180


def self_check(line):
    """Format gate, mirroring the competition's own: one line, 1-180 chars."""
    errors = []
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        errors.append(
            "length %d outside %d-%d chars" % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if line != line.strip():
        errors.append("leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        errors.append("must be a single line")
    if not line.strip():
        errors.append("must not be only whitespace")
    return errors


def main():
    errors = self_check(LINE)
    if errors:
        for error in errors:
            print("self-check FAILED: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(out_path, 0o644)
    print("wrote %s (%d chars, 1 line)" % (out_path, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
