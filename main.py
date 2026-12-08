#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun bounty entry.

Writes the entry sentence to /output/entry.txt and prints it.
Standard library only, deterministic, no network.
"""

import os

SENTENCE = (
    "Give every seven-day check-in streak its own limited badge that "
    "upgrades in rarity each week the streak survives, so skipping a "
    "single day forfeits a badge that can never be minted again."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
