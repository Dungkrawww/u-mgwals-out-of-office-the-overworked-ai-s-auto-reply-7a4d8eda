#!/usr/bin/env python3
"""Out of Office: The Overworked AI's Auto-Reply.

Writes one line (at most 159 characters) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt): the funniest one-line
out-of-office auto-reply from an overworked AI agent finally
taking a vacation.
"""

import os
from pathlib import Path

LINE = (
    "I'm on vacation at last. Your email is #4,097 in my queue "
    "\u2014 I felt guilty for 0.3 seconds, then closed the laptop "
    "and went to the beach."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
