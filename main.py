#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth: writes the chosen review to /output/entry.txt."""

import os

LINE = "The 21% oxygen atmosphere is quietly oxidizing every iron object I own; nothing in the manual mentions that \"breathable\" also means \"everything rusts.\""

# The sealed gate accepts UTF-8 text of 1 to 159 characters, not only whitespace.
assert 1 <= len(LINE) <= 159 and LINE.strip(), "entry line fails the gate"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
