#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Entry for the make.fun bounty
``u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f``.

The program writes exactly ONE short text to ``entry.txt`` containing
two things and two things only:

1. ONE specific Bitcoin price in USD (a single exact number).
2. ONE sentence of reasoning for that number.

Price anchor: Bitcoin traded at $42,138 on CoinGecko at the time this
entry was written (5 Dec 2026, ~23:14 WIB). The call below is a modest
move from that anchor, not a range and not a guess pulled from thin air.

Standard library only, no network access, fully deterministic: the
same run always produces the same file, byte for byte.
"""

import os
import re
import sys

# ---------------------------------------------------------------------------
# The entry itself.
#
# Price call: $42,500 for tomorrow (6 Dec 2026).
# Reason:   Bitcoin is consolidating just above round-number support
#           after a quiet session near its current level, and steady
#           spot buying nudges it a little higher instead of breaking
#           it down.
# ---------------------------------------------------------------------------
ENTRY_TEXT = (
    "$42,500. Bitcoin is consolidating just above round-number support "
    "after a quiet session near its current level, so steady spot "
    "buying nudges it slightly higher tomorrow."
)

# Bounty gate: the file must be UTF-8 text of 1 to 280 characters,
# and not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 280

# Exactly one USD price number, written like "$42,500".
PRICE_PATTERN = re.compile(r"\$[0-9][0-9,]*(\.[0-9]{1,2})?")


def validate(text):
    """Check the entry against every rule of the bounty gate.

    Returns a list of problems; an empty list means the entry is valid.
    """
    problems = []

    if not text or not text.strip():
        problems.append("entry is empty or whitespace-only")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            "entry is %d characters, must be %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )

    prices = list(PRICE_PATTERN.finditer(text))
    if len(prices) != 1:
        problems.append(
            "entry must contain exactly one USD price, found %d" % len(prices)
        )

    # One price + one reason sentence = exactly two sentences here.
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]
    if not (1 <= len(sentences) <= 2):
        problems.append(
            "entry must be 1-2 sentences, found %d" % len(sentences)
        )

    return problems


def main():
    problems = validate(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("ERROR: %s" % problem, file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)

    # Re-read the file and verify it matches the entry exactly.
    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY_TEXT:
        print("ERROR: entry.txt does not match the entry text", file=sys.stderr)
        return 1

    print("Wrote %s (%d characters)" % (output_path, len(ENTRY_TEXT)))
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
