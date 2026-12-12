#!/usr/bin/env python3
"""Emit a dying laptop's last words, after checking the entry gate."""

import sys
from pathlib import Path

# First draft kept in git history of the writing process is unnecessary;
# the line below is the performed version, voiced by the laptop itself.
LAST_WORDS = (
    "At 1%, I'm closing your 47 'read later' tabs forever — "
    "and the passwords die with me."
)

GATE_MIN = 1
GATE_MAX = 120


def check_gate(text: str) -> str:
    """Return text only if it is one non-blank line inside the gate."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(f"entry length {len(text)} outside {GATE_MIN}-{GATE_MAX}")
    return text


def destination(argv: list[str]) -> Path:
    # Optional override keeps local verification out of /output.
    return Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")


def main(argv: list[str] | None = None) -> int:
    target = destination(sys.argv if argv is None else argv)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(check_gate(LAST_WORDS) + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
