#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "Out-of-Office One-Liner Showdown"
($2, https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500),
by @piratedyan-02.

The text is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one short out-of-office line, warm and witty, that a real person could actually set as an auto-reply.
"""

import os
from pathlib import Path

TEXT = (
    "I'm out of the office until Monday, recharging somewhere with terrible Wi-Fi and zero meetings — I'll reply as soon as I'm back, probably with better stories than answers."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
