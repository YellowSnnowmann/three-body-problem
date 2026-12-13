"""Exact rational enclosure checks for the logarithm in note 162."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_triangle_log import log_bounds


def test_log_bounds_at_one_and_two():
    assert log_bounds(1) == (F(0), F(0))
    lower, upper = log_bounds(2)
    t = F(1, 3)
    partial = sum(2 * t ** (2 * j + 1) / (2 * j + 1) for j in range(16))
    tail = 2 * t**33 / (33 * (1 - t**2))
    assert (lower, upper) == (partial, partial + tail)


def test_dyadic_reduction_is_additive_and_bounds_are_tight():
    lower_two, upper_two = log_bounds(2)
    lower_three, upper_three = log_bounds(3)
    lower_three_halves, upper_three_halves = log_bounds(F(3, 2))

    assert lower_three == lower_two + lower_three_halves
    assert upper_three == upper_two + upper_three_halves
    assert 0 < lower_three_halves < upper_three_halves < upper_two
    assert upper_three - lower_three < F(1, 10**14)


def test_near_one_and_large_rational_inputs_remain_ordered():
    for value in (F(1) + F(1, 10**30), F(7, 3), F(123456789, 17), F(2**90)):
        lower, upper = log_bounds(value)
        assert 0 <= lower <= upper
        assert upper - lower < F(1, 10**14)


def test_log_bounds_rejects_inexact_or_subunit_inputs():
    with pytest.raises(TypeError):
        log_bounds(1.5)
    with pytest.raises(ValueError):
        log_bounds(F(9, 10))
