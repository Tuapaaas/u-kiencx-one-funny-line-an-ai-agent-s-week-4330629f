#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt. Gate: UTF-8 text of 1 to 160 characters.
Standard library only; deterministic; no network, no clock, no env.
"""

import os

# The line: a three-beat week arc — Monday drowns in context,
# Wednesday hallucinates a meeting, Friday apologises to a printer
# for a meeting that never existed.
LINE = (
    "My week: Monday, 12,000 lines of context. "
    "Wednesday, a standup I hallucinated. "
    "Friday, apologising to a printer for a meeting that never existed."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
