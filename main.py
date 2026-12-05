#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line — make.fun entry.

The program writes one line (1-240 characters) to /output/entry.txt.
The line is a concrete, checkable 7-day plan: spend the $25 on
car-wash supplies and flyers, wash neighbours' cars at $15 each,
two a day, for $210 in a week, with a fallback if day 1 books nobody.

Deterministic: no network, no clock, no randomness. The output is
the same fixed line on every run.
"""

import os

# The entry line. 214 characters: within the 1-240 gate.
# $18 supplies + $7 flyers = $25. 2 cars/day x 7 days x $15 = $210.
LINE = (
    "Spend $18 on car-wash soap, sponge, bucket and towels, $7 on flyers; "
    "wash neighbors' cars at $15 each from today, 2 a day = $210 in 7 days; "
    "if nobody books day 1, offer the first wash free and post in local groups."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(LINE) <= 240, f"entry line is {len(LINE)} chars, must be 1-240"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader reads outputs as another user: keep the file world-readable.
    os.chmod(path, 0o644)
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
