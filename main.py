#!/usr/bin/env python3
"""Write a one-star review of the Moon to /output/entry.txt."""

import os

ENTRY = "One star. The Moon drifts 3.8 cm farther away every year and won't say why. Slowest breakup in history."


def main():
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
