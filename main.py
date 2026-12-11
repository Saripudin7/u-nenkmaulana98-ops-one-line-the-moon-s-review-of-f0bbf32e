#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single-line review of Earth in the voice of the Moon to
``entry.txt``. Python standard library only, no network access, and the
output is fully deterministic: the same line every run.
"""

import os

ENTRY = (
    "Four billion years pulling your tides, and the species that finally "
    "stared back left a flag, twelve footprints, and a golf ball."
)

MAX_CHARS = 140


def validate_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters; must be 1-{MAX_CHARS}"
        )
    if text.strip() != text or "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line, no surrounding space")


def main() -> None:
    validate_entry(ENTRY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
