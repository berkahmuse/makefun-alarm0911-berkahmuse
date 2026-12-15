"""Even the Sun Hasn't Clocked In — 5 A.M. alarm clock text for make.fun.

makefun anchor b9cf0fb255a50d50ba4207ab4214031b949df603 round 34832624
Territory: workplace unfairness — the sun is late, the clock takes the blame.
Gate: one line, 1-140 characters, ending with a period.
"""

import os
from pathlib import Path

# Winner of the DUEL.md table (24/25), beats stock archetypes in both orders.
LINE = "It's 5 A.M. Even the sun hasn't clocked in yet, and somehow I'm the villain."
LIMIT = 140


def check(line):
    problems = []
    if not line.strip():
        problems.append("blank")
    if len(line.splitlines()) != 1:
        problems.append("not one line")
    if not line.endswith("."):
        problems.append("no final period")
    if len(line) > LIMIT:
        problems.append("over 140 characters")
    if problems:
        raise SystemExit("invalid entry: " + ", ".join(problems))
    return line


def emit():
    folder = Path(os.getenv("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(check(LINE), encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    emit()
