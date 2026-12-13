"""Exact low-order Taylor references for the planar triangle step, note 158.

The force model and Taylor remainder interpretation are hand joins in note
158. This test checks only its time-one Taylor polynomial, with no tail term.
No outside source is used.
"""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_triangle_time


def _add(left, right):
    return tuple(a + b for a, b in zip(left, right, strict=True))


def _subtract(left, right):
    return tuple(a - b for a, b in zip(left, right, strict=True))


def _scale(scalar, vector):
    return tuple(scalar * value for value in vector)


def _force(vector):
    norm2 = sum(value * value for value in vector)
    radius = isqrt(norm2.numerator)
    assert F(radius) ** 2 == norm2
    return _scale(F(1, radius**3), vector)


def _force_derivative(vector, direction):
    norm2 = sum(value * value for value in vector)
    radius = isqrt(norm2.numerator)
    assert F(radius) ** 2 == norm2
    dot = sum(a * b for a, b in zip(vector, direction, strict=True))
    return _subtract(
        _scale(F(1, radius**3), direction),
        _scale(3 * dot / radius**5, vector),
    )


def _rhs(state, weights):
    x = tuple(state[0:2])
    y = tuple(state[2:4])
    v = tuple(state[4:6])
    w = tuple(state[6:8])
    m0, m1, m2 = weights
    difference = _subtract(y, x)
    fx, fy, fd = _force(x), _force(y), _force(difference)
    rhs_v = _add(
        _add(x, (2 * v[1], -2 * v[0])),
        _add(_scale(-(m0 + m1), fx), _scale(m2, _subtract(fd, fy))),
    )
    rhs_w = _add(
        _add(y, (2 * w[1], -2 * w[0])),
        _add(_scale(-(m0 + m2), fy), _scale(m1, _scale(-1, _add(fd, fx)))),
    )
    return (*v, *w, *rhs_v, *rhs_w)


def _directional_rhs(state, weights, direction):
    x = tuple(state[0:2])
    y = tuple(state[2:4])
    dv = tuple(direction[4:6])
    dw = tuple(direction[6:8])
    dx = tuple(direction[0:2])
    dy = tuple(direction[2:4])
    m0, m1, m2 = weights
    difference = _subtract(y, x)
    d_difference = _subtract(dy, dx)
    dfx = _force_derivative(x, dx)
    dfy = _force_derivative(y, dy)
    dfd = _force_derivative(difference, d_difference)
    derivative_v = _add(
        _add(dx, (2 * dv[1], -2 * dv[0])),
        _add(_scale(-(m0 + m1), dfx), _scale(m2, _subtract(dfd, dfy))),
    )
    derivative_w = _add(
        _add(dy, (2 * dw[1], -2 * dw[0])),
        _add(_scale(-(m0 + m2), dfy), _scale(m1, _scale(-1, _add(dfd, dfx)))),
    )
    return (*dv, *dw, *derivative_v, *derivative_w)


def _reference(start, weights, order):
    first = _rhs(start, weights)
    result = _add(start, first)
    if order == 2:
        second = _directional_rhs(start, weights, first)
        result = _add(result, _scale(F(1, 2), second))
    return result


def test_time_one_order_one_and_two_match_exact_rational_references():
    # The three initial separation lengths are 3, 4, and 5.
    start = tuple(map(F, (3, 0, 0, 4, F(1, 7), F(-2, 9), F(3, 11), F(2, 13))))
    weights = (F(1, 2), F(1, 3), F(1, 6))
    assert sum(weights) == 1

    for order in (1, 2):
        end, error = b_triangle_time.endpoint(start, weights, order, 128)
        reference = _reference(start, weights, order)
        assert len(end) == 8
        assert error >= 0
        assert all(abs(value - exact) <= error for value, exact in zip(end, reference, strict=True))
