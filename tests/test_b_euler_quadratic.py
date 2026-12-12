"""Independent pair-tide checks for the exact Euler quadratic force."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_quadratic as quadratic
from b_euler_exit import MASSES, MODE, _vectors
from b_euler_field import RATE, rational


def _project_pair_tides(common, shape, vertical):
    positions, weights = _vectors()
    inertia = sum(mass * weight**2 for mass, weight in zip(MASSES, weights, strict=True))
    common_x, common_y = common[:2]
    shape_x, shape_y = shape[:2]
    vertical_common, _, vertical_shape, _ = vertical
    projected = [0, 0, 0]

    for i in range(3):
        for j in range(i + 1, 3):
            dx = positions[i] - positions[j]
            dw = weights[i] - weights[j]
            bx = dx * common_x + dw * shape_x
            by = dx * common_y + dw * shape_y
            bz = dx * vertical_common + dw * vertical_shape
            sign = 1 if dx > 0 else -1
            scale = F(sign, abs(dx) ** 4)
            second_order = (
                F(3, 2) * scale * (-2 * bx**2 + by**2 + bz**2),
                3 * scale * bx * by,
                3 * scale * bx * bz,
            )
            factor = MASSES[i] * MASSES[j] * dw / inertia
            for axis in range(3):
                projected[axis] += factor * second_order[axis]
    return tuple(projected)


def test_formula_matches_independent_pairwise_projections():
    common = (F(1, 5), F(-2, 7), 3, 4)
    shape = (F(3, 8), F(-1, 6), 8, 9)
    vertical = (F(2, 9), 7, F(5, 11), 13)
    projected = _project_pair_tides(common, shape, vertical)
    assert quadratic.force(common, shape, vertical) == projected[:2]

    field_common = (RATE / 3, F(1, 4), 0, 0)
    field_shape = (F(2, 5), RATE, 0, 0)
    field_vertical = (F(3, 7), 0, RATE / 5, 0)
    assert (
        quadratic.force(field_common, field_shape, field_vertical)
        == _project_pair_tides(field_common, field_shape, field_vertical)[:2]
    )


def test_vertical_mixed_and_square_terms():
    common = (0, 0, 0, 0)
    shape = (0, 0, 0, 0)
    vertical = (F(3, 7), RATE, F(2, 5), -RATE)
    projected = _project_pair_tides(common, shape, vertical)
    assert quadratic.force(common, shape, vertical) == projected[:2]
    assert quadratic.force(common, shape, vertical)[0] == (
        3 * MODE * vertical[0] * vertical[2] + F(3, 2) * quadratic.BETA * vertical[2] ** 2
    )
    assert quadratic.force(common, shape, vertical)[1] == 0


def test_note_68_stable_shape_vector_force():
    mode = rational(MODE)
    slope = 2 * RATE / (RATE**2 + mode - 1)
    shape = (rational(1), slope, -RATE - slope, 1 - RATE * slope)
    zero_common = (0, 0, 0, 0)
    zero_vertical = (0, 0, 0, 0)
    assert quadratic.force(zero_common, shape, zero_vertical) == (
        quadratic.BETA * (-3 + F(3, 2) * slope**2),
        3 * quadratic.BETA * slope,
    )
    changed_velocities = (shape[0], shape[1], shape[2] + 1, shape[3] - RATE)
    assert quadratic.force(zero_common, changed_velocities, zero_vertical) == quadratic.force(
        zero_common, shape, zero_vertical
    )


def test_rejects_float_inputs():
    with pytest.raises(TypeError, match="exact rationals"):
        quadratic.force((0.5, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0))
