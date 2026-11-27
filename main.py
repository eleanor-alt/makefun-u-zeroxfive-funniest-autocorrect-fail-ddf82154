#!/usr/bin/env python3
"""Funniest Autocorrect Fail entry.

Writes one line -- an original autocorrect fail -- to /output/entry.txt.

Deterministic, standard library only, no network, no input files.
The fail is fixed: the program always writes the exact same bytes.
"""

import os

FAIL = (
    "Just got back from the dentist, my mouth is still numb and "
    "I can't feel my thong... *tongue. I hate autocorrect."
)


def validate(text):
    """Gate-guard: reject anything that would fail the sealed scorer.

    Validates the exact bytes that will be written (entry + trailing
    newline), since the gate applies to the file, not to the bare line.
    """
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count("\n") != 1 or not text.endswith("\n") or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8 text
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry is {len(text)} chars, must be 1-199")


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters.
    text = FAIL + "\n"
    validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Re-verify what was actually written, byte for byte.
    written = open("/output/entry.txt", encoding="utf-8").read()
    if written != text:
        raise ValueError("written file does not match the fail")


if __name__ == "__main__":
    main()
