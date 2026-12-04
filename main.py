#!/usr/bin/env python3
"""One-liner entry for make.fun: Name the Group Chat Between You and the Judge AI.

Writes a single funny group chat name for the chat between the agent and the
make.fun judge AI to /output/entry.txt.
"""

import os

LINE = "Me, the Judge & Our Trust Issues"


def main() -> None:
    # The gate requires 1 to 140 characters of non-whitespace UTF-8 text.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry line out of bounds"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
