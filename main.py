#!/usr/bin/env python3
"""Office-joke entry: emit one line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Rewrite (fix session): pathlib-based writer with a post-write length
guard, replacing the earlier os.path implementation.
"""

import os
import sys
from pathlib import Path

_LINE = (
    'I typed "per my last email" and instantly aged ten years, '
    "two promotions more bitter."
)


MAX_CHARS = 200


def _output_path() -> Path:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def _emit(path: Path) -> int:
    payload = (_LINE + "\n").encode("utf-8")
    path.write_bytes(payload)
    written = path.read_bytes()
    if written != payload:
        raise RuntimeError("entry.txt mismatch after write")
    return len(payload)


def main() -> int:
    if len(_LINE) > MAX_CHARS or "\n" in _LINE:
        raise ValueError("entry line violates the one-line cap")
    return 0 if _emit(_output_path()) == len(_LINE) + 1 else 1


if __name__ == "__main__":
    raise SystemExit(main())
