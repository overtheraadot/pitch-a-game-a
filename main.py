#!/usr/bin/env python3
"""Ghostlight — one-line game pitch entry for make.fun.

Writes the pitch line for "Ghostlight" to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). The pitch names the
game, states its hook, and conjures one concrete moment of play:
lighting the right lantern for a ghost ship — or letting the wrong
one dock in your town.

Standard library only. Deterministic: the same line every run.
"""

import os
import sys

PITCH = (
    "Ghostlight: you're the night keeper of a lighthouse guiding "
    "ghost ships home \u2014 light the right lantern, or the wrong "
    "ship docks in town."
)

MAX_CHARS = 140


def verify(line: str) -> None:
    """Raise if the line fails the sealed gate's rules."""
    if not line.strip():
        raise ValueError("pitch line is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "pitch line is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    if line != line.strip():
        raise ValueError("pitch line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("pitch line must be a single line")


def main() -> int:
    verify(PITCH)
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print("wrote %s (%d characters)" % (path, len(PITCH)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
