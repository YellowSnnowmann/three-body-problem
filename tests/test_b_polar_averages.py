"""Exact circle means for the polar terms in note 183."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_polar_averages import circle_average, polynomials, x, y


def test_circle_average_moments():
    assert circle_average({(0, 0, 2, 0): F(1)}) == {(0, 0, 0, 0): F(1, 2)}
    assert circle_average({(0, 0, 4, 0): F(1)}) == {(0, 0, 0, 0): F(3, 8)}
    assert circle_average({(0, 0, 2, 2): F(1)}) == {(0, 0, 0, 0): F(1, 8)}


def test_polar_averages():
    _, _, mean_f, mean_g, mixed, quadrupole = polynomials()
    assert mean_f == {}
    assert mean_g == {}
    assert mixed == {(1, 1, 0, 0): F(5, 16)}
    assert quadrupole == {(1, 1, 0, 0): F(15, 32)}


def test_parameter_symbols_are_distinct_from_circle_variables():
    assert circle_average(x) == {}
    assert circle_average(y) == {}
