"""Gram-graph hit decisions and spectral projections, note 173."""

import sys
from fractions import Fraction as F
from itertools import permutations
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from b_clock_interval import Interval
from b_gram_complex import Complex
from b_gram_field import matrix
from b_gram_graph import _spectrum, classify
from test_b_triangle_refine import _rows
from tilt_launch import launch


def _as_complex(value, bits):
    if isinstance(value, Complex):
        return value
    return Complex(Interval(value, bits), Interval(0, bits))


def _matmul(left, right, bits):
    size = len(left)
    return tuple(
        tuple(
            sum(
                (
                    _as_complex(left[i][k], bits) * _as_complex(right[k][j], bits)
                    for k in range(size)
                ),
                Complex(Interval(0, bits), Interval(0, bits)),
            )
            for j in range(size)
        )
        for i in range(size)
    )


def _contains_zero(value):
    return value.real.lo <= 0 <= value.real.hi and value.imag.lo <= 0 <= value.imag.hi


def _parity(order):
    return sum(order[i] > order[j] for i in range(3) for j in range(i + 1, 3)) % 2


def _cross(left, right):
    return (
        left[1] * right[2] - left[2] * right[1],
        left[2] * right[0] - left[0] * right[2],
        left[0] * right[1] - left[1] * right[0],
    )


def test_spatial_tilt_launch_and_all_body_permutations_hit():
    rows, gravity, floor = launch(tilt=F(1, 10**23))
    verdicts = []
    for order in permutations(range(3)):
        permuted = tuple(rows[index] for index in order)
        verdicts.append((_parity(order), classify(permuted, gravity, floor)))
    assert {parity for parity, _ in verdicts} == {0, 1}
    assert {result for _, result in verdicts} == {"hit"}


def test_planar_refinement_example_and_kepler_survivor():
    assert classify(_rows(0, F(1, 10)), F(1, 3), 1) == "hit"

    masses = (1, 2, 3)
    positions = ((0, 0, 0), (1, 1, 0), (1, 0, 1))
    normal = (1, -1, -1)
    velocities = tuple(_cross(normal, position) for position in positions)
    gravity_scale, floor_scale = 10**60, 10**45
    gravity = F(isqrt(2 * gravity_scale**2) + 1, gravity_scale)
    floor = F(isqrt(2 * floor_scale**2) - 1, floor_scale)
    kepler = tuple(zip(masses, positions, velocities, strict=True))
    assert classify(kepler, gravity, floor) is None


def test_spectral_projectors_sum_to_identity_and_are_eigenprojections():
    bits = 160
    masses = (F(1), F(2), F(3))
    spectrum = _spectrum(masses, bits)
    assert spectrum is not None
    size = 10
    root3 = Interval(3, bits).root()
    operator = matrix(masses, Complex(root3, Interval(0, bits)))

    total = tuple(
        tuple(
            sum(
                (projection[i][j] for _, projection in spectrum),
                Complex(Interval(0, bits), Interval(0, bits)),
            )
            for j in range(size)
        )
        for i in range(size)
    )
    assert all(
        _contains_zero(total[i][j] - Complex(int(i == j), 0))
        for i in range(size)
        for j in range(size)
    )

    for eigenvalue, projection in spectrum:
        square = _matmul(projection, projection, bits)
        applied = _matmul(operator, projection, bits)
        assert all(
            _contains_zero(square[i][j] - projection[i][j])
            and _contains_zero(applied[i][j] - eigenvalue * projection[i][j])
            for i in range(size)
            for j in range(size)
        )
