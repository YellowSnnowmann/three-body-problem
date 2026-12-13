"""Exact series and endpoint checks for the Taylor step in note 138."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))
from b_euler_time import _Series, step


def _inverse_coefficients(coefficients, power, order, unit):
    ops = []
    argument = _Series(ops, unit)
    padded = (*coefficients, *((F(0),) * (order + 1 - len(coefficients))))
    inputs = [(int(value * unit), 0) for value in padded]
    inverse = argument.inverse_power(power)
    for n in range(order + 1):
        argument.terms.append(inputs[n])
        for terms, rule in ops:
            terms.append(rule(n))
    return tuple(inverse.terms)


def _contains(ball, expected, unit):
    centre, error = ball
    return abs(F(centre, unit) - expected) <= F(error, unit)


def _ball_series_pair():
    unit = 2**40
    ops = []
    first, second = _Series(ops, unit), _Series(ops, unit)
    first.terms = [(2 * unit, unit // 8)]
    second.terms = [(3 * unit, unit // 10)]
    product = first * second
    scaled = first.scale(F(-3, 2))
    total = first + second
    for terms, rule in ops:
        terms.append(rule(0))
    return unit, first.terms[0], second.terms[0], product.terms[0], scaled.terms[0], total.terms[0]


def test_inverse_power_series_coefficients_are_enclosed_exactly():
    unit = 2**100
    reciprocal = _inverse_coefficients((F(1), F(1)), 2, 6, unit)
    assert all(_contains(ball, F((-1) ** n), unit) for n, ball in enumerate(reciprocal))

    three_halves = _inverse_coefficients((F(1), F(1)), 3, 5, unit)
    expected_unit = (F(1), -F(3, 2), F(15, 8), -F(35, 16), F(315, 128), -F(693, 256))
    assert all(
        _contains(ball, value, unit)
        for ball, value in zip(three_halves, expected_unit, strict=True)
    )


def test_nonunit_constant_inverse_power_coefficients():
    unit = 2**100
    coefficients = _inverse_coefficients((F(4), F(5)), 3, 4, unit)
    expected = (F(1, 8), -F(15, 64), F(375, 1024), -F(4375, 8192), F(196875, 262144))
    assert all(
        _contains(ball, value, unit) for ball, value in zip(coefficients, expected, strict=True)
    )


def test_product_scaling_and_sum_enclose_all_ball_endpoints():
    unit, a, b, product, scaled, total = _ball_series_pair()
    a_ends = (F(a[0] - a[1], unit), F(a[0] + a[1], unit))
    b_ends = (F(b[0] - b[1], unit), F(b[0] + b[1], unit))
    for left in a_ends:
        for right in b_ends:
            assert _contains(product, left * right, unit)
    for endpoint in a_ends:
        assert _contains(scaled, -F(3, 2) * endpoint, unit)
    for left in a_ends:
        for right in b_ends:
            assert _contains(total, left + right, unit)


def test_time_two_step_keeps_the_circular_equilibrium_inside_its_tolerance():
    tolerance = F(1, 10**24)
    end = step((F(0),) * 6, tolerance)
    assert max(map(abs, end)) <= tolerance


def test_step_rejects_bad_domains():
    with pytest.raises(TypeError, match="rational entries"):
        step((F(0),) * 5, 1)
    with pytest.raises(TypeError, match="rational entries"):
        step((F(0),) * 5 + (0.0,), 1)
    with pytest.raises(TypeError, match="positive rational"):
        step((F(0),) * 6, 0.5)
    with pytest.raises(ValueError, match="positive rational"):
        step((F(0),) * 6, 0)
    with pytest.raises(ValueError, match="time disc"):
        step((F(1, 10**35),) + (F(0),) * 5, F(1, 10**24))
