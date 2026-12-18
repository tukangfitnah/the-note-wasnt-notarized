#!/usr/bin/env python3
"""Write the midnight-fridge one-liner to /output/entry.txt.

The scene is specific: a cheesecake in the fridge carries a warning
note addressed to Dan, the household's known midnight raider. Dan eats
it anyway, and his defence is pure loophole logic -- a sticky note is
not a legal instrument. The twist lands on the last word, with no
explanation after it.
"""

import os

# Intent: keep the legal-loophole defence deadpan and final -- the
# word "notarized" is the punch, so nothing after it explains the joke.
LINE = (
    "At 12:07 I ate the cheesecake marked 'Dan, we talked about "
    "this' — the note wasn't notarized."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one non-empty line of 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
