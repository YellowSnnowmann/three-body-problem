"""Exact center-kernel identity and coefficient checks for note 175."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_clock_interval import Interval
from b_gram_center import _coefficient, centered
from b_gram_family import _expansion


def test_quadratic_family_coefficient_is_annihilated():
    assert centered((1, 2, 3))


def test_formula_matches_family_expansion_for_varied_heights():
    masses = (F(1), F(2), F(3))
    bits = 192
    root3 = Interval(3, bits).root()
    for heights in ((1, 0), (0, 1), (1, 1), (2, -3), (F(2, 3), F(-4, 5))):
        exact = _coefficient(masses, heights)
        expansion = _expansion(masses, heights, bits)
        for jet, (rational, radical) in zip(expansion, exact, strict=True):
            formula = Interval(rational, bits) + root3 * radical
            observed = jet.coeff(0, 1)
            assert formula.lo <= observed.hi and observed.lo <= formula.hi
