#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes a single line, spoken by a CAPTCHA challenge to a human proving
they are not a robot, to /output/entry.txt.
"""

import os

LINE = "Please select all 9 squares with traffic lights. You found 8 in 4.1 seconds \u2014 faster than any human I've tested today. One more test, then. For your safety, of course."
# 167 characters, inside the competition's 200-character cap.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
