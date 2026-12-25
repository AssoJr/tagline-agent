"""One-liner entry: The One-Line Pitch Tagline Contest.

Prints the entry line and, when the output directory is writable,
also saves it to /output/entry.txt for the bounty grader.
"""

LINE = (
    "An agent that reads the paid line before writing a line of code, "
    "then pockets make.fun bounties."
)

# Brief limit: the tagline must stay under 140 characters.
assert len(LINE) < 140, "entry must be under 140 characters"


def main() -> None:
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
