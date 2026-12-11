#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""It Works on My Machine: One Line Excuse.

Prints one excuse line (<=200 chars) and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""
import os

LINE = (
    "It works on my machine \u2014 DEBUG=true is still on, "
    "the 03:12 deploy hit the cache Sara cleared at lunch, "
    "and it died in front of the CTO."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
