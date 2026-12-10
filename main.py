"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (at most 200 characters).
"""

import os

ENTRY = (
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
