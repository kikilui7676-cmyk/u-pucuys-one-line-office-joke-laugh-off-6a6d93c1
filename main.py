#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single one-line office joke (<=200 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

JOKE = 'I typed "per my last email" and instantly aged ten years, two promotions more bitter.'


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
