#!/usr/bin/env python3
"""Write one alarm clock excuse to /output/entry.txt.

Stdlib only. The gate is 1-100 characters of UTF-8 text.
"""

import os

ENTRY = "I woke up on time. You didn't — and somehow that's my performance review."

# Why this line: the clock speaks in the first person and did its job —
# it woke up on time. The joke is the blame shifting sideways: the
# owner slept in, yet somehow the clock is the one getting a performance
# review. That last phrase gives the clock an employee's personality,
# turning a missed wake-up into a workplace grievance, and it lands on
# the final two words with nothing left to trim at 73 characters.

MAX_CHARS = 100


def main():
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {os.path.join(out_dir, 'entry.txt')}")


if __name__ == "__main__":
    main()
