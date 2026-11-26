"""Rejected Olympic Sports: write one funny one-line sport to /output/entry.txt."""

import os

LINE = "Competitive Parallel Parking: one space, six drivers, gold to whoever fits first without apologising to the car behind."


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1 to 200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
