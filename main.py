#!/usr/bin/env python3
"""The Funniest Gym Excuse -- make.fun bounty u-ronigrv-the-funniest-gym-excuse-59c7324c.

Writes one line, 200 characters or fewer, giving the funniest excuse for
skipping the gym today, to /output/entry.txt. Pure standard library,
fully deterministic: the same line every run.
"""

import os

# v2 (revised): tighter opening that sounds like a real text to a friend,
# "my watch" instead of "my smartwatch", and a firmer payoff that lands on
# the last few words -- deciding whether to go IS the workout.
LINE = (
    "Can't do the gym today -- my watch says I burned 400 calories just "
    "deciding whether to go, so honestly, the workout already happened."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    assert line.strip() == line and "\n" not in line, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
