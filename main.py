#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

One joke line, in the voice of a GPS unit speaking to a driver who is
completely lost. The program writes exactly that line to /output/entry.txt.
"""

import os

JOKE = (
    "You have arrived at your destination. I have no idea where this is, "
    "but the little blue dot looks thrilled, so let's call it a win."
)


def main() -> None:
    line = JOKE.strip()
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
