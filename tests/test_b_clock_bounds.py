"""Transverse first-leg certificates with physical bounds in note 131.

The clock error, sign argument and physical interpretation are hand joins
to notes 122 and 131. All comparisons here are exact. No external source.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_clock_trip import certify


@pytest.mark.parametrize(
    ("masses", "direction", "tangent", "answer", "radius", "duration"),
    [
        ((1, 1, 6), (1, 2, 2), (2, 1, -2), "escape", 200, 240000),
        ((1, 1, 6), (2, 1, 2), (1, 2, -2), "return", 1297, 10100000),
        ((F(1, 4), F(3, 4), 7), (1, 2, 2), (2, 1, -2), "escape", 385, 885000),
        ((F(1, 4), F(3, 4), 7), (2, 2, 1), (2, -1, -2), "return", 193, 222000),
    ],
)
def test_transverse_launch_bounds(masses, direction, tangent, answer, radius, duration):
    n = 10**60
    outer = tuple(F(n * n * x, 3) for x in direction)
    velocity = tuple(
        F(4 * (99 * x + 20 * y), 303 * n) for x, y in zip(direction, tangent, strict=True)
    )
    assert sum(x**2 for x in outer) == n**4
    assert sum(v**2 for v in velocity) == F(16, n**2)
    result = certify(masses, (1, 0, 0), (0, 1, 0), outer, velocity, F(1, 1000))
    assert result is not None and result.outcome == answer
    assert result.order == 9
    assert n**2 <= result.radius_bound < radius * n**6
    assert 0 < result.time_bound < duration * n**11
