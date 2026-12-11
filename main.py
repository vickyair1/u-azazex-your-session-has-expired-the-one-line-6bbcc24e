"""Write a single-line session-expired notice to /output/entry.txt.

This program is a make.fun bounty entry. Its entire job is to produce
one exact line of text followed by a newline, written as UTF-8 bytes
to /output/entry.txt.

The program is structured in three small stages so each concern can be
checked on its own: first the line is assembled from its two parts and
validated, then the output directory is ensured, and finally the bytes
are written and verified. Keeping validation separate from writing
means a malformed line fails loudly before any file is touched, and
keeping the byte count check next to the write means a short write
can never pass silently.

Only the Python standard library is used, and the program runs as
``python3 main.py`` with no arguments. The line itself is assembled
from a setup part and a turn part (see SETUP and TURN below): the
setup states the familiar problem, and the turn delivers the point.
Splitting the line this way keeps the wording easy to audit sentence
by sentence while guaranteeing the concatenated result is one exact
string.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"

# Bounds for a valid entry line, named once so validation messages
# and checks can never drift apart.
MIN_LINE_LENGTH = 1
MAX_LINE_LENGTH = 199

# The line is held as two named parts so its structure stays explicit.
# SETUP carries the first two sentences, including the trailing space
# that separates them from what follows: a familiar session-expired
# notice the reader already knows how to read.
SETUP = "Your session expired. Log in again. "
# TURN carries the final sentence, which reframes the notice: the
# session held nothing worth keeping. Keeping it separate from SETUP
# makes the setup/turn split visible in code and prevents accidental
# edits to one half from silently changing the other.
TURN = "The only field we saved was blank."

LINE = SETUP + TURN


def validate_line(line):
    """Check that ``line`` is a valid single-line entry.

    A valid line is between 1 and 199 characters long, contains at
    least one non-whitespace character, and contains no newline or
    carriage-return characters. Each failure raises ValueError with a
    message naming the exact problem and, where useful, the offending
    value, so a bad edit to SETUP or TURN is easy to diagnose.
    """
    if not isinstance(line, str):
        raise ValueError(
            f"line must be a string, got {type(line).__name__}"
        )
    if len(line) < MIN_LINE_LENGTH:
        raise ValueError(
            f"line must not be empty (minimum {MIN_LINE_LENGTH} character)"
        )
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"line is too long: {len(line)} characters "
            f"(maximum {MAX_LINE_LENGTH})"
        )
    if line.strip() == "":
        raise ValueError("line must contain visible text, not only whitespace")
    if "\n" in line:
        raise ValueError("line must not contain a newline character")
    if "\r" in line:
        raise ValueError("line must not contain a carriage-return character")


def build_payload(line):
    """Validate ``line`` and return its exact UTF-8 bytes plus newline.

    Encoding here, before any file work begins, keeps the byte-level
    contract in one place: the payload is the line encoded as UTF-8
    with a single trailing newline byte appended.
    """
    validate_line(line)
    return (line + "\n").encode("utf-8")


def write_payload(payload):
    """Write ``payload`` to OUTPUT_PATH and verify the write landed.

    The file is opened in binary mode so no newline translation can
    alter the bytes. Two checks guard the result: the count returned
    by write() must equal the payload length, and the size of the
    file on disk afterwards must match it too. Either mismatch raises
    RuntimeError rather than leaving a silently truncated entry.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        written = handle.write(payload)
    if written != len(payload):
        raise RuntimeError(
            f"short write: wrote {written} of {len(payload)} bytes"
        )
    on_disk = os.path.getsize(OUTPUT_PATH)
    if on_disk != len(payload):
        raise RuntimeError(
            f"size mismatch: file holds {on_disk} bytes, "
            f"expected {len(payload)}"
        )


def main():
    payload = build_payload(LINE)
    write_payload(payload)


if __name__ == "__main__":
    main()
