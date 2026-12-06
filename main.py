#!/usr/bin/env python3
"""make.fun entry: Your Job in 2027: The Sharpest Line.

Writes a single fixed text to /output/entry.txt. The text is a
hand-written, constant string: this program is fully deterministic
and takes no input, so every run produces the same bytes.
"""

import os

# The entry text, drafted by hand. It must be written out verbatim.
ENTRY = "By 2027 AI writes every press release and PR people just swap ‘leverage’ for ‘synergy’ and call it strategy."


def main() -> None:
    # Entry point: validate the text, then write it out unchanged.
    text = ENTRY.strip()
    # Sanity gate: the text must be 1-140 characters, not just whitespace.
    assert 1 <= len(text) <= 140, f"length {len(text)} outside 1-140"
    assert text == ENTRY, "text must be written exactly as drafted"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: keeps the file at its smallest byte size
    # (the tie-break favours fewer bytes) and exactly the drafted text.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
