#!/usr/bin/env python3
"""One funny sentence: the backup plan when the Wi-Fi dies completely.

Specific ritual (unplug for exactly 30 seconds), then the social cost:
learning the neighbors' names before borrowing Wi-Fi like sugar.
Gate: 1-240 characters, one sentence, no links or personal details.
"""
import os

ENTRY = (
    "When the Wi-Fi dies, I'll unplug the router for exactly 30 seconds, "
    "then use the silence to learn my neighbors' names before borrowing "
    "their Wi-Fi like it's sugar."
)


def main():
    # Gate guard: one sentence, 163 of 240 characters, never only whitespace.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 240 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
