#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — Kiko's entry.

One sentence, one excuse: the alarm and I negotiated, and sleep won.
Stdlib only. Deterministic. Writes /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR) and prints the line to stdout.
"""

import os
import sys

LINE = (
    "I was late because my alarm and I reached an agreement, "
    "and the agreement was sleep."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Same-dir copy for safety; the grader reads entry.txt.
    with open(os.path.join(out_dir, "answer.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
