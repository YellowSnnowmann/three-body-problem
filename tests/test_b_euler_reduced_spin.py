"""Independent reconstruction and spin checks for note 153 launches.

The projection from physical rows back to common and shape columns is joined
by hand to the note 67 mass coordinates. The full spin calculation is done
directly from the physical rows. No external sources are used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_euler_phase import INERTIA, LENGTH_SCALE, MASSES, SECOND_INERTIA, SHAPE, VELOCITY_SCALE, XI
from b_euler_reduced import classify, launch


def _cross(left, right):
    return (
        left[1] * right[2] - left[2] * right[1],
        left[2] * right[0] - left[0] * right[2],
        left[0] * right[1] - left[1] * right[0],
    )


def _project(rows, weights, norm, row_index, scale):
    return tuple(
        sum(
            body[0] * weight * body[row_index][axis] * scale
            for body, weight in zip(rows, weights, strict=True)
        )
        / norm
        for axis in range(3)
    )


def test_launch_projects_back_to_the_requested_spatial_frame_and_spin():
    values = (
        F(1, 1000),
        F(1, 100),
        F(1, 10000),
        F(-2, 10000),
        F(3, 10000),
        F(1, 20000),
        F(1, 50000),
        F(1, 40000),
    )
    C, P, x, y, p, q, z, k = values
    rows = launch(*values)
    assert tuple(mass for mass, _, _ in rows) == MASSES
    eta = SECOND_INERTIA / INERTIA
    r = 1 / (1 + C)
    v, t = p - y, q + x
    j = (1 - eta * (x * t - y * v)) / r
    Z = eta * (y * k - z * t) / j
    K = (Z * P + eta * (z * v - x * k)) / r

    common_position = _project(rows, XI, INERTIA, 1, LENGTH_SCALE)
    shape_position = _project(rows, SHAPE, SECOND_INERTIA, 1, LENGTH_SCALE)
    common_velocity = _project(rows, XI, INERTIA, 2, F(1, VELOCITY_SCALE))
    shape_velocity = _project(rows, SHAPE, SECOND_INERTIA, 2, F(1, VELOCITY_SCALE))

    assert sum(mass * xi * shape for mass, xi, shape in zip(MASSES, XI, SHAPE, strict=True)) == 0
    assert sum(mass * xi**2 for mass, xi in zip(MASSES, XI, strict=True)) == INERTIA
    assert sum(mass * shape**2 for mass, shape in zip(MASSES, SHAPE, strict=True)) == SECOND_INERTIA
    assert common_position == (r, F(0), Z)
    assert shape_position == (x, y, z)
    assert common_velocity == (P, j, K)
    assert shape_velocity == (v, t, k)

    angular_momentum = tuple(
        sum(mass * component for mass, component in zip(MASSES, components, strict=True))
        for components in zip(
            *(_cross(position, velocity) for _, position, velocity in rows), strict=True
        )
    )
    assert angular_momentum == (F(0), F(0), INERTIA / VELOCITY_SCALE)


def test_classifier_accepts_the_exact_steady_start():
    assert classify(0, 0, 0, 0, 0, 0, 0, 0) == "stay"


def test_tiny_vertical_mixtures_with_opposite_polarity_have_opposite_fates():
    h = F(1, 10**60)
    small = h**2

    assert classify(small, small, small, small, h, small, small, small) == "escape"
    assert classify(small, small, small, small, -h, small, small, small) == "hit"


def test_launch_rejects_nonpositive_radius_and_zero_common_transverse_velocity():
    with pytest.raises(ValueError, match="radius"):
        launch(-1, 0, 0, 0, 0, 0, 0, 0)

    eta = SECOND_INERTIA / INERTIA
    q = 1 / eta - 1
    with pytest.raises(ValueError, match="transverse velocity"):
        launch(0, 0, 1, 0, 0, q, 0, 0)


@pytest.mark.parametrize("value", [0.5, True])
def test_launch_requires_exact_rational_inputs(value):
    with pytest.raises(TypeError):
        launch(value, 0, 0, 0, 0, 0, 0, 0)
