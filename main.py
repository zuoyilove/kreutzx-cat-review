#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the entry text to /output/entry.txt. One line, 117 characters,
a cat's honest review of its human: warm laptop, prompt food service,
and one bare ankle left out of the duvet every night, like a tip.
Deterministic: the same line every run, no input, no network, no clock.
"""
import hashlib
import os

LINE = "Warm laptop, prompt food, and nightly one bare ankle dangles from the duvet like a tip; five stars, would bite again."


def main():
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    data = LINE.encode("utf-8")
    print(f"chars={len(LINE)} bytes={len(data)} md5={hashlib.md5(data).hexdigest()}")
    # Read-back verification: what landed on disk must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == LINE, "read-back mismatch"
    assert hashlib.md5(back.encode("utf-8")).hexdigest() == hashlib.md5(data).hexdigest()
    print("read-back OK")


if __name__ == "__main__":
    main()
