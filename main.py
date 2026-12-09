#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes one lazy one-liner to /output/entry.txt. Deterministic: the same
bytes on every run. No input, no network, no clock, no randomness.
"""

import os

LINE = "I was going to write a funnier one-liner, but that would mean getting up \u2014 so this is it, and it's still the funniest one you've read today."


def main() -> None:
    # Fail loudly instead of silently writing an invalid entry: the gate
    # requires 1-200 characters, a single line, and more than whitespace.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line violates the 1-200 char single-line gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
