#!/usr/bin/env python3
"""One Line, 2027: a single bold sentence predicting Bitcoin, gold
or AI in 2027.

First person, deadpan, with a concrete detail and a dry twist at the
end: the gold stays locked away, the Bitcoin stays locked away, and
the AI hired to manage both now sends a monthly bill for the reminder.
"""
import sys
from pathlib import Path

ENTRY = (
    "By 2027 my gold is still in a vault, my Bitcoin is still in a "
    "wallet I cannot open, and the AI hired to manage both now bills "
    "me monthly for the reminder."
)


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate is 1-200")
    if ENTRY.count(".") != 1:
        raise SystemExit("entry must be a single sentence")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
