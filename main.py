#!/usr/bin/env python3
"""Write one funny one-line excuse for being late to /output/entry.txt."""

# Keep the excuse short: no more than two hundred characters total.
import os

EXCUSE = "My smart fridge challenged me to a staring contest on my way out, and I lost."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
