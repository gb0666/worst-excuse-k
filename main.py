#!/usr/bin/env python3
"""Entry program for make.fun: The Worst Excuse for Replying 'k'.

Writes the chosen one-line excuse to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Gate: UTF-8 text, 1-280
characters, not whitespace-only, one line only. The excuse is
one line, 123 characters — kept inside the 280-character gate.
Output is deterministic, no trailing newline.
"""
import os
import sys

ENTRY = ("My keyboard is fine, my feelings aren't. I typed 'k' because "
         "'okay' felt too enthusiastic and 'I love you' felt too honest.")


def main():
    text = ENTRY
    # Gate validation before writing (1-280 chars, not whitespace-only,
    # one line only).
    if not 1 <= len(text) <= 280:
        sys.exit("entry length %d outside 1-280" % len(text))
    if not text.strip():
        sys.exit("entry is whitespace-only")
    if "\n" in text:
        sys.exit("entry must be one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
