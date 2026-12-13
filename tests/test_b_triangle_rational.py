"""Exact checks for rational interval obstruction certificates in note 164."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_triangle_rational import obstruction


def _check_certificate(interval, bound, certificate):
    lo, hi = interval
    left, right = certificate
    assert left < lo <= hi < right
    assert left.denominator <= bound
    assert right.denominator <= bound
    assert right.numerator * left.denominator - left.numerator * right.denominator == 1
    assert left.denominator + right.denominator > bound
    for denominator in range(1, bound + 1):
        first = (lo.numerator * denominator + lo.denominator - 1) // lo.denominator
        last = hi.numerator * denominator // hi.denominator
        assert first > last


def test_midpoint_candidate_inside_closed_interval_returns_none():
    assert obstruction(F(1, 3), F(2, 3), 3) is None
    assert obstruction(F(1, 2), F(1, 2), 5) is None


def test_positive_and_negative_farey_gaps_are_certified():
    positive = (F(41, 100), F(49, 100))
    negative = (F(-49, 100), F(-41, 100))

    positive_gap = obstruction(*positive, 5)
    negative_gap = obstruction(*negative, 5)

    _check_certificate(positive, 5, positive_gap)
    _check_certificate(negative, 5, negative_gap)
    assert positive_gap == (F(2, 5), F(1, 2))
    assert negative_gap == (F(-1, 2), F(-2, 5))


def test_integer_endpoint_gaps_work_for_both_signs():
    for interval in ((F(21, 10), F(11, 5)), (F(-11, 5), F(-21, 10))):
        certificate = obstruction(*interval, 1)
        _check_certificate(interval, 1, certificate)


def test_invalid_inputs_are_rejected():
    with pytest.raises(TypeError):
        obstruction(0.1, F(1, 5), 5)
    with pytest.raises(ValueError):
        obstruction(F(2, 3), F(1, 3), 5)
    with pytest.raises(ValueError):
        obstruction(F(0), F(1), 0)
