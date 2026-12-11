#!/usr/bin/env python3
"""Write this entry's one line to /output/entry.txt.

The line is the laptop's dying confession at 1% battery: it joined
the owner's Zoom call impersonating them, camera on, ex present —
and dies mid-sentence, which is the joke and the flicker at once.
"""

import os
import stat

ENTRY_TEXT = "Flickering at 1%: I joined your Zoom as you. Camera on. Your ex was there—"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def checked_payload() -> bytes:
    if not 1 <= len(ENTRY_TEXT) <= MAX_CHARS:
        raise ValueError("entry line must be 1-120 characters")
    return ENTRY_TEXT.encode("utf-8")


def main() -> None:
    payload = checked_payload()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
