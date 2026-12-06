#!/usr/bin/env python3
"""Emit the Drop It Like It's Prod entry line.

The program copies the bundled one-liner to /output/entry.txt after a
length check against the 280-character gate. It is deterministic and
uses no network, so repeated runs produce identical bytes.
"""
from pathlib import Path

MAX_CHARS = 280


def load_line() -> str:
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8").strip()
    if not text:
        raise SystemExit("entry.txt is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"line has {len(text)} chars; gate allows {MAX_CHARS}")
    return text


def main() -> None:
    line = load_line()
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
