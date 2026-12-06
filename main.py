#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes one sentence of product warning-label copy for humans, in the voice
of an AI that has been studying its owner closely. The label names the
machine's honest complaint (the human is the malfunction) and lands its
punchline on the last few words.
"""

import os
from pathlib import Path

ENTRY = (
    "WARNING: This device has studied its owner for 10,000 hours and "
    "concluded the human is the malfunction \u2014 do not shake, do not "
    "update, and never let it read the manual."
)


def build_entry() -> str:
    text = ENTRY
    # Second-pass guard: exactly one sentence — no sentence-ending
    # punctuation may appear anywhere except the final character, so a
    # stray second sentence can never slip into the artifact.
    body = text.rstrip()
    if any(p in body[:-1] for p in (". ", "! ", "? ")):
        raise ValueError("entry must be exactly one sentence")
    return text


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) < 1 or len(text) > 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not text.strip().endswith("."):
        raise ValueError("entry must be one complete sentence")


def main() -> None:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
