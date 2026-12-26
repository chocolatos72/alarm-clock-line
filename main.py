#!/usr/bin/env python3
"""One Line You Say to Your Alarm Clock.

Writes the line to entry.txt inside $MAKEFUN_OUTPUT_DIR,
or /output when that is not set.
"""

import os

# The classic five-more-minutes bargain: sleep now, and a
# completely different, responsible person wakes up instead.
# 75 characters, inside the 1-160 character gate.
LINE = "Five more minutes, and I'll become a completely different person. Probably."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
