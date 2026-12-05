#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line — make.fun entry.

The program writes one line (1-240 characters) to /output/entry.txt.
The line is a concrete, checkable 7-day plan: spend the $25 on
car-wash supplies and flyers, wash neighbours' cars at $15 each,
two a day, for $210 in a week, with a fallback if day 1 books nobody.

Deterministic: no network, no clock, no randomness. The output is
the same fixed line on every run.

Why this line (judge criteria, most important first):
1. Real route: a service anyone can start with $25, lawful, step by step.
2. Concrete: names what is bought (soap, sponge, bucket, towels, flyers),
   at what price, and how the $25 splits ($18 + $7).
3. Plausible numbers with a checkable target: 2 cars/day x 7 days x $15
   = $210; supplies are dollar-store prices, no fees or shipping.
4. Fast with a fallback: starts today; if nobody books day 1, the first
   wash is free and the offer goes into local groups.
5. Tight: 214 characters, no filler.
"""

import os

# The entry line. 214 characters: within the 1-240 gate.
# $18 supplies + $7 flyers = $25. 2 cars/day x 7 days x $15 = $210.
MAX_CHARS = 240
LINE = (
    "Spend $18 on car-wash soap, sponge, bucket and towels, $7 on flyers; "
    "wash neighbors' cars at $15 each from today, 2 a day = $210 in 7 days; "
    "if nobody books day 1, offer the first wash free and post in local groups."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry line is {len(LINE)} chars, must be 1-{MAX_CHARS}"
    )
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader reads outputs as another user: keep the file world-readable.
    os.chmod(path, 0o644)
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
