"""Battery at 12 percent: the phone as a sworn witness.

Angle: the dying phone spends its last power testifying under oath,
and its testimony exposes the owner -- the charger was in their
pocket all along. One line, written as UTF-8 to /output/entry.txt.
"""

import os

LINE = (
    "I'm at 12% \u2014 just enough power to testify under oath: "
    "the charger was in your pocket all along."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
