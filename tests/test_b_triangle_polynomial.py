"""Exact sparse polynomial arithmetic for the Taylor work in note 161."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_clock_interval import Interval
from b_triangle_polynomial import (
    add,
    constant,
    derivative,
    evaluate,
    homogeneous,
    multiply,
    power_series,
    scale,
    variable,
)


def test_sparse_operations_truncate_differentiate_and_select_degree():
    x, y, w1 = variable(0), variable(1), variable(2)
    polynomial = add(scale(multiply(x, x, 3), 2), scale(multiply(x, y, 3), 3), w1)

    assert polynomial == {
        (2, 0, 0, 0): 2,
        (1, 1, 0, 0): 3,
        (0, 0, 1, 0): 1,
    }
    assert multiply(add(constant(1), x), multiply(y, y, 2), 2) == {(0, 2, 0, 0): 1}
    assert derivative(polynomial, 0) == {
        (1, 0, 0, 0): 4,
        (0, 1, 0, 0): 3,
    }
    assert homogeneous(polynomial, 1) == {(0, 0, 1, 0): 1}
    assert evaluate(polynomial, (F(1, 2), F(1, 3), F(2), F(0))) == F(3)


def test_binomial_power_series_has_exact_fraction_coefficients():
    x, y = variable(0), variable(1)
    series = power_series(add(x, y), F(-3, 2), 2)

    assert series == {
        (0, 0, 0, 0): 1,
        (1, 0, 0, 0): F(-3, 2),
        (0, 1, 0, 0): F(-3, 2),
        (2, 0, 0, 0): F(15, 8),
        (1, 1, 0, 0): F(15, 4),
        (0, 2, 0, 0): F(15, 8),
    }


def test_interval_coefficients_and_points_enclose_exact_evaluation():
    x, y = variable(0), variable(1)
    coefficient = Interval(F(1, 3), 80)
    polynomial = add(scale(multiply(x, y, 2), coefficient), scale(x, F(2, 5)))
    point = (Interval(F(2, 7), 80), Interval(F(3, 8), 80), F(0), F(0))
    result = evaluate(polynomial, point)
    exact = F(1, 3) * F(2, 7) * F(3, 8) + F(2, 5) * F(2, 7)

    assert isinstance(result, Interval)
    assert result.lo <= exact <= result.hi

    interval_series = power_series(scale(x, coefficient), F(-3, 2), 3)
    approximation = evaluate(interval_series, (F(1, 10), F(0), F(0), F(0)))
    rational_series = evaluate(
        power_series(scale(x, F(1, 3)), F(-3, 2), 3),
        (F(1, 10), F(0), F(0), F(0)),
    )
    assert isinstance(approximation, Interval)
    assert approximation.lo <= rational_series <= approximation.hi


def test_power_series_requires_absent_constant_term():
    with pytest.raises(ValueError, match="constant"):
        power_series(constant(F(1, 2)), F(-3, 2), 4)
