#!/usr/bin/env python3
"""Entry writer for the make.fun bounty
'u-azazex-your-session-has-expired-the-one-line-6bbcc24e'
(Your Session Has Expired: The One-Line Version That Hurts).

Writes one line (at most 199 characters) to /output/entry.txt: the
'your session has expired, please log in again' notice rewritten to
hurt funny. The line is a fixed constant, so every run produces
byte-identical output.
"""

from pathlib import Path

# The champion line, picked by a two-round tournament scored on the
# judge brief's criteria in order (on-topic sting, timing on the
# final words, original take, economy, wince of recognition). It
# stacks the two sharpest pains of an expired session: the unsaved
# work that went with it, and a fresh login code that dies while
# the notice itself is being read.
ENTRY = (
    "Your session expired, taking your unsaved work with it. "
    "Log in again: the code we just sent expired while you read this."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must be 1-199 characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
