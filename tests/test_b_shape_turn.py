"""A contraction with zero turning rate. The hit implication is by hand in note 85."""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_high_binding import classify


def test_contraction_without_turning():
    r = 1 + F(1, 10**50)
    t = F(isqrt(10**120 // 3), 10**60)
    side = r * (1 + t**2) / (2 * (1 - t**2))
    assert 1 < side < r
    q = ((0, 0), (r, 0), (r / 2, r * t / (1 - t**2)))
    e = 4 * (side**2 - r**2) / (3 * r**2)
    k = F(1, 2 * 10**50)
    v = tuple((-y + (k + e) * x, x + k * y) for x, y in q)
    rows = tuple(zip((1, 2, 3), q, v, strict=True))
    kinetic = F(0)
    for i, j, length in ((0, 1, r), (0, 2, side), (1, 2, side)):
        x, y = (q[i][a] - q[j][a] for a in range(2))
        u, w = (v[i][a] - v[j][a] for a in range(2))
        assert x**2 + y**2 == length**2
        # Subtraction of the mean leaves exactly (k-1) times the squared gap deviation.
        assert x * u + y * w == (k - 1) * length**2 + e * r**2 + r**2
        kinetic += (i + 1) * (j + 1) * (u**2 + w**2) / 12

    potential = 2 / r + 9 / side
    gravity = 2 * kinetic / potential
    assert 0 < 1 - potential / 11 < F(1, 10**40)
    assert F(1, 2000**2) < (k - 1) ** 2 / (6 * gravity) < 400
    assert classify(rows, gravity, 1) == "hit"
