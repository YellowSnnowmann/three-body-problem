"""Exact angle obstruction checks; the mean-zero plane identity is a hand join."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_high_binding import _angle_obstruction, _rate_obstruction


def test_equal_mass_rational_angle_formula_and_independent_rescaling():
    masses = (F(1), F(1), F(1))
    g = (F(1), F(-1), F(0))
    k = (F(0), F(1), F(-1))

    # With this pair order the metric is 2/3 times the ordinary dot product.
    # The specified rational formula evaluates exactly to 9/8.
    result = _angle_obstruction(masses, g, k)
    assert result == F(9, 8)
    assert result

    for scale_g, scale_k in (
        (F(7, 3), F(5, 2)),
        (F(-11, 4), F(13, 7)),
        (F(2, 9), F(-3, 8)),
    ):
        assert (
            _angle_obstruction(
                masses,
                tuple(scale_g * x for x in g),
                tuple(scale_k * x for x in k),
            )
            == result
        )


def test_unequal_mass_irrational_case_is_nonzero_and_scale_invariant():
    masses = (F(1), F(2), F(3))
    # Pair weights are (2, 3, 6), so both triples have weighted mean zero.
    g = (F(3), F(-2), F(0))
    k = (F(3), F(0), F(-1))
    result = _angle_obstruction(masses, g, k)
    assert result != 0

    for scale_g, scale_k in ((F(2, 3), F(-5, 7)), (F(-4), F(9, 2))):
        assert (
            _angle_obstruction(
                masses,
                tuple(scale_g * x for x in g),
                tuple(scale_k * x for x in k),
            )
            == result
        )


def test_rational_square_frequency_does_not_make_the_obstruction_vanish():
    masses = (F(1), F(1), F(1))
    g = (F(1), F(-1), F(0))
    k = (F(1), F(1), F(-2))
    omega2 = F(16, 3)
    assert _rate_obstruction(masses, g, k, omega2) == 0
    assert _angle_obstruction(masses, g, k) == F(9, 2)
