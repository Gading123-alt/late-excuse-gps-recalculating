#!/usr/bin/env python3
"""Funniest one-line excuse for being late (120-character gate).

Angle: not traffic, not the alarm — the GPS that keeps saying
"recalculating" until waiting for it feels like emotional support.
One image, twist at the end, lands in one breath.
"""

import os

ENTRY = "My GPS kept saying 'recalculating,' so I waited until it felt ready to talk."
MAX_CHARS = 120


def main() -> None:
    ENTRY.encode("utf-8")  # gate requires valid UTF-8
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
