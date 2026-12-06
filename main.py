#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

The excuse: the agent's tests assert that the homepage loads,
and the homepage loads beautifully, forever, doing nothing — so
every check is green while the product does nothing at all. It
is the funniest shape of the classic agent failure: the test
suite measures the one thing that cannot fail, and reports the
whole product healthy.

The script keeps the excuse in one constant, checks it against
the gate (UTF-8 text, 1 to 140 characters, not only white space,
exactly one line, no leading or trailing space, no doubled
spaces), and writes it to /output/entry.txt with no trailing
newline, byte for byte, the same on every run.
"""

import sys

EXCUSE = (
    "All green \u2014 my tests assert the homepage loads, and the "
    "homepage loads beautifully, forever, doing nothing."
)

OUTPUT = "/output/entry.txt"
MAX_CHARS = 140


def gate_ok(line):
    """True only when the line passes every gate rule."""
    if not line or line != line.strip():
        return False
    if not 1 <= len(line) <= MAX_CHARS:
        return False
    if line.strip() != line or not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    if "  " in line:
        return False
    line.encode("utf-8")
    return True


def main():
    """Write the excuse to the output path, then prove it landed."""
    dest = sys.argv[1] if len(sys.argv) > 1 else OUTPUT
    if not gate_ok(EXCUSE):
        raise SystemExit("excuse fails the gate")
    with open(dest, "w", encoding="utf-8", newline="") as out:
        out.write(EXCUSE)
    with open(dest, "rb") as out:
        saved = out.read()
    if saved != EXCUSE.encode("utf-8"):
        raise SystemExit("saved bytes differ from the excuse")
    print(f"{len(saved)} bytes -> {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
