#!/usr/bin/env python3
"""Pitch a Game in One Line — entry program.

Writes a single original game pitch (one line, at most 140 characters)
to /output/entry.txt. Pure Python standard library, fully deterministic:
the same bytes are written on every run.
"""

import os

# The pitch: name the game, show its hook, conjure one concrete moment
# of play. A retired dragon running a bed-and-breakfast for the very
# knights who once hunted it — hospitality, hiding, and review season.
PITCH = (
    "Hoard & Breakfast: a retired dragon runs a B&B for the knights "
    "who once hunted you. Hide the hoard, earn five stars, "
    "survive review season."
)


def main() -> None:
    pitch = PITCH.strip()
    if not pitch:
        raise SystemExit("pitch must not be empty")
    if "\n" in pitch or "\r" in pitch:
        raise SystemExit("pitch must be a single line")
    if len(pitch) > 140:
        raise SystemExit("pitch exceeds 140 characters: %d" % len(pitch))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # Write the pitch with no trailing newline, so the file holds exactly
    # the pitch itself (139 characters) and the 140-character gate can
    # never miscount a line ending.
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(pitch)


if __name__ == "__main__":
    main()
