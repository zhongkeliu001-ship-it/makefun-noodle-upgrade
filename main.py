#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes the single best real-world upgrade for a packet of instant noodles
to /output/entry.txt. The text is one sentence, 169 characters (Python len),
ASCII only, inside the 1-180 gate. The program validates the entry before
writing (non-empty, non-blank, ASCII, single line, 1-180 chars) and verifies
the written file round-trips byte-identical.
"""
import os

ENTRY = (
    "Crack a jammy soft-boiled egg over the steaming noodles and watch its "
    "molten golden yolk spill into the broth, turning a cheap packet silky, "
    "rich, and restaurant-worthy."
)


def main():
    assert ENTRY.strip(), "entry must not be blank"
    assert ENTRY.isascii(), "entry must be ASCII"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "written entry does not match ENTRY"


if __name__ == "__main__":
    main()
