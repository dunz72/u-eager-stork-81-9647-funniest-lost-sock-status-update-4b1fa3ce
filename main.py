#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — entry copier.

Reads the single status-update line from entry.txt next to this file and
copies it byte-identically to $MAKEFUN_OUTPUT_DIR/entry.txt, the file the
bounty gate scores (1-120 UTF-8 characters, not only whitespace).

Stdlib only: the grader image has no third-party libraries.
"""

import hashlib
import os
import sys
from pathlib import Path

MAX_CHARS = 120


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"

    try:
        raw = source.read_bytes()
    except OSError as exc:
        print(f"error: cannot read {source}: {exc}", file=sys.stderr)
        return 1

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    if not text.strip():
        print("error: entry.txt is empty or only whitespace", file=sys.stderr)
        return 1

    if len(text) > MAX_CHARS:
        print(
            f"error: entry.txt is {len(text)} characters, over the "
            f"{MAX_CHARS}-character limit",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(raw)

    # Read back and confirm the copy is byte-identical to the source.
    if target.read_bytes() != raw:
        print("error: written entry.txt differs from entry.txt source",
              file=sys.stderr)
        return 1

    digest = hashlib.sha256(raw).hexdigest()
    print(f"wrote {target} ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
