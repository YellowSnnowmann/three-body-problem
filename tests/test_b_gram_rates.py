"""Exact column checks of the Gram projection in note 176.

The field calculation, reduction to a two-vector system and dynamical
bounds are hand joins to note 176. No external sources are used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_gram_field import matrix
from b_tilt_angle import rate_geometry
from b_tilt_shift import turn_coefficient


def _rates(masses, x):
    inner, _, _, _ = rate_geometry(masses)

    def centered(a, b, c):
        v = (a, b, a + b - c)
        mean = inner(v, (1, 1, 1))
        return tuple(x - mean for x in v)

    return (
        centered(x[0], x[4], 2 * x[1]),
        centered(x[2], x[6], x[3] + x[5]),
        centered(x[7], x[9], 2 * x[8]),
    )


def test_projected_gram_rates_on_each_column():
    for masses in ((1, 1, 1), (1, 2, 3), (2, 3, 7)):
        _, apply_b, _, _ = rate_geometry(masses)
        rational = matrix(masses, F(0))
        total = matrix(masses, F(1))
        for i in range(10):
            g, k, z = _rates(masses, tuple(F(i == j) for j in range(10)))
            bg = apply_b(g)
            a, b, c = _rates(masses, tuple(row[i] for row in rational))
            assert a == tuple(2 * x for x in k)
            assert b == tuple(x - y + F(3, 2) * t for x, y, t in zip(z, g, bg, strict=True))
            assert c == tuple(-2 * x for x in k)
            a, b, c = _rates(
                masses, tuple(u[i] - v[i] for u, v in zip(total, rational, strict=True))
            )
            assert not any(a + b)
            assert c == tuple(-3 * x for x in turn_coefficient(masses, bg, 1))
