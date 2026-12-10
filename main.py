"""One-line prediction for 2027: Bitcoin and AI.

The entry is one honest, checkable sentence set: a Bitcoin year-end
price call for 2027, a share-of-payments call for AI agents, and a
human-oversight note. It is written as a single line to /output/entry.txt
and must stay within the 200-character limit for the bounty.
"""

import os

ENTRY = (
    # $94,000 is a round-number year-end call, not a precise forecast;
    # "1 in 4" puts a checkable share on agent-settled payments.
    "Bitcoin likely closes 2027 near $94,000. "
    "Agents settle 1 in 4 on-chain payments. "
    "Mine still asks me first."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
