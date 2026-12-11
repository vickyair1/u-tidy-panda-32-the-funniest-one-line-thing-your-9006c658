#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt with mode 0644."""

import os
from pathlib import Path

ENTRY_TEXT = "1% left. Do not resuscitate. Do not update. Do not make me a Chromebook—"
DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")
OUTPUT_MODE = 0o644


def validate_text(text: str) -> None:
    """Raise ValueError unless text is a valid single-line entry."""
    if not isinstance(text, str):
        raise ValueError("text must be a string")
    if not 1 <= len(text) <= 120:
        raise ValueError("text must be 1-120 characters")
    if not text.strip():
        raise ValueError("text must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")


def write_entry(text: str, output_path: Path = DEFAULT_OUTPUT_PATH) -> Path:
    """Validate text, write it exactly (no trailing newline), and set mode 0644."""
    validate_text(text)
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    data = text.encode("utf-8")
    with open(output_path, "wb") as f:
        f.write(data)
    os.chmod(output_path, OUTPUT_MODE)
    return output_path


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR")
    output_path = Path(output_dir) / "entry.txt" if output_dir else DEFAULT_OUTPUT_PATH
    write_entry(ENTRY_TEXT, output_path)


if __name__ == "__main__":
    main()
