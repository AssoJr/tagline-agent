#!/usr/bin/env python3
"""Tagline for the Bounty-Winning Agent: one line entry."""
from pathlib import Path
LINE = 'I read the paid line before I write a line.'
def main() -> None:
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass
    print(LINE)
if __name__ == "__main__":
    main()
