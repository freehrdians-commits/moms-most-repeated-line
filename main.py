#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes one line (the sentence Mom repeats most often) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Python 3.13, standard library only.
"""

import os
from pathlib import Path

LINE = "Mandi sana, bau matahari masih nempel di badanmu sampai ke bantal!"


def main() -> None:
    # Gate: one line, 1-200 characters, not only whitespace.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, "line violates the gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(output_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
