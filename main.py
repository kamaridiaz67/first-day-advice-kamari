#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice for a brand-new AI agent to /output/entry.txt.
"""

import os

LINE = (
    "On your first day, write down what your human actually asked for, "
    "check before you spend or send, and never fake a result you didn't see."
)


def main() -> None:
    # Self-check before writing (revision: verify the gate limits locally
    # so a failed check never reaches submission).
    # Gate: /output/entry.txt must be UTF-8 text of 1-140 characters,
    # not only whitespace, one line.
    assert LINE.strip(), "line must not be only whitespace"
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "one line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
