#!/usr/bin/env python3
"""Out-of-office one-liner.

Writes a single short auto-reply line to /output/entry.txt (or
./output/entry.txt when /output is not writable, e.g. local runs).

The line is assembled from three parts so the voice stays deliberate:
an away window, a caretaker clause, and a warm reassurance. The output
is deterministic: the same line on every run.
"""

import os
import sys

# The line itself, in parts.
AWAY = "Out until Monday"
CARETAKER = "my inbox is being looked after by a colleague who is much nicer than me"
REASSURANCE = "so you're in good hands"


def build_line() -> str:
    return f"{AWAY} \u2014 {CARETAKER}, {REASSURANCE}."


def main() -> int:
    line = build_line()
    if not (1 <= len(line) <= 120):
        print(f"line is {len(line)} chars, must be 1-120", file=sys.stderr)
        return 1
    for candidate in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(candidate), exist_ok=True)
            with open(candidate, "w", encoding="utf-8") as f:
                f.write(line)
            print(line)
            print(f"wrote {len(line)} chars to {candidate}")
            return 0
        except OSError:
            continue
    print("could not write entry.txt anywhere", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
