#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send.

Writes a single unsendable line to entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR. The joke stacks three exact office
moments into one breath: a nephew's promotion, a 2am file named
final_v7_REAL, and an idea coming back wearing someone else's name.
Standard library only; no network, no randomness, same output
every run.
"""

import os

# Draft placeholder, replaced below once the wording settled:
# the spreadsheet question is the detail that makes the nephew
# real, and "by lunch" gives the theft a timestamp.
ENTRY = (
    "Congrats on promoting your nephew — at your 2am "
    "'final_v7_REAL, tiny tweak?' ping he asked me what a "
    "spreadsheet was, then presented my idea as his by lunch."
)


def main() -> None:
    line = ENTRY.strip()
    assert line, "the line must not be empty"
    assert "\n" not in line and "\r" not in line, "exactly one line"
    assert len(line) <= 200, "at most 200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
