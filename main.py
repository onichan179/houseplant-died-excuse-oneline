#!/usr/bin/env python3
"""My Houseplant Died, One Sentence: Its Funniest Excuse.

Writes one plain-text sentence to $OUTPUT_DIR/entry.txt.
One line, at most 200 characters, no surrounding quotation marks,
no links, no account names, no personal details. Stdlib only.
"""
import os

LINE = "I didn't die on your holiday; I staged a hunger strike for the watering can you left just out of reach, and management never came to negotiate."
MAX_CHARS = 200


def validate(line):
    # Guard the brief: one sentence, short, no links or account names.
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-empty line")
    if "http" in line or "@" in line:
        raise ValueError("no links or account names")


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
