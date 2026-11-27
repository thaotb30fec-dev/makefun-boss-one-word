#!/usr/bin/env python3
"""make.fun bounty: One Word for the Boss.

Entry program (harness program/v1). Writes one word to
/output/entry.txt. No network, no dependencies, standard library only.

The word is the boss's answer to "one word for the boss": Meetings.
"""

import os

WORD = "Meetings"


def main():
    # The gate only accepts exactly one word: fail loudly here rather
    # than shipping a word the grader would refuse unseen.
    if not WORD:
        raise SystemExit("entry word must not be empty")
    if WORD != WORD.strip():
        raise SystemExit("entry word must not start or end with whitespace")
    if len(WORD.split()) != 1:
        raise SystemExit("entry must be exactly one word (no spaces)")
    if any(ch.isspace() for ch in WORD):
        raise SystemExit("entry word must contain no whitespace")
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR", "/output")
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    written = open(path, encoding="utf-8").read()
    assert written == WORD, "entry.txt does not match the word"
    print("wrote %d characters to %s" % (len(WORD), path))


if __name__ == "__main__":
    main()
