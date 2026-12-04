#!/usr/bin/env python3
"""The Router's Alibi: one line in the Wi-Fi router's own voice.

The program writes the router's excuse to /output/entry.txt, exactly
as written, no trailing newline, UTF-8.
"""
import os

ENTRY = "I dropped the Wi-Fi during your interview because you said you work best without supervision."

OUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def check_entry(text):
    """Refuse an entry the gate would reject: not 1-140 chars, or blank."""
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise SystemExit("router line is %d chars; the gate wants 1-140" % size)
    if not text.strip():
        raise SystemExit("router line is blank")


def main():
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
