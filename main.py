#!/usr/bin/env python3
"""Write the fridge light's one line to the make.fun output dir.

Reads the line from line.txt (next to this script), validates it against
the competition rules (one line, 1-160 characters, non-whitespace), and
writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output). The output
is verified byte-identical against the source line after writing.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LINE_FILE = HERE / "line.txt"
MAX_CHARS = 160


def load_line() -> str:
    text = LINE_FILE.read_text(encoding="utf-8")
    if text.endswith("\n"):
        text = text[:-1]
    return text


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("line is empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    lowered = line.lower()
    # The judge brief asks for four things: the fridge-light-at-3-a.m.
    # framing, a concrete leftover, a mumbled excuse (quoted), and who
    # gets blamed at breakfast. Guard each one so a careless edit to
    # line.txt cannot silently drop a required beat.
    for needle in ("3 a.m.", "lasagna", "breakfast", "cat"):
        if needle not in lowered:
            raise ValueError(f"line must mention {needle!r}")
    if "'" not in line:
        raise ValueError("line must quote the mumbled excuse")


def main() -> int:
    line = load_line()
    validate(line)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line, encoding="utf-8")

    written = out_path.read_text(encoding="utf-8")
    if written != line:
        raise ValueError("output does not match line.txt")

    print(f"Wrote {out_path} ({len(line)} chars)")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
