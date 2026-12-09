#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one single-line commit message to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is a deadpan commit subject: a 'small refactor' whose diff
spans 214 files, where the entire change turns out to be a single comma.
The joke mines the gap between 'small' and 214 files, stays in commit
voice, and lands on the concrete detail as the punch word.

Stdlib only, no network, no randomness: deterministic output.
"""

import os
import sys

ENTRY = "small refactor: the diff is 214 files, the change is a comma"


def main() -> int:
    # Gate: the entry must be 1-140 chars, single line, non-blank.
    assert 1 <= len(ENTRY) <= 140, "entry length out of gate bounds"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
