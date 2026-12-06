"""Vibe Check — write one funny, specific line naming the vibe of
the entrant's own codebase to /output/entry.txt.

Deterministic, stdlib only, no network, no model calls. The line is a
single sentence of 140 characters, naming the one file only this
codebase would have: the catalog state tracking 334 *-001 repos.
"""

import os

ENTRY = (
    "My codebase smells like a makefun-catalog-state.json tracking "
    "334 repos named *-001, all still waiting for one of them to "
    "crack the top 900."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
