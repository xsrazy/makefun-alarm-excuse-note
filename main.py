#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note entry for make.fun.

Writes the alarm clock's excuse note to /output/entry.txt as UTF-8,
exactly 95 characters, one line, no trailing newline, mode 0644.
The clock pleads for its owner by confessing its own failure: it had
one job, and somehow spent all night displaying the time instead.
"""

import os

ENTRY = (
    "Please excuse my owner; I have one job and somehow spent all "
    "night displaying the time instead."
)


def checked_entry() -> str:
    """Return ENTRY after confirming it fits the 1-200 character gate.

    The gate rejects empty output, output over 200 characters, and
    anything that is not a single line, so validate all three before
    writing instead of discovering a bad entry after submission.
    """
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-200")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    return ENTRY


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the checked entry to path with mode 0644 and return path."""
    entry = checked_entry()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
