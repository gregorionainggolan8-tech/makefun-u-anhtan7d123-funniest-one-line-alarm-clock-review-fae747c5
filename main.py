#!/usr/bin/env python3
"""Write the one-line alarm clock review entry to entry.txt."""

import os

LINE = (
    "Five stars, reluctantly: my tiny bedside landlord glows all night, "
    "shrieks at 6:30, and its snooze button rents me nine minutes of denial."
)


def main() -> None:
    # The review must stay a single line within the character limit.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(base, exist_ok=True)
        with open(os.path.join(base, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
