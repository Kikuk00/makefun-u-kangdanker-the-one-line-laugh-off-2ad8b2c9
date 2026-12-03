#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes a single original one-liner to entry.txt.

The joke: a doctor's advice is obeyed in the most literal, useless way
possible -- the patient "fixes" the problem by moving it from the bed to
standing up, and the only thing that improves is his calves. Revised
from a longer first draft: the setup is tightened ("said no phone in
bed" instead of "told me to stop looking at my phone in bed"), the
dead-weight "my sleep hasn't improved" clause is cut to "my sleep's
the same", and the limp payoff verb "have" is replaced with the vivid
"ripped", so the punchline lands on a concrete image.
"""

import os
import sys

LINE = (
    "My doctor said no phone in bed, so now I scroll standing up "
    "\u2014 my sleep's the same, but my calves are ripped."
)

MAX_CHARS = 200


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")

    # Self-validation: one line, 1-200 characters, not only whitespace.
    if not LINE or not LINE.strip():
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            f"error: line is {len(LINE)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Verify what was actually written.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    lines = written.splitlines()
    if len(lines) != 1 or lines[0] != LINE:
        print("error: written file does not contain exactly the line", file=sys.stderr)
        return 1
    if not 1 <= len(lines[0]) <= MAX_CHARS:
        print("error: written line is out of the 1-200 character range", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)}-character line to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
