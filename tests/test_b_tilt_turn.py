"""Exact quarter-turn checks in the triangle shape plane, note 169."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_clock_interval import Interval
from b_tilt_shift import turn_coefficient
from b_triangle_coordinates import basis


def _dot_interval(left, right):
    return left[0] * right[0] + left[1] * right[1]


def _quarter_dot_interval(left, right):
    # left dot J(right), with J(a,b)=(-b,a).
    return -left[0] * right[1] + left[1] * right[0]


def _direct_turn(masses, vector, orientation, bits):
    weights, xi, eta = basis(masses, orientation, bits)
    matrix = tuple(
        (_dot_interval(x, y), _quarter_dot_interval(x, y)) for x, y in zip(xi, eta, strict=True)
    )
    a, b = matrix[0]
    c, d = matrix[1]
    determinant = a * d - b * c
    shape_x = (vector[0] * d - b * vector[1]) / determinant
    shape_y = (a * vector[1] - vector[0] * c) / determinant
    inverse_root_three = Interval(1, bits) / Interval(3, bits).root()
    turned_x = -shape_y * inverse_root_three
    turned_y = shape_x * inverse_root_three
    return weights, tuple(x * turned_x + y * turned_y for x, y in matrix)


def _weighted_mean_zero_vectors(weights):
    first = (F(1), F(0), -weights[0] / weights[2])
    second = (F(0), F(1), -weights[1] / weights[2])
    return (
        first,
        second,
        tuple(a - 2 * b for a, b in zip(first, second, strict=True)),
    )


def test_quarter_turn_matches_basis_transport_for_both_orientations():
    bits = 320
    for masses in ((1, 1, 1), (1, 2, 3)):
        for orientation in (-1, 1):
            weights, _, _ = basis(masses, orientation, bits)
            for vector in _weighted_mean_zero_vectors(weights):
                assert sum(w * value for w, value in zip(weights, vector, strict=True)) == 0
                _, direct = _direct_turn(masses, vector, orientation, bits)
                exact = turn_coefficient(masses, vector, orientation)
                assert all(
                    interval.lo <= value <= interval.hi
                    for interval, value in zip(direct, exact, strict=True)
                )


def test_transported_turn_squares_to_negative_identity():
    for masses in ((1, 1, 1), (1, 2, 3)):
        for orientation in (-1, 1):
            weights, _, _ = basis(masses, orientation, 128)
            for vector in _weighted_mean_zero_vectors(weights):
                twice = turn_coefficient(
                    masses,
                    turn_coefficient(masses, vector, orientation),
                    orientation,
                )
                assert tuple(3 * value for value in twice) == tuple(-value for value in vector)
