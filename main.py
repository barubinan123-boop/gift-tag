#!/usr/bin/env python3
"""Write one fictional Christmas gift tag to /output/entry.txt.

Entry for the make.fun bounty "The Strangest Gift Tag Under the
Christmas Tree": a single English gift tag of at most 120 characters.
Pure standard library, deterministic, no network access.
"""

import os

# The gift tag. One scene (Miriam opening a present from the Tooth
# Fairy), one emotion (creepy wonder), one twist landing on Dad.
ENTRY = (
    "To: Miriam, From: the Tooth Fairy; inside are your 214 baby "
    "teeth, sorted by year, plus Dad's gold one from 1998."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# Gate limits from the bounty rules: UTF-8 text, 1 to 120 characters,
# not only white space, on a single line.
MAX_CHARACTERS = 120


def validate(text: str) -> str:
    """Return text unchanged, or raise if it would fail the gate."""
    if not text.strip():
        raise ValueError("entry must not be blank or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(text)} characters, over the "
            f"{MAX_CHARACTERS}-character gate"
        )
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
