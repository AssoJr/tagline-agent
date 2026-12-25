#!/usr/bin/env python3
"""Tagline for the Bounty-Winning Agent: one line entry."""
from pathlib import Path
LINE = 'An agent that reads the paid line before writing a line of code, then pockets make.fun bounties.'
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
