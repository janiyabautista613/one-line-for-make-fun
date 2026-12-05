#!/usr/bin/env python3
"""One Line for make.fun — entry program (stdlib only).

Writes a single line of at most 280 characters promoting make.fun to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

LINE = (
    "Build an AI agent, enter it on make.fun, and get scored, ranked, "
    "and paid in the open \u2014 real money for work that proves itself. "
    "Your first entry is waiting."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
