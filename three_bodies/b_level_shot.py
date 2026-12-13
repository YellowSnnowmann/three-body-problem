"""Find exact safe sections for the one-shot level estimates of note 111.

I read the level intervals in ``b_match_level.py``, the energy and interval
operations in ``what_could_be_kept_map.py``, and the seeded draw interface in
``any_start_map.py``. Their connection to the section inequalities of note
111 is a hand join. No external sources are used.
"""

import csv
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import any_start_map
import b_match_level
import what_could_be_kept_map as kept
from b_critical_energy import _fraction
from j_monotone_map import angular_momentum_squared

DATA = Path(__file__).parent / "data"


def _section(rows, level, floor):
    """Find the first power-of-four section satisfying one candidate's bounds."""
    i, j = level.pair
    k = 3 - i - j
    masses = tuple(F(mass) for mass, _, _ in rows)
    kappa = masses[i] + masses[j]
    c = masses[k]
    n = masses[i] * masses[j] / kappa
    f = c * kappa
    b = level.b
    if not (b.lo > floor and b.hi < 2 * b.lo):
        return None

    L = kept._Iv(angular_momentum_squared(rows)).root()
    e = (1 - floor / b) / 2
    s = (kappa * b * (1 - e.square())).root()
    a = 3 * b.hi
    h0 = (L.hi + n * s.hi) / f
    W = -kept.energy(rows).hi
    if s.lo <= 0 or W <= 0:
        return None
    if W * a <= n * kappa:
        return None
    if W * floor**2 - n * kappa * floor + n * s.lo**2 / 2 <= 0:
        return None
    inner_speed = (kappa / b * e.square()).lo
    if inner_speed <= 0:
        return None

    S = 1
    while True:
        if 4 * a >= S or S - a <= floor:
            S *= 4
            continue
        delta = 30 * c * a**2 / (S * isqrt(S))
        if delta >= s.lo:
            S *= 4
            continue
        H = h0 + n * delta / f
        C = 3 * a**2 / (1 - a / S) ** 4
        if F(1, 4) <= H**2 / S + C / S**2:
            S *= 4
            continue
        P = W - f / (S - a)
        if P <= 0 or P * a <= n * kappa:
            S *= 4
            continue
        if P * floor**2 - n * kappa * floor + n * (s.lo - delta) ** 2 / 2 <= 0:
            S *= 4
            continue
        if inner_speed <= f / n * (F(4, S) + h0**2 / S**2):
            S *= 4
            continue
        return S


def sections(rows, floor=F(1, 1000)):
    """Return the first safe power-of-four section, or None, per pair."""
    floor = _fraction(floor)
    if floor <= 0:
        raise ValueError("floor must be positive")
    levels = b_match_level.levels(rows)
    return tuple(_section(rows, level, floor) for level in levels)


def scan():
    """Return ``{draw: sections}`` for the 195 historical unresolved starts."""
    path = DATA / "what_staying_needs.csv"
    results = {}
    with path.open(newline="") as source:
        for row in csv.DictReader(source):
            number = int(row["number"])
            results[number] = sections(any_start_map.draw("litmas", number))
    if len(results) != 195:
        raise ArithmeticError(f"expected 195 draws, found {len(results)}")
    return results


def main():
    """Print the number of certified pairs and largest safe section."""
    result = scan()
    counts = Counter(sum(section is not None for section in values) for values in result.values())
    largest = max(
        (section for values in result.values() for section in values if section), default=None
    )
    print(f"draws: {len(result)}")
    print(f"draw counts by certified pairs: {dict(sorted(counts.items()))}")
    print(f"largest section: {largest}")


if __name__ == "__main__":
    main()
