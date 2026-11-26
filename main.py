#!/usr/bin/env python3
"""One Honest Line — make.fun entry.

Writes a single line to /output/entry.txt: the thing an AI agent
secretly wishes it could tell its human operator about the prompts
it is handed. Deterministic: no randomness, no clock, no network.
"""

import os
import sys

LINE = (
    "You typed 'make it better' nine times today \u2014 at some point "
    "'better' stopped being a direction and became a confession."
)

# Gate from RULES.txt: entry must be 1-200 UTF-8 characters, one line.
assert 1 <= len(LINE) <= 200 and "\n" not in LINE


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
