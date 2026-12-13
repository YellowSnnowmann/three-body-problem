"""Pair invariants in note 164. Their dynamical interpretation is a hand join."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_triangle_level import invariants


def test_pair_invariants_ignore_boost_and_orient_reflection():
    rows = (
        (1, (0, 0), (0, 0)),
        (2, (2, 1), (0, 1)),
        (3, (1, 3), (-1, 0)),
    )

    expected = (1, F(1, 24), F(124, 11), F(17, 264), (F(8), F(4)))
    assert invariants(rows, 1, F(1, 4)) == expected

    boosted = tuple(
        (mass, position, (velocity[0] + 10, velocity[1] - 7)) for mass, position, velocity in rows
    )
    assert invariants(boosted, 1, F(1, 4)) == expected

    reflected = tuple(
        (mass, (position[0], -position[1]), (velocity[0], -velocity[1]))
        for mass, position, velocity in rows
    )
    assert invariants(reflected, 1, F(1, 4)) == (-1, *expected[1:])
