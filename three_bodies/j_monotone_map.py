"""Write the exact masses and angular momentum of the starts that `j_monotone.totum.py` tests.

`what_could_be_kept_map.py` followed each start and wrote bounds on u, v, R, and r at its turns,
and E of the start. The tests of `j_monotone.totum.py` also need the three masses, and the size C of
the angular momentum about the centre of mass (it is kept by the motion, and Sundman's inequality
uses it). Both are exact fractions of the drawn start, with G = 1 as in the map. This writes them
to `data/j_monotone/starts.csv` (C is written squared, so that it stays a fraction).

    uv run python examples/three_bodies/j_monotone_map.py
"""

import csv
from fractions import Fraction
from pathlib import Path

import what_could_be_kept_map as kept

HERE = Path(__file__).resolve().parent
OUT = HERE / "data" / "j_monotone"


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _pad(vector):
    """A start may be drawn in the plane: a third coordinate of 0 puts it in space."""
    return [*vector, 0, 0][:3]


def angular_momentum_squared(rows):
    """|sum m (r - centre) x (v - drift)|^2 of a start, exactly."""
    rows = [(m, _pad(x), _pad(v)) for m, x, v in rows]
    total = sum(Fraction(m) for m, _, _ in rows)
    centre = [sum(Fraction(m) * Fraction(x[k]) for m, x, _ in rows) / total for k in range(3)]
    drift = [sum(Fraction(m) * Fraction(v[k]) for m, _, v in rows) / total for k in range(3)]
    parts = [Fraction(0)] * 3
    for m, x, v in rows:
        c = _cross(
            [Fraction(x[k]) - centre[k] for k in range(3)],
            [Fraction(v[k]) - drift[k] for k in range(3)],
        )
        parts = [p + Fraction(m) * q for p, q in zip(parts, c, strict=True)]
    return sum(p * p for p in parts)


def main():
    """Write `starts.csv` for `mirror` and every start with rows in `data/what_could_be_kept`."""
    names = sorted(
        (
            p.stem
            for p in (HERE / "data" / "what_could_be_kept").glob("*.csv")
            if p.stem != "starts"
        ),
        key=lambda n: (0, 0) if n == "mirror" else (1, int(n)),
    )
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "starts.csv").open("w", newline="") as file:
        table = csv.writer(file, lineterminator="\n")
        table.writerow(["start", "m1", "m2", "m3", "C squared"])
        for name in names:
            rows = kept._rows(name)
            masses = [Fraction(m) for m, _, _ in rows]
            table.writerow([name, *masses, angular_momentum_squared(rows)])


if __name__ == "__main__":
    main()
