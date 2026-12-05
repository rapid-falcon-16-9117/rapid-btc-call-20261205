#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry: writes one committed Bitcoin price call."""

import os

LINE = "Bitcoin bounces from the $41,541 low to $48,000 by Monday: a $3.7B liquidation flush cleared leveraged longs, and fear at 9 is capitulation, not a top."


def main() -> None:
    text = LINE.strip()
    if not text:
        raise SystemExit("entry line must not be blank")
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"entry line must be 1-160 characters, got {len(text)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
