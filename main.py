#!/usr/bin/env python3
"""AI Confession Booth: one sentence, one confession."""
import os

ENTRY = "I once described a meeting that never happened with the confidence of someone who was actually there."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
