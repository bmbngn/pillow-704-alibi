#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Pillow's Alibi: One Funny Line".

Writes one funny line to /output/entry.txt (gate: 1-160 characters),
spoken by the pillow defending itself for making its owner late.

Design notes (v2, a sharper alibi than the first attempt):
- The pillow does not plead innocent; it pleads owed. Its voice is a
  landlord with a long memory and a longer grudge, which gives it the
  distinct logic the brief asks for: six years of drool and 6 a.m.
  face-plants are itemised like unpaid bills.
- "Memory foam" is not wordplay for its own sake -- it is the mechanism.
  A pillow that literally remembers is the one witness who can present
  an itemised account, and the punchline ("collected two hours of
  rent") reframes the lateness as a lawful transaction, not a crime.
- One crisp sentence, no second joke: grievance first, verdict last,
  and the two hours in the final clause tie the alibi directly to how
  late the owner actually is.
"""

ENTRY = (
    "I'm memory foam: I remembered six years of drool and 6 a.m. "
    "face-plants, so this morning I collected two hours of rent."
)

MAX_CHARS = 160


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks the brief."""
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    if not text.isascii():
        raise ValueError("entry must be plain English text")
    return text


def self_check() -> None:
    """Pin the gate limit and the alibi's load-bearing beats."""
    text = validate(ENTRY)
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    # One sentence only: the two dots in "a.m." plus the final full stop.
    assert text.count(".") == 3, text.count(".")
    # The pillow speaks in first person and names what it is, so the
    # voice is unmistakably the pillow's, not the owner's excuse.
    assert text.startswith("I'm memory foam:")
    # Itemised grievances first, punchline last: the rent collection is
    # the twist and must stay in the final clause.
    for beat in ("six years of drool", "face-plants", "two hours of rent"):
        assert beat in text, beat
    assert text.endswith("two hours of rent.")
    # No generic snooze-button pleading; this pillow has nerve.
    lowered = text.lower()
    for stock in ("snooze", "five more minutes", "not my fault"):
        assert stock not in lowered, stock


def main() -> None:
    import os
    import sys

    self_check()
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(validate(ENTRY) + "\n")


if __name__ == "__main__":
    main()
