"""Exact threshold and order checks for note 163."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_triangle_separation


def test_threshold_uses_the_capped_height_reduction_exactly():
    assert b_triangle_separation.threshold(2, F(1, 2), F(1, 3), F(3, 2)) == F(1, 36 * 10**6)
    assert b_triangle_separation.threshold(1, 1, 100, 1) == F(1, 10**6)


@pytest.mark.parametrize("endpoint_order", (1, 3, 7))
def test_order_uses_a_strict_inequality_at_the_endpoint(endpoint_order):
    floor = F(3, 10 ** (19 + 5 * endpoint_order))
    threshold = b_triangle_separation.threshold(1, 1, floor, 1)
    assert threshold == F(3, 10 ** (25 + 5 * endpoint_order))
    assert b_triangle_separation.order(1, 1, floor, 1) == endpoint_order + 1


def test_order_handles_a_very_large_height_with_exact_integer_search():
    height = 10**1000
    target = b_triangle_separation.threshold(height, 1, 1, 1)

    assert target == F(1, 10**4006)
    assert b_triangle_separation.order(height, 1, 1, 1) == 797


@pytest.mark.parametrize("height", (0, -1))
def test_threshold_and_order_require_positive_height(height):
    with pytest.raises(ValueError):
        b_triangle_separation.threshold(height, 1, 1, 1)
    with pytest.raises(ValueError):
        b_triangle_separation.order(height, 1, 1, 1)


@pytest.mark.parametrize("height", (True, 1.0))
def test_threshold_and_order_reject_noninteger_height(height):
    with pytest.raises(TypeError):
        b_triangle_separation.threshold(height, 1, 1, 1)
    with pytest.raises(TypeError):
        b_triangle_separation.order(height, 1, 1, 1)


@pytest.mark.parametrize("index", range(3))
def test_threshold_and_order_require_positive_rational_scales(index):
    scales = [F(1), F(1), F(1)]
    scales[index] = F(0)
    with pytest.raises(ValueError):
        b_triangle_separation.threshold(1, *scales)
    with pytest.raises(ValueError):
        b_triangle_separation.order(1, *scales)


@pytest.mark.parametrize("index", range(3))
def test_threshold_and_order_reject_float_scales(index):
    scales = [F(1), F(1), F(1)]
    scales[index] = 0.5
    with pytest.raises(TypeError):
        b_triangle_separation.threshold(1, *scales)
    with pytest.raises(TypeError):
        b_triangle_separation.order(1, *scales)
