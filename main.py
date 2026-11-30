#!/usr/bin/env python3
"""The Solana One-Liner Open — entry program.

Writes one line of copy pitching Solana to someone who has never
used the network. The harness reads the line from entry.txt inside
the output directory it provides (MAKEFUN_OUTPUT_DIR, "/output"
in the grading sandbox). Python standard library only, no network,
fully deterministic: the same line every run.
"""

import os
from pathlib import Path

# The pitch, written for this bounty: Solana settles payments
# before a card leaves the reader, at thousands of transactions
# a second, for less than a penny a time.
ENTRY = (
    "Solana settles your payment before your card leaves the reader, "
    "thousands of times a second, for less than a penny."
)


def output_dir() -> Path:
    """Return the directory the harness expects entry.txt in."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def validate(line: str) -> None:
    """Refuse to write a line that could not pass the gate."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    if line.strip() != line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single clean line")


def main() -> None:
    validate(ENTRY)
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
