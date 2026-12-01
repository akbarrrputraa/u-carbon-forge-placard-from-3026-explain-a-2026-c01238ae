#!/usr/bin/env python3
"""Placard from 3026 — one deadpan museum wall card for a 2026 household object.

Writes a single sentence to /output/entry.txt. No input, no network,
no dependencies: the text is fixed, so every run is byte-identical.
"""

import os

ENTRY = (
    "Robot Vacuum Cleaner, c. 2026: a self-propelled disc that mapped each "
    "room of the house, consumed charging cables and socks, and was regularly "
    "rescued from beneath the sofa by the humans it was purchased to replace."
)


def validate(text: str) -> None:
    """Enforce the gate before writing: UTF-8, 1-280 chars, one sentence."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-280")
    if not text.strip() or "\n" in text:
        raise ValueError("entry must be a single non-blank line")
    # One sentence: exactly one sentence-ending period, ignoring "c." dating.
    body = text.replace("c. 2026", "c 2026")
    if body.count(".") != 1 or not body.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
