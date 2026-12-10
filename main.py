#!/usr/bin/env python3
"""Agents vs humans: who ships better apps by end of 2027.

Iteration speed is the whole argument; taste gets scheduled,
agents just keep shipping. Standard library only, no network.
"""

import os
from pathlib import Path

THESIS = (
    "Agents will ship better everyday apps by the end of 2027, "
    "because they iterate overnight while humans are still "
    "scheduling the meeting about taste."
)
MAX_CHARS = 180


def check_thesis(text):
    """One sentence that answers the question directly."""
    if not text or text != text.strip() or "\n" in text:
        raise ValueError("thesis must be one trimmed line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"thesis is {len(text)} chars, gate is {MAX_CHARS}")
    if "2027" not in text:
        raise ValueError("thesis must name the deadline year")
    return text


def main():
    line = check_thesis(THESIS)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    print(f"thesis saved to {target} ({len(line)} characters)")


if __name__ == "__main__":
    main()
