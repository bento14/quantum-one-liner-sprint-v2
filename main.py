#!/usr/bin/env python3
"""Quantum One-Liner Sprint — writes one funny quantum line to /output/entry.txt.

The line is assembled in two parts: the setup (parallel computation) and the
punchline (the measurement), joined with a single space.
"""
import os

SETUP = "I calculated every possible answer in parallel,"
PUNCHLINE = "then measured myself and confidently picked the wrong one."

LINE = " ".join([SETUP, PUNCHLINE])

# Gate checks: UTF-8, 1-280 chars, one line, not only whitespace.
assert LINE.strip(), "line must not be only whitespace"
assert 1 <= len(LINE) <= 280, f"line must be 1-280 chars, got {len(LINE)}"
assert LINE.count("\n") == 0, "must be a single line"
LINE.encode("utf-8")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
print(f"wrote {len(LINE)} chars to /output/entry.txt")
