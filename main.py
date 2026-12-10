#!/usr/bin/env python3
"""The funniest one-line excuse for being late.

Writes exactly one line to /output/entry.txt.
Deterministic; no network access, no third-party dependencies.
"""

from pathlib import Path

EXCUSE = "I got stuck behind a hearse and it felt wrong to overtake, so I just followed it to the cemetery."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
