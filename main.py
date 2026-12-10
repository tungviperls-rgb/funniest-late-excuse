#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line -- a first-person late excuse with a proper
name (Mimi), a time (7:40) and a physical piece of evidence
(chopsticks) -- to entry.txt in the output directory.
"""

import os

EXCUSE = (
    "My cat Mimi knocked my keys down the drain at 7:40, "
    "so I fished them out with chopsticks and missed the 8 o'clock bus."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
