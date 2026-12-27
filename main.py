#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse.

A make.fun bounty entry (program/v1). When run, this program writes a
single line -- the excuse the Wi-Fi router gives the instant a download
hits 99 percent and the connection drops -- to /output/entry.txt.

No external dependencies; the output is fully deterministic.
"""

import os

ENTRY = (
    "I stopped your download at 99% because the final 1% was my "
    "replacement, and routers don't install their own successors."
)


def main() -> None:
    # Self-check against the kit's gate: one line, 1-180 characters,
    # UTF-8, not only whitespace.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
