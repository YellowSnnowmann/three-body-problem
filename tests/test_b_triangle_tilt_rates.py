"""Exact tilt weights and centered pair rates for note 167."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_triangle_tilt_rates import rates

ROWS = (
    (1, (1, 0, 0), (0, 1, 2)),
    (2, (0, 1, 0), (-1, 0, -1)),
    (3, (0, 0, 1), (1, -1, 0)),
)


def _reverse_tilt(rows):
    return tuple(
        (
            mass,
            position,
            tuple(velocity[a] - 2 * F(1, 3) * sum(velocity[i] for i in range(3)) for a in range(3)),
        )
        for mass, position, velocity in rows
    )


def test_rates_are_exact_and_invariant_to_boost_and_tilt_reversal():
    expected = (
        1,
        (F(275, 101), F(99, 101), F(44, 101)),
        (F(243, 10201), F(34992, 10201), F(9747, 10201)),
        (-1, -1, 1),
    )
    assert rates(ROWS, 1, 1) == expected

    boosted = tuple(
        (mass, position, (velocity[0] + 7, velocity[1] - 4, velocity[2] + 9))
        for mass, position, velocity in ROWS
    )
    assert rates(boosted, 1, 1) == expected
    assert rates(_reverse_tilt(ROWS), 1, 1) == expected


def test_zero_tilt_is_rejected():
    planar = tuple(
        (
            mass,
            position,
            tuple(velocity[a] - F(1, 3) * sum(velocity) for a in range(3)),
        )
        for mass, position, velocity in ROWS
    )
    with pytest.raises(ValueError, match="positive tilt"):
        rates(planar, 1, 1)
