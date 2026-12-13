"""Exact shape projector checks from note 65."""

import sys
from fractions import Fraction as F
from itertools import permutations
from math import prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_field as field
from b_euler_exit import MODE


def _sign(permutation):
    inversions = sum(permutation[i] > permutation[j] for i in range(4) for j in range(i + 1, 4))
    return -1 if inversions % 2 else 1


def _determinant(matrix):
    return sum(
        _sign(permutation) * prod(matrix[row][permutation[row]] for row in range(4))
        for permutation in permutations(range(4))
    )


def _growing_row(x, y, p, q):
    rate = field.RATE
    mode = field.rational(MODE)
    return rate**3 * x + rate**2 * p + rate * ((3 + mode) * x + 2 * q) + (mode - 1) * (p - 2 * y)


def test_four_shape_columns_are_rationally_independent():
    # Columns are (W_x, W_y, U_x, U_y), with p=U_x+W_y and q=U_y-W_x.
    basis = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
    elements = []
    for wx, wy, ux, uy in basis:
        elements.append(_growing_row(wx, wy, ux + wy, uy - wx))

    matrix = [[element.coeffs[coefficient] for element in elements] for coefficient in range(4)]
    determinant = _determinant(matrix)
    assert determinant == F(-130196, 27675)
    assert determinant != 0


def test_decaying_kernel_and_growing_normalization():
    rate = field.RATE
    mode = field.rational(MODE)
    slope = -2 * rate / (rate**2 - 1 + mode)

    decaying = (field.ONE, -slope, -rate, rate * slope)
    assert _growing_row(*decaying) == field.ZERO

    growing = (field.ONE, slope, rate, rate * slope)
    omega_squared = rate**2 + 2 - mode
    assert _growing_row(*growing) == 2 * rate * (rate**2 + omega_squared)
