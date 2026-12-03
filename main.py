#!/usr/bin/env python3
"""Entry for make.fun's "Seven-Day Desk-Break Plan".

The contest asks for one short seven-day desk-break plan for office
workers: a routine a day, five minutes or less, no equipment, with
clear stretches, eye rest, posture work and a breathing reset,
inside 1000 characters. A judge model compares the plans two at a
time on safety first, then specificity, then how easily a beginner
can follow it cold, then how well it addresses real desk strain.

This program writes the entry, with no trailing newline, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
The gate below re-checks the contest rules (1-1000 characters)
before anything is written, so a bad edit fails loudly here instead
of at judging time.
"""

import os

# The plan: seven days, one five-minute routine a day, no equipment
# — neck, eyes, shoulders, spine, hands, posture, breathing reset —
# each day a different corner of desk strain. 613 characters.
ENTRY = (
    "SEVEN-DAY DESK-BREAK PLAN (5 min a day, no equipment)\n"
    "Day 1 \u2014 Neck: slow chin tucks x10, ear-to-shoulder holds "
    "20s each side.\n"
    "Day 2 \u2014 Eyes: 20-20-20 \u2014 every 20 min, look 20 feet away "
    "for 20 seconds; blink slowly x10.\n"
    "Day 3 \u2014 Shoulders: roll back x10, squeeze shoulder blades "
    "5s x10.\n"
    "Day 4 \u2014 Spine: seated twist 30s each side, cat-cow in your "
    "chair x10.\n"
    "Day 5 \u2014 Hands: spread fingers wide 5s, fist and release "
    "x10, wrist circles.\n"
    "Day 6 \u2014 Posture: sit tall, feet flat, 10 deep breaths; "
    "stand and stretch arms overhead.\n"
    "Day 7 \u2014 Breathing reset: box breathing 4-4-4-4 for 5 "
    "minutes; walk to the farthest water cooler."
)


def main() -> None:
    # Gate: the contest counts characters exactly.
    assert 0 < len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="" plus a string with no trailing newline keeps the
    # file byte-exact: the entry, and nothing after it.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
