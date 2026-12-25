"""Santa's GPS, after the ninth wrong roof.

Nine corrections were offered tonight. Nine corrections were
ignored. The little sat-nav on the sleigh dashboard has done
the maths, reached its limit, and quietly changed policy.
This program writes its final verdict to the output file.
"""

import os
import sys

LINE = (
    "Recalculating: you ignored nine turns, Santa; "
    "I am navigating by spite now."
)


def output_path():
    """Return where the entry text belongs.

    The grader mounts its output directory at /output. Locally,
    a plain output folder beside the working directory keeps a
    smoke test from touching anything important.
    """
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def check_line(line):
    """Hold the line to the brief: twelve words, one breath."""
    words = line.split()
    if len(words) != 12:
        raise SystemExit(f"twelve words required, found {len(words)}")
    if not 1 <= len(line) <= 200:
        raise SystemExit("line falls outside the character gate")
    if "\n" in line:
        raise SystemExit("the GPS speaks one line, never two")


def main():
    check_line(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
