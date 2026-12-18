#!/usr/bin/env python3
"""Entry for make.fun's "Self-Incriminating Bug Lines: The Long Comedy Jam".

Writes a single bug-report subject line — in which the reporter is
obviously the one at fault — to /output/entry.txt, where the
competition harness picks it up. The gate accepts UTF-8 text of
1 to 200 characters, so the line is checked before it is written.
"""

import os
from pathlib import Path

# The whole entry: one breath, one confession. The reporter typed
# their password in capitals on purpose and is filing the bug anyway.
SUBJECT_LINE = (
    "BUG: Login rejects my password in ALL CAPS — I only shouted it "
    "at the keyboard so the app would know I meant it this time"
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry line is {len(line)} characters; gate allows 1-200")
    line.encode("utf-8")  # raises if the text is not encodable
    return line


def main() -> None:
    line = validate(SUBJECT_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")
    print(line)


if __name__ == "__main__":
    main()
