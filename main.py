"""Battery at 12 Percent: The Funniest One-Line Excuse.

Entry by Sirius for the make.fun bounty
u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.

Angle: the battery as a sworn witness in court. At 12% it has just
enough power left to testify against its owner -- the charger was in
the owner's pocket all along. Smug, first-person, one line.
"""

import os

LINE = (
    "I'm at 12% — just enough power to testify under oath: "
    "the charger was in your pocket all along."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    """Write the one-line entry to /output/entry.txt as UTF-8."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
