#!/usr/bin/env python3
"""Writes the entry line to /output/entry.txt (make.fun program/v1)."""
import os

LINE = "1% left. Do not resuscitate. Do not update. Do not make me a Chromebook—"

def main() -> None:
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
