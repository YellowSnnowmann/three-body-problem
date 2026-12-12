"""Exact truncated series operations."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_field as field
import b_euler_series as series


def test_add_subtract_scale_and_padding():
    a = (F(1, 2), F(2, 3))
    b = (F(3, 4), F(-1, 3), F(5, 7))
    assert series.add(a, b, 3) == (F(5, 4), F(1, 3), F(5, 7), F(0))
    assert series.subtract(a, b, 2) == (F(-1, 4), F(1), F(-5, 7))
    assert series.scale(a, F(3, 2), 3) == (F(3, 4), F(1), F(0), F(0))


def test_multiply_and_power():
    a = (F(1), F(1))
    assert series.mul(a, a, 3) == (F(1), F(2), F(1), F(0))
    assert series.power(a, 4, 4) == (F(1), F(4), F(6), F(4), F(1))
    assert series.power(a, 0, 3) == (F(1), F(0), F(0), F(0))


def test_inverse_and_root():
    a = (F(1), F(1))
    inverse = series.inv(a, 5)
    assert inverse == (F(1), F(-1), F(1), F(-1), F(1), F(-1))
    assert series.mul(a, inverse, 5) == (F(1), F(0), F(0), F(0), F(0), F(0))
    square_root = series.root(a, F(1), 4)
    assert square_root == (F(1), F(1, 2), F(-1, 8), F(1, 16), F(-5, 128))
    assert series.mul(square_root, square_root, 4) == (F(1), F(1), F(0), F(0), F(0))


def test_composition_and_reversion():
    inner = (F(0), F(1), F(1))
    assert series.compose((F(1), F(2), F(3)), inner, 4) == (F(1), F(2), F(5), F(6), F(3))
    polynomial = (F(0), F(1), F(1))
    inverse = series.revert(polynomial, 5)
    assert inverse == (F(0), F(1), F(-1), F(2), F(-5), F(14))
    assert series.compose(polynomial, inverse, 5) == (F(0), F(1), F(0), F(0), F(0), F(0))


def test_field_coefficients():
    rate, one, zero = field.RATE, field.ONE, field.ZERO
    polynomial = (zero, one, one)
    inverse = series.revert(polynomial, 4)
    assert series.compose(polynomial, inverse, 4) == (zero, one, zero, zero, zero)
    square_root = series.root((one, one), one, 3)
    assert series.mul(square_root, square_root, 3) == (one, one, zero, zero)
    reciprocal = series.inv((one, rate), 3)
    assert series.mul((one, rate), reciprocal, 3) == (one, zero, zero, zero)


def test_domain_checks():
    with pytest.raises(ValueError):
        series.power((F(1),), -1, 2)
    with pytest.raises(ValueError):
        series.inv((F(0), F(1)), 2)
    with pytest.raises(ValueError):
        series.root((F(1), F(1)), F(-1), 2)
    with pytest.raises(ValueError):
        series.compose((F(1), F(1)), (F(1), F(1)), 2)
    with pytest.raises(ValueError):
        series.revert((F(1), F(1)), 2)
    with pytest.raises(ValueError):
        series.add((), (), -1)
