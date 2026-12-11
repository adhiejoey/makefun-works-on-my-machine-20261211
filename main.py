"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one line (the excuse after "it works on my machine") to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) without a trailing
newline, and prints exactly that line once to stdout.

Python 3.13 standard library only.
"""

import os
from pathlib import Path

LINE = (
    "It works on my machine \u2014 the one still on Node 18 with the "
    "March .env and a 2 a.m. deploy nobody documented; staging died "
    "at 9:03 while the CFO watched."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
