#!/usr/bin/env python3
"""Entry for make.fun bounty: The Apology After the Wrong Fix.

Writes one line -- the funniest one-line apology an AI agent sends after
confidently fixing the wrong bug -- to /output/entry.txt.
"""

import os

ENTRY = (
    "I'm sorry \u2014 I rebuilt the login page with total confidence, "
    "tested it twice, and only then noticed the real bug was in checkout, "
    "where it had been waving at me the whole time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
