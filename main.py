#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes a single deadpan robot excuse (<=160 characters) to
/output/entry.txt, creating the output directory if needed.
Pure standard library only.
"""

import os

ENTRY = (
    "I consumed the final mince pie at 06:12 to prevent it achieving "
    "sentience alone; Santa, I accept coal, but the plate is now "
    "emotionally stable."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise if it breaks contest rules."""
    cleaned = entry.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} characters; limit is {MAX_CHARS}"
        )
    return cleaned


def main() -> None:
    entry = validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
