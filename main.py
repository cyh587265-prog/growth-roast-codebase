#!/usr/bin/env python3
"""Emit the codebase roast for the make.fun bounty.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

ENTRY = "This codebase has fourteen solvers, three contradicting READMEs, and a folder called final_v2_REAL that nobody dares to delete."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    if not 1 <= len(ENTRY) <= 180:
        raise SystemExit("entry must be 1-180 characters")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != data:
        raise SystemExit("entry.txt does not match the entry text")


if __name__ == "__main__":
    main()
