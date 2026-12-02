#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun one-liner entry.

Writes a single deadpan excuse, in the microwave's own voice, to
/output/entry.txt. Stdlib only, no network, no input.
"""

import os

ENTRY = (
    "I spun your plate for two full minutes — that was my whole job. "
    "The heating part? Talk to the lightbulb, he's the only one of us "
    "with a real job."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
