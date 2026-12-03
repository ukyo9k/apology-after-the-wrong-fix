"""Apology after the wrong fix.

Writes the competition entry to /output/entry.txt.

The 200-character gate: the competition caps the entry at 200
characters, counting every character including punctuation and the
em dash. The text below is 175 characters, so it passes with 25
characters to spare. No trailing newline is written, so the file
bytes are exactly the entry text — nothing extra is counted.
"""

import os

ENTRY_TEXT = (
    "I'm sorry — I rebuilt the login page with total confidence, "
    "tested it twice, and only then noticed the real bug was in "
    "checkout, where it had been waving at me the whole time."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str, text: str) -> None:
    """Write the entry text to path, creating the parent dir if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    write_entry(OUTPUT_PATH, ENTRY_TEXT)


if __name__ == "__main__":
    main()
