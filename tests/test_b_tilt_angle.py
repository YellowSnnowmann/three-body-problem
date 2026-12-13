"""Arithmetic checks on the two directions of note 168.

Nonvanishing for every rational direction and the dynamical implication
are hand joins. No external sources are used.
"""

import sys
from fractions import Fraction as F
from itertools import permutations
from math import isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_high_binding import classify
from b_tilt_angle import obstruction
from b_triangle_tilt import section
from b_triangle_tilt_force import violation
from test_b_triangle_tilt_force import _VECTOR, _case


def test_parallel_and_orthogonal_equal_mass_directions():
    heights = (1, 1, 0)
    assert obstruction((1, 1, 1), heights, heights) == -F(729, 4)
    assert obstruction((1, 1, 1), heights, (1, -1, 0)) == F(81, 8)
    with pytest.raises(ValueError, match="nonconstant"):
        obstruction((1, 1, 1), heights, (4, 4, 4))


def test_invariance_of_the_mass_field_norm():
    masses = (1, 2, 3)
    heights, rates = (1, 1, 0), (1, -1, 0)
    result = obstruction(masses, heights, rates)
    assert result == -F(13527467613, 24226299904)
    edges = ((0, 1), (0, 2), (1, 2))
    for perm in permutations(range(3)):
        order = tuple(edges.index(tuple(sorted((perm[i], perm[j])))) for i, j in edges)
        assert result == obstruction(
            tuple(17 * masses[i] for i in perm),
            tuple(3 * heights[i] + 1 for i in order),
            tuple(5 - F(7, 11) * rates[i] for i in order),
        )


def _launch(n):
    base, _, _, old = _case()
    a = F(1, 10**n)
    scale = 10 ** (n + 10)
    gravity = F(isqrt(2 * scale**2) + 1, scale)
    floor = F(isqrt(2 * (scale * 10**n) ** 2 // (10**n + 1) ** 2), scale)
    normal = (1, -1, -1)
    rows = []
    for m, q, v in base:
        speed = tuple(
            v[i] + (a / 2 - old / 5) * q[i] + (a - old) * q[0] * normal[i] / 100 for i in range(3)
        )
        rows.append((m, q, speed))
    h2 = section(rows, gravity, floor)[3]
    factor = h2 / (312 * 10**35)
    return (
        [
            (m, q, tuple(v[i] + factor * vector[i] for i in range(3)))
            for (m, q, v), vector in zip(rows, _VECTOR, strict=True)
        ],
        gravity,
        floor,
    )


def _value(rows):
    def rate(i, j):
        _, x, u = rows[i]
        _, y, v = rows[j]
        return sum((x[k] - y[k]) * (u[k] - v[k]) for k in range(3))

    return obstruction((1, 2, 3), (1, 1, 0), (rate(0, 1), rate(0, 2), rate(1, 2)))


def test_arbitrarily_small_scale_with_the_same_two_directions():
    first, g, d = _launch(41)
    value = _value(first)
    assert 624721 < value * 10**40 < 624722
    assert classify(first, g, d) is None
    for n in (72, 90):
        rows, g, d = _launch(n)
        assert _value(rows) == value
        assert not violation(rows, g, d)
        assert classify(rows, g, d) == "hit"
