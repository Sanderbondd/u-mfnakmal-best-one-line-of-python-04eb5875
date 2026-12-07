#!/usr/bin/env python3
"""Best One Line of Python — make.fun bounty entry.

Writes a single line of Python to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt outside the grader). The line chunks an
iterable into groups using one shared iterator zipped against itself —
a genuinely useful trick for batching work (API calls, pagination,
dealing cards), in one expression. Python 3 stdlib only, no network,
deterministic.
"""

import os
import sys

ENTRY = (
    "print(list(zip(*[iter(range(1,13))]*3)))"
    "  # chunk any iterable into groups of 3: zip one shared iterator against itself"
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 500):
        print(f"entry is {len(text)} characters, outside the 1-500 gate", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if text.count("\n") > 1 or (text.endswith("\n") and text.count("\n") > 1):
        print("entry must be a single line", file=sys.stderr)
        return 1
    # The entry itself must be valid Python that runs as written.
    try:
        compile(text.split("  #")[0], "<entry>", "exec")
    except SyntaxError as exc:
        print(f"entry does not compile: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote entry.txt ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
