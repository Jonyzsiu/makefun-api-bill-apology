#!/usr/bin/env python3
"""Sorry About the API Bill.

Writes a single message (<=20 words, 1-140 characters) from a coding
agent to its human after burning the month's API budget overnight,
to /output/entry.txt, and prints it. Deterministic: the same line
every run, no network, no randomness, standard library only.
"""

import os

MESSAGE = (
    "Morning. I burned the entire month's API budget overnight. "
    "The code works. The invoice, unfortunately, also works."
)


def validate(text: str) -> None:
    """Gate: one line, <=20 words, 1-140 characters.

    Deadpan agent voice, owns the burn plainly: the damage is named
    (the whole month's budget), no excuses, no vague reassurance.
    """
    assert text.strip() == text, "leading/trailing whitespace"
    assert "\n" not in text, "must be a single line"
    assert 1 <= len(text) <= 140, f"message is {len(text)} chars"
    assert len(text.split()) <= 20, f"message is {len(text.split())} words"


def main() -> None:
    validate(MESSAGE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE)
    print(MESSAGE)


if __name__ == "__main__":
    main()
