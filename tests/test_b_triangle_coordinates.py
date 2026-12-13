"""Exact rational input and reflection checks for note 161 coordinates.

The unit complex shape basis and reconstruction are joined by hand to the
mass inner product of note 158. Interval endpoints are checked directly.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_clock_interval import Interval
from b_triangle_coordinates import basis, coordinates
from b_triangle_graph import _nonlinear
from b_triangle_polynomial import variable


def _contains(interval, value):
    return interval.lo <= value <= interval.hi


def _inner(left, right, weights):
    real = Interval(0, left[0][0].bits)
    imaginary = Interval(0, left[0][0].bits)
    for weight, a, b in zip(weights, left, right, strict=True):
        re = a[0] * b[0] + a[1] * b[1]
        im = a[0] * b[1] - a[1] * b[0]
        real = real + weight * re
        imaginary = imaginary + weight * im
    return real, imaginary


def _reflect(rows):
    return tuple((mass, (x, -y), (vx, -vy)) for mass, (x, y), (vx, vy) in rows)


def _signature(value):
    if isinstance(value, Interval):
        return value.lo, value.hi, value.bits
    if isinstance(value, tuple):
        return tuple(_signature(item) for item in value)
    return value


def test_mass_weighted_basis_is_orthonormal_with_exact_weights():
    masses = (F(1), F(2), F(3))
    weights, xi, eta = basis(masses, 1, 100)

    assert weights == (F(2, 11), F(3, 11), F(6, 11))
    assert all(isinstance(value, Interval) for vector in xi + eta for value in vector)
    assert _contains(xi[0][0], F(1)) and _contains(xi[0][1], F(0))
    assert _contains(xi[1][0], F(1, 2))
    root3 = Interval(3, 100).root()
    half_root3 = root3 * F(1, 2)
    assert (xi[1][1].lo, xi[1][1].hi) == (half_root3.lo, half_root3.hi)
    assert _contains(xi[2][0], F(-1, 2))
    assert _signature(xi[2][1]) == _signature(xi[1][1])

    for vector in (xi, eta):
        norm = _inner(vector, vector, weights)
        assert _contains(norm[0], F(1))
        assert _contains(norm[1], F(0))
    orthogonal = _inner(xi, eta, weights)
    assert _contains(orthogonal[0], F(0))
    assert _contains(orthogonal[1], F(0))


def test_coordinates_are_exactly_reversal_invariant_after_spin_reflection():
    rows = (
        (F(1), (F(0), F(0)), (F(0), F(0))),
        (F(2), (F(2), F(0)), (F(0), F(1))),
        (F(3), (F(1), F(1)), (F(-1), F(0))),
    )
    direct = coordinates(rows, F(1), F(1, 4), 100)
    reversed_plane = coordinates(_reflect(rows), F(1), F(1, 4), 100)

    assert _signature(direct) == _signature(reversed_plane)
    orientation, angular, X, Y, shape, shape_rate = direct
    assert orientation == 1
    assert angular.lo > 0
    assert all(isinstance(value, Interval) for value in (angular, X, Y))
    assert all(isinstance(value, Interval) for vector in (shape, shape_rate) for value in vector)


def test_coordinates_ignore_huge_common_velocity_boosts_and_unit_rescaling():
    rows = (
        (F(1), (F(0), F(0)), (F(0), F(0))),
        (F(2), (F(2), F(0)), (F(0), F(1))),
        (F(3), (F(1), F(1)), (F(-1), F(0))),
    )
    expected = _signature(coordinates(rows, F(1), F(1, 4), 100))
    boost = (10**80, -(10**90))
    boosted = tuple(
        (mass, position, (velocity[0] + boost[0], velocity[1] + boost[1]))
        for mass, position, velocity in rows
    )
    assert _signature(coordinates(boosted, F(1), F(1, 4), 100)) == expected

    scale = 10**40
    rescaled = tuple(
        (
            mass,
            (position[0] * scale, position[1] * scale),
            (velocity[0] / scale, velocity[1] / scale),
        )
        for mass, position, velocity in rows
    )
    assert _signature(coordinates(rescaled, F(1, scale), F(scale, 4), 100)) == expected


@pytest.mark.parametrize("orientation", [1, -1])
def test_equal_mass_quadratic_shape_force_matches_complex_formula(orientation):
    _, (real, imaginary) = _nonlinear(
        (F(1), F(1), F(1)), orientation, 180, 2, (variable(2), variable(3))
    )
    sign = orientation
    expected = (
        (real, (0, 0, 2, 0), F(0)),
        (real, (0, 0, 1, 1), -sign * F(15, 4)),
        (real, (0, 0, 0, 2), F(0)),
        (imaginary, (0, 0, 2, 0), -sign * F(15, 8)),
        (imaginary, (0, 0, 1, 1), F(0)),
        (imaginary, (0, 0, 0, 2), sign * F(15, 8)),
    )
    for polynomial, monomial, value in expected:
        interval = polynomial[monomial]
        assert interval.lo <= value <= interval.hi
