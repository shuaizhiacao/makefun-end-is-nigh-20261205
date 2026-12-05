#!/usr/bin/env python3
"""Write the doomsday prediction to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "December 31, 2026 — New Year fireworks and the countdown "
    "confuse early-warning AI into launching everything."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip() + "\n"
    if not 1 <= len(text.strip()) <= 200:
        raise SystemExit(f"entry length {len(text.strip())} out of range")
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
