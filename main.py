#!/usr/bin/env python3
"""Write the Wi-Fi router's one-line excuse to the output file."""

import os
import sys

ENTRY = "I didn't drop you \u2014 my 2.4GHz light blinked SOS, panicked, and rebooted before my 5GHz side could talk it down."


def main() -> int:
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry must be 1-200 non-whitespace characters")
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
