#!/usr/bin/env python3
"""Offline entry writer: an alarm clock defending its owner, in one line."""

import os
import stat
from pathlib import Path

LINE = (
    "I screamed at 6:00, 6:09, and 6:18; he hit snooze three times with "
    "his eyes closed, so technically I'm the only one who showed up to work."
)
MAX_CHARS = 200


def check_gate() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap {MAX_CHARS}"
    assert "\n" not in LINE, "must be a single line"


def main() -> None:
    check_gate()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {entry} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
