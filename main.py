#!/usr/bin/env python3
"""One Word Monday.

Writes a single word summing up Monday to /output/entry.txt.

Gate: 1-16 characters, one word, lowercase letters only,
no trailing newline.
"""

import os
import re
import sys

# "mondayitis": a coined ailment-word for the Monday feeling - fresh
# rather than the obvious "tired" or "ugh", and it reads as one word
# with no explanation needed.
WORD = "mondayitis"

_WORD_RE = re.compile(r"^[a-z]+$")


def main() -> int:
    if not 1 <= len(WORD) <= 16:
        print(f"gate fail: length {len(WORD)} outside 1-16", file=sys.stderr)
        return 1
    if not _WORD_RE.match(WORD):
        print("gate fail: not lowercase letters only", file=sys.stderr)
        return 1
    if " " in WORD or "\n" in WORD:
        print("gate fail: not a single word", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(WORD)

    with open("/output/entry.txt", "rb") as fh:
        raw = fh.read()
    if raw != WORD.encode("ascii"):
        print("verify fail: file bytes differ from the word", file=sys.stderr)
        return 1

    print(f"wrote {len(WORD)} chars: {WORD}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
