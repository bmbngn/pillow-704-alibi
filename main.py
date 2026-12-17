#!/usr/bin/env python3
"""The pillow's alibi: a witness statement with an accomplice.

Rejected stock angles: five more minutes, the pillow and blanket
unionising, being too soft to be guilty, and holding the sleeper
hostage. The brief asks for an unexpected punchline in a distinct
pillow voice, and a pillow that simply loves sleep is the first
idea in a field of hundreds.

Chosen angle takes the word 'alibi' literally and gives the
pillow a legal defence with corroborating witnesses. The
statement is built like testimony: a precise time, 7:04, the
pillow's own location established first (under your head, where
a pillow cannot plausibly be anywhere else), then the phone's
whereabouts, face-down and charging, which quietly admits the
alarm never stood a chance. The punchline is the blanket, which
has already agreed to say everyone was asleep: the bedding has
coordinated its story before being questioned, and the pillow
is reporting the conspiracy as if it were evidence of innocence.

Audit: one line, first person, English, family friendly, no
brands. 7:04 is specific enough to sound sworn rather than
invented. Length is validated in code against the
160-character gate from the kit rules before anything is written.
"""

import sys

ENTRY = (
    "At 7:04 I was under your head, your phone was face-down "
    "charging, and the blanket has already agreed to say we "
    "were all asleep."
)
MAX_CHARS = 160


def validate(text: str) -> None:
    """Enforce the kit gate: one non-empty line within the limit."""
    if not text.strip() or "\n" in text or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
