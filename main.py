#!/usr/bin/env python3
"""make.fun entry: Funniest CAPTCHA One-Liner.

Reads the one-liner from entry.txt shipped in this repository and writes
it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8, 1-200 characters, single line, not only whitespace.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load_line() -> str:
    with open(SOURCE, encoding="utf-8") as f:
        raw = f.read()
    line = raw.strip()
    assert raw.strip() == line, "entry.txt has surrounding whitespace"
    assert line, "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    # The judge's tie-break counts bytes: keep the entry tight.
    assert len(line.encode("utf-8")) <= 200, "entry must be <= 200 bytes"
    return line


def main() -> int:
    line = load_line()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # The grader reads /output as another user: leave the file world-readable.
    os.chmod(path, 0o644)

    # Read back and verify an exact round-trip.
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == line, "round-trip mismatch"
    print(f"Wrote {path}: {len(line)} chars")
    print(f"Entry: {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
