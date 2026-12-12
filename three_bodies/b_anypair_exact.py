"""Follow one start with the exact steps of `what_could_be_kept_map`, for `b_anypair_map.py`.

Writes every turn of the far body that the exact steps can place, with bounds on the energy margin
u of the pair that it left, to `data/b_anypair/<start>.csv`. Run it from the root of the repository:

    nice uv run python examples/three_bodies/b_anypair_exact.py 71 --time 100000 --seconds 1500
"""

import argparse
import csv
import time
from fractions import Fraction
from pathlib import Path

import what_could_be_kept_map as kept

OUT = Path(__file__).resolve().parent / "data" / "b_anypair"


def main():
    """Follow the start, save its turns, and print how the run ended."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("start")
    parser.add_argument("--time", type=Fraction, default=Fraction(100000))
    parser.add_argument("--seconds", type=int, default=1500)
    given = parser.parse_args()
    began = time.time()
    turns, ending, bits = kept.follow(kept._rows(given.start), given.time, seconds=given.seconds)
    OUT.mkdir(parents=True, exist_ok=True)
    columns = ["after", "before", "pair", "far"]
    for name in ("R", "r", "u", "v"):
        columns += [f"{name} least", f"{name} most"]
    with (OUT / f"{given.start}.csv").open("w", newline="") as file:
        table = csv.writer(file, lineterminator="\n")
        table.writerow(columns)
        for t in turns:
            cells = [str(t["after"]), str(t["before"]), t["pair"], t["far"]]
            for name in ("R", "r", "u", "v"):
                cells += kept._bounds(t[name])
            table.writerow(cells)
    with (OUT / "ends.csv").open("a", newline="") as file:
        csv.writer(file, lineterminator="\n").writerow(
            [given.start, len(turns), ending, bits, f"{time.time() - began:.0f}"]
        )


if __name__ == "__main__":
    main()
