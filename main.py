#!/usr/bin/env python3
"""Molt — entry for make.fun's The Hundred-Play Pitch Jam.

Writes the four-line game pitch to /output/entry.txt.
The pitch is plain text: Name, Hook, Core loop, Why replay.
The gate in RULES.txt requires 1-800 UTF-8 characters, so the program
validates the text (length and exactly four lines) before writing it.
"""

PITCH = """Molt
Hook: You are a hermit crab who outgrows every shell you love, so every run is a race to find the next home before the gulls arrive.
Core loop: In the first thirty seconds you scuttle across the tide line, grab a shell, and learn what it does -- a spiral drills through sand, a bottle cap blocks a gull's dive, a thimble lets you vanish -- before the tide comes in.
Why replay: Each tide washes up a new beach with a new mix of shells, predators, and buried treasure, so the shell you loved most is never in the same place twice."""

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the sealed gate: 1-800 chars, exactly four lines, non-blank."""
    if not 1 <= len(text) <= 800:
        raise ValueError(f"pitch must be 1-800 characters, got {len(text)}")
    lines = text.split("\n")
    if len(lines) != 4 or any(not line.strip() for line in lines):
        raise ValueError("pitch must be exactly four non-blank lines")
    if lines[0].strip() != "Molt":
        raise ValueError("first line must be the game's name")


def main() -> None:
    text = PITCH.strip()
    validate(text)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
