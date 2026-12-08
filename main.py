#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea to entry.txt. The idea targets the check-in
loop itself: a visible streak that levels up a streak badge, so every
daily check-in protects a level the holder can see and skipping a day
visibly costs one -- loss aversion aimed at more daily check-ins, with
the levelling badge driving more badge mints.

Output goes to MAKEFUN_OUTPUT_DIR when set, else /output, matching the
program/v1 harness contract (the entry program writes /output/entry.txt).
"""

import os

ENTRY_LINE = (
    "Add a visible 7-day check-in streak that levels up a streak badge "
    "and shows the flame on the holder's profile, so each daily check-in "
    "protects a level the holder can see and missing a day costs one."
)


def main() -> None:
    # Gate self-check: the sealed scorer accepts 1-240 UTF-8 characters,
    # not only white space, on a single line.
    if not 1 <= len(ENTRY_LINE) <= 240:
        raise ValueError("entry line must be 1-240 characters")
    if "\n" in ENTRY_LINE or not ENTRY_LINE.strip():
        raise ValueError("entry line must be a single non-blank line")
    if ENTRY_LINE.count(".") != 1 or not ENTRY_LINE.endswith("."):
        raise ValueError("entry line must be exactly one sentence")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
