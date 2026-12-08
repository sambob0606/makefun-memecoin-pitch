#!/usr/bin/env python3
"""One-Line Memecoin Pitch -- SockCoin ($SOCK).

Writes a single invented memecoin pitch to /output/entry.txt.
Standard library only; deterministic; no network access.

The pitch:
    SockCoin ($SOCK): the only memecoin guaranteed to lose exactly one
    of every pair, just like your laundry.
"""

import os

NAME = "SockCoin"
TICKER = "$SOCK"
SETUP = "the only memecoin guaranteed to lose exactly one of every pair"
PUNCHLINE = "just like your laundry"

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def build_pitch() -> str:
    """Compose the one-line pitch from its setup and punchline."""
    return f"{NAME} ({TICKER}): {SETUP}, {PUNCHLINE}."


def main() -> None:
    text = build_pitch()
    if not 1 <= len(text) <= 160:
        raise SystemExit(
            f"pitch is {len(text)} characters, outside the 1-160 gate"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("pitch must be a single line")
    if not text.strip():
        raise SystemExit("pitch is blank")
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit(
            "round-trip check failed: entry.txt does not match the pitch"
        )
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
