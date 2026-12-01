#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

One brutally honest changelog line for an everyday habit: the alarm
that gets snoozed six times before 7 a.m. Writes the release note
to /output/entry.txt and prints it to stdout.

Why this line: it is a real changelog shape (version, known issue,
verdict), it names exact numbers (6x, 7 a.m., 7:42) instead of vague
feelings, and the punch is the honest part — nothing is broken, the
snooze button works perfectly; the user is the bug.
"""

import os
import sys

ENTRY = (
    "v2.4.1 \u2014 Alarm snoozed 6x before 7 a.m. Known issue: user woke "
    "at 7:42, fully confident in a plan that never existed. "
    "Snooze button: working as intended."
)


def main() -> None:
    # One line only, no trailing newline: the gate counts 1-160 chars.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 160:
        print(f"entry is {len(text)} chars, must be 1-160", file=sys.stderr)
        sys.exit(1)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run without a harness /output dir: write next to main.py.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text)
    print(f"\n[{len(text)} chars]")


if __name__ == "__main__":
    main()
