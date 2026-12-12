"""Exact initial signs of the pair Kepler-energy rates in note 108.

I read the exact draw and energy conventions in ``any_start_map.py`` and
``what_could_be_kept_map.py``. Joining the stated rate formula to the
differentiated Kepler energies is by hand. No external sources are used.
"""

import csv
from collections import Counter
from pathlib import Path

import any_start_map
from b_critical_energy import _fraction
from what_could_be_kept_map import PAIRS


def _sign_rate(p, q, first_r2, second_r2):
    """Sign ``p/first_r2**(3/2) - q/second_r2**(3/2)`` by signed squaring."""
    if p == 0:
        return -1 if q > 0 else 1 if q < 0 else 0
    if q == 0:
        return 1 if p > 0 else -1
    if (p > 0) != (q > 0):
        return 1 if p > 0 else -1
    comparison = p**2 * second_r2**3 - q**2 * first_r2**3
    if not comparison:
        return 0
    sign = 1 if comparison > 0 else -1
    return sign if p > 0 else -sign


def initial_signs(rows):
    """Return exact derivative signs for the three specific pair energies.

    ``rows`` has three ``(mass, position, velocity)`` entries in a common
    two or three dimensional space. Any exact collision is rejected.
    """
    try:
        rows = tuple(rows)
    except TypeError as exc:
        raise ValueError("expected three body rows") from exc
    dims = {len(v) for _, p, u in rows for v in (p, u)}
    if len(rows) != 3 or dims not in ({2}, {3}):
        raise ValueError("expected three bodies in two or three dimensions")
    rows = tuple(
        (_fraction(mass), tuple(map(_fraction, position)), tuple(map(_fraction, velocity)))
        for mass, position, velocity in rows
    )
    if any(mass <= 0 for mass, _, _ in rows):
        raise ValueError("positive masses required")

    positions = tuple(row[1] for row in rows)
    velocities = tuple(row[2] for row in rows)
    distance_squares = {}
    for i, j in PAIRS:
        delta = tuple(x - y for x, y in zip(positions[i], positions[j], strict=True))
        distance_squares[i, j] = sum(x * x for x in delta)
    if any(distance == 0 for distance in distance_squares.values()):
        raise ValueError("colliding input rows")

    signs = []
    for i, j in PAIRS:
        k = 3 - i - j
        relative_velocity = tuple(x - y for x, y in zip(velocities[j], velocities[i], strict=True))
        k_from_j = tuple(x - y for x, y in zip(positions[k], positions[j], strict=True))
        k_from_i = tuple(x - y for x, y in zip(positions[k], positions[i], strict=True))
        P = sum(x * y for x, y in zip(relative_velocity, k_from_j, strict=True))
        Q = sum(x * y for x, y in zip(relative_velocity, k_from_i, strict=True))
        first = tuple(sorted((k, j)))
        second = tuple(sorted((k, i)))
        signs.append(_sign_rate(P, Q, distance_squares[first], distance_squares[second]))
    return tuple(signs)


def sample_counts():
    """Count starts by how many of their three initial rates are zero."""
    path = Path(__file__).parent / "data" / "what_staying_needs.csv"
    counts = Counter({number: 0 for number in range(4)})
    with path.open(newline="") as source:
        for row in csv.DictReader(source):
            starts = any_start_map.draw("litmas", int(row["number"]))
            zero_rates = sum(sign == 0 for sign in initial_signs(starts))
            counts[zero_rates] += 1
    return counts
