#!/usr/bin/env python3
"""Write the winning excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.

One line, 134 characters: the excuse a developer blurts out in the
first second after deleting the production database. The joke is the
backup itself: it lived inside the database that was just dropped,
so the restore point is 2019 — back when the company was 14 people
and a fax machine.
"""

import os
import sys

LINE = (
    "Okay, so the backup was inside the database I just dropped — we're "
    "restoring from 2019, back when we were 14 people and a fax machine."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
