#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Candidates considered included a three-row test database, a timezone that
is wrong in exactly the way the cron job needs, and node_modules left over
from 2024. The winning line stacks two concrete confessions instead of one
stock excuse: a forgotten, uncommitted env var quietly holding the demo
together, and a green test suite that mocks precisely the part now on fire
in production. Specific, self-incriminating, and funny on first read.
"""

import os

ENTRY = (
    "It works on my machine thanks to an env var I exported in March and "
    "never committed; the tests are green because they mock the part "
    "that's currently on fire."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"

    path = os.environ.get("ENTRY_TXT_PATH", "/output/entry.txt")
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
