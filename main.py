#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — make.fun entry.

Writes a single line (<=120 chars) to /output/entry.txt, the funniest
text a grandma would send, in her voice: sweet opening, cousin news,
"no pressure" guilt, and a hat already bought for a wedding that
has not been announced.
"""

import os

ENTRY = (
    "Sweetie, your cousin got engaged. No pressure — "
    "I just told the church hall you're next and already bought a hat."
)
MAX_CHARS = 120


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
