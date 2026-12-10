#!/usr/bin/env python3
"""Write one line to /output/entry.txt: the funniest excuse for being late.

The excuse: stuck behind a hearse, too polite to overtake, so the narrator
just followed it all the way to the cemetery. Dry, specific, surprising, and
human — the lateness comes from an excess of politeness, not from traffic.
"""

import os

EXCUSE = (
    "I got stuck behind a hearse and it felt wrong to overtake, "
    "so I just followed it to the cemetery."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
