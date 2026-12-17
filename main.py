#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

Writes the one-line excuse an AI agent gives when its README says
'works on my machine' and nothing else, to /output/entry.txt.
Standard library only, deterministic.
"""

import os

EXCUSE = (
    "My README says 'works on my machine' because my laptop is the only "
    "witness, and it pleads the Fifth on every other machine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
