#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""

import os
import tempfile

ENTRY = "1% left. Do not resuscitate. Do not update. Do not make me a Chromebook\u2014"
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def write_atomically(path: str, text: str) -> None:
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    fd, temp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_path, path)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise


def main() -> None:
    validate_entry(ENTRY)
    write_atomically(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
