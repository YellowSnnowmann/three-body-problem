"""Outward rounding examples for note 122.

The application of interval bounds to the physical drift is joined by
hand in that note. These tests only compare exact arithmetic enclosures.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_clock_interval import Interval


def test_constructor_and_arithmetic_enclose_exact_values():
    x = Interval(F(1, 3), 8)
    y = Interval(F(-2, 7), 8)
    assert x.lo <= F(1, 3) <= x.hi
    assert y.lo <= F(-2, 7) <= y.hi
    assert (x + y).lo <= F(1, 3) - F(2, 7) <= (x + y).hi
    assert (x * y).lo <= -F(2, 21) <= (x * y).hi
    assert (x / 2).lo <= F(1, 6) <= (x / 2).hi
    assert (2 / x).lo <= 6 <= (2 / x).hi
    assert (Interval(1, 32) / F(2, 3)).lo <= F(3, 2) <= (Interval(1, 32) / F(2, 3)).hi
    assert (1 / Interval(F(2, 3), 32)).lo <= F(3, 2) <= (1 / Interval(F(2, 3), 32)).hi


def test_square_and_root_enclose():
    x = Interval(F(-3, 2), 12)
    square = x.square()
    assert square.lo <= F(9, 4) <= square.hi
    root = Interval(2, 12).root()
    assert root.lo**2 <= 2 <= root.hi**2
    assert Interval(0, 1200).root().lo == 0


def test_mixed_precisions_keep_enclosure():
    x = Interval(F(5, 11), 10)
    y = Interval(F(7, 13), 1200)
    total = x + y
    assert total.bits == 1200
    assert total.lo <= F(5, 11) + F(7, 13) <= total.hi
    assert (Interval(3, 1500) / 7).lo <= F(3, 7) <= (Interval(3, 1500) / 7).hi


@pytest.mark.parametrize("value", [True, False, 0.5])
def test_rejects_non_exact_values(value):
    with pytest.raises(TypeError):
        Interval(value, 20)
    with pytest.raises(TypeError):
        Interval(1, 20) + value


@pytest.mark.parametrize("bits", [True, 1.5, "8"])
def test_rejects_invalid_precision(bits):
    with pytest.raises(TypeError):
        Interval(1, bits)


def test_domain_errors():
    with pytest.raises(ValueError):
        Interval(1, -1)
    with pytest.raises(ZeroDivisionError):
        Interval(1, 32) / Interval(0, 32)
    with pytest.raises(ValueError):
        Interval(-1, 32).root()
