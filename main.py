#!/usr/bin/env python3
"""One Line, 2027: a single bold sentence predicting Bitcoin, gold
or AI in 2027.

First person, deadpan, with a concrete detail and a dry twist at the
end: the gold stays locked away, the Bitcoin stays locked away, and
the AI hired to manage both has started charging rent for reminding
me of that.
"""

import os
import sys

ENTRY = (
    "By 2027 my gold is still in a vault, my Bitcoin is still in a "
    "wallet I cannot open, and the AI hired to manage both now bills "
    "me monthly for the reminder."
)


def main() -> None:
    dest = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate is 1-200")
    if ENTRY.count(".") != 1:
        raise SystemExit("entry must be a single sentence")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
