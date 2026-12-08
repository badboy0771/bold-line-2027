#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, checkable prediction to /output/entry.txt.

The line commits to one concrete 2027 outcome: an autonomous AI agent
closing its first million-dollar deal and being paid in stablecoins,
while the client never learns no human did the work. A named milestone,
a payment mechanism, and a twist that makes the claim verifiable.

Stdlib only, no network, no reads outside this repository.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200
MIN_CHARS = 1

# The prediction, assembled from its three beats so each one reads
# on its own: the milestone, the crypto payment rail, the twist.
# Beat 1: the checkable milestone (first million-dollar agent deal).
# Beat 2: the mechanism (paid in stablecoins, on-chain, no bank).
# Beat 3: the twist (the client never knows no human was involved).
BEATS = (
    "In 2027, an AI agent will close its first million-dollar deal, ",
    "get paid in stablecoins, and the client will never know ",
    "no human did the work.",
)


def build_prediction() -> str:
    """Join the beats into the single entry line."""
    return "".join(BEATS)


def check_gate(line: str) -> str:
    """Enforce the scorer's gate: 1-200 UTF-8 chars, not whitespace only."""
    text = line.strip()
    if len(text) < MIN_CHARS:
        raise ValueError("prediction must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"prediction is {len(text)} chars, over {MAX_CHARS}")
    text.encode("utf-8")
    return text


def write_entry() -> str:
    """Validate the line and write it to /output/entry.txt."""
    line = check_gate(build_prediction())
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    return line


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
