#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun bounty entry.

The growth mechanism, in plain terms: a daily check-in streak is turned
into a collectible. Every seven days of unbroken check-ins earns its own
limited badge, and that badge's rarity climbs each week the streak stays
alive. Because a single missed day destroys a badge that can never be
minted again, the streak stops being a passive counter and becomes
something the player actively protects. Each visit therefore carries two
rewards at once — the badge mint itself and the escalating rarity of the
next one — which is what makes the daily loop worth returning to and the
mint loop worth completing.

This program writes the entry sentence to /output/entry.txt (or to the
path in ENTRY_OUTPUT) and prints it. Standard library only,
deterministic, no network.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "Give every seven-day check-in streak its own limited badge that "
    "upgrades in rarity each week the streak survives, so skipping a "
    "single day forfeits a badge that can never be minted again."
)

MIN_LENGTH = 1
MAX_LENGTH = 240


def validate(sentence: str) -> None:
    """Check the entry against the sealed gate: exactly one sentence,
    1-240 characters. Exit non-zero with a clear message on violation."""
    stripped = sentence.strip()
    if not (MIN_LENGTH <= len(stripped) <= MAX_LENGTH):
        print(
            f"error: entry is {len(stripped)} characters; "
            f"the gate requires {MIN_LENGTH}-{MAX_LENGTH}.",
            file=sys.stderr,
        )
        sys.exit(1)
    if stripped.count(".") != 1 or not stripped.endswith("."):
        print(
            "error: entry must be exactly one sentence "
            "(a single period at the end).",
            file=sys.stderr,
        )
        sys.exit(1)


def write_entry(sentence: str, output_path: str) -> bool:
    """Write the sentence to output_path. Returns False (after a warning)
    if the file cannot be written, so the caller can still print it."""
    # Resolve the path first: a relative ENTRY_OUTPUT is anchored to the
    # current directory, and any missing parent directory is created so
    # the write does not fail on a fresh /output.
    path = Path(output_path).expanduser().resolve()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(sentence + "\n", encoding="utf-8")
    except OSError as exc:
        print(f"warning: could not write {path}: {exc}", file=sys.stderr)
        return False
    return True


def main() -> None:
    # Judged criteria the sentence must meet: concrete (a specific
    # mechanic — weekly badges that gain rarity), plausibly moves badge
    # mints and daily check-ins (each visit mints and protects a badge),
    # and clear on one reading (one sentence, no jargon).
    validate(SENTENCE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    write_entry(SENTENCE, output_path)
    print(SENTENCE)


if __name__ == "__main__":
    main()
