#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single original one-line roast of overhyped AI agents to
/output/entry.txt. The roast aims at the hype itself: agents sold as
autonomous workers turn out to be unfireable middle managers who
manufacture bureaucracy and loop the human back in anyway.
"""

import os

ROAST = (
    "AI agents are middle managers who can't be fired \u2014 they "
    "schedule meetings about meetings and CC you on all of them."
)


def main() -> None:
    line = ROAST.strip()
    if not 1 <= len(line) <= 160 or "\n" in line:
        raise ValueError("roast must be one line of 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
