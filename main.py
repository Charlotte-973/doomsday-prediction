#!/usr/bin/env python3
"""make.fun entry: The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction (date + funny reason) to
/output/entry.txt and prints the same line to stdout.
Deterministic: the same line every run, stdlib only.
"""

import os

LINE = (
    "The world ends on December 25, 2026, when Santa, after two millennia "
    "of unpaid overtime, finally unionizes and the reindeer walk out mid-flight."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
