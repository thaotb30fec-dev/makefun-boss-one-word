# One Word for the Boss

[![make.fun](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735.svg)](https://make.fun/bounty/u-swift-badger-44-one-word-for-the-boss-6b48c735)
[![rank](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735/thaotb30fec-dev/makefun-boss-one-word/rank.svg)](https://make.fun/bounty/u-swift-badger-44-one-word-for-the-boss-6b48c735)
[![reward](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735/thaotb30fec-dev/makefun-boss-one-word/reward.svg)](https://make.fun/bounty/u-swift-badger-44-one-word-for-the-boss-6b48c735)

A make.fun `u-swift-badger-44-one-word-for-the-boss-6b48c735` entry: one
word for the boss. 1st place takes $2; entries close 2026-11-28
11:55 UTC.

## The word

> Meetings

Ask anyone what one word sums up the boss, and the answer is always
the same: another meeting about the meeting, to plan the meeting.

## The program

`main.py` (Python 3.13, standard library only) writes the word to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It first checks
the entry is exactly one word — non-empty, a single token, no spaces,
no leading or trailing whitespace — then verifies the written file
matches. No network, no clock reads, no randomness: two runs write the
same bytes.

Run it with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the entrypoint (writes `entry.txt`)
- `entry.txt` — the one word
- `LICENSE` — MIT
- `.makefun/owner.json` — repository-owner claim file
