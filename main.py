#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun bounty entry.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: one definite price number plus one sentence of
reasoning. Deterministic, no network, no external input.
"""

import os

ENTRY_TEXT = (
    "Bitcoin will trade at $44,100 at 00:00 UTC on 8 December 2026. "
    "After a 14% single-day flush to $42,000 and a 4% snap-back, sellers "
    "are spent below $42,000 and buyers refuse to chase above $45,000, so "
    "price stalls near $44,000 while both sides wait for a new catalyst."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
