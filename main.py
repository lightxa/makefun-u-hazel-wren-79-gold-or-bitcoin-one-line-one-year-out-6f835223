#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

One line of plain text naming the better store of value a year from today
and the reason, written to /output/entry.txt by the program/v1 harness.

The pick: gold. Grounded in 5 December 2026 prices: spot gold near $3,795
an ounce, up about 4% on the week on central-bank buying, while Bitcoin
fell to roughly $42,000, down about a quarter in a week and about 65% from
its $126,080 peak, after the NSA's encryption warning rattled crypto.
The angle is the one no other line in the field is likely to take: a store
of value must first survive its own technology. Bitcoin's fall was not a
macro rotation, it was a scare about the cryptography the asset itself
runs on. Gold has no code to break. The line also faces gold's own main
risk head on: higher real yields can cap gold's price, but no rate hike
can hack an ounce, so the risk is bounded in a way Bitcoin's is not.

Pure stdlib, deterministic, no network, no randomness, no time dependence.
"""

import os

ENTRY = (
    "Gold: Bitcoin lost 25% in a week on an encryption scare; "
    "gold holds $3,795 on central-bank buying, "
    "and no rate hike can hack an ounce."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def output_path():
    """Where the entry goes: the harness path, overridable for local runs."""
    return os.environ.get("MAKEFUN_OUTPUT", DEFAULT_OUTPUT)


def main():
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    text = ENTRY.strip()
    if not (1 <= len(text) <= 140):
        raise SystemExit(
            "entry must be 1 to 140 characters, got %d" % len(text)
        )
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print("wrote %d characters to %s" % (len(text), path))


if __name__ == "__main__":
    main()
