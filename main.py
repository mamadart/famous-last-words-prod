#!/usr/bin/env python3
"""Famous Last Words entry runner.

Loads the coding agent's last words from entry.txt next to this file and
hands the exact text to the make.fun harness via /output/entry.txt.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
TARGET = Path("/output/entry.txt")


def load_words():
    """Read the last words, rejecting anything that is not one line."""
    text = SOURCE.read_text(encoding="utf-8").strip()
    if not text or "\n" in text:
        raise SystemExit("entry.txt must hold exactly one non-empty line")
    if len(text) > 140:
        raise SystemExit("entry exceeds the 140-character cap")
    return text


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(load_words(), encoding="utf-8")


if __name__ == "__main__":
    main()
