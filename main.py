#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single original programmer horoscope line to entry.txt,
inside $MAKEFUN_OUTPUT_DIR when set, else ./output/entry.txt.
Deterministic, no network, no secrets, exit 0 always.
"""

import os
import sys

# One original horoscope line, written fresh for this entry.
# The joke turns on contrast: the stars grant one perfect shipping day,
# then switch sides and file a bug report — the universe as a QA engineer.
HOROSCOPE = (
    "Today the stars align, your tests pass, and your code ships "
    "\u2014 enjoy it, because tomorrow the stars will file "
    "a bug report against you."
)


def main() -> int:
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
            os.getcwd(), "output"
        )
        os.makedirs(out_dir, exist_ok=True)
        entry_path = os.path.join(out_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(HOROSCOPE + "\n")
    except Exception as exc:  # noqa: BLE001 - never fail the run
        try:
            sys.stderr.write("horoscope: failed to write entry: %s\n" % exc)
        except Exception:
            pass
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
