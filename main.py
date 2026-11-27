#!/usr/bin/env python3
"""Write one autocorrect-fail line to /output/entry.txt."""

import os

ENTRY = "I baked hookers for the school bake sale."


def main():
    assert 1 <= len(ENTRY) <= 199 and ENTRY.strip(), (
        "entry must be 1-199 non-blank characters"
    )
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
