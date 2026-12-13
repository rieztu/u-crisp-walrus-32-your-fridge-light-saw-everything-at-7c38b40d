#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line (158 characters) spoken by the fridge light: it names
the leftover, the excuse whispered in the moment, and who gets blamed
at breakfast, then turns on the last clause.
"""

import os
from pathlib import Path

LINE = (
    "I saw you at 3 a.m., fork-deep in Mom's leftover lasagna, "
    "whispering 'saving it from going bad' — at breakfast you'll "
    "blame Dad, who's holding the other fork."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        destination = Path(output_dir) / "entry.txt"
    else:
        destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
