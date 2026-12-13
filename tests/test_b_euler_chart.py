"""Exact chart tests against the normalized coordinates in note 67."""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_clock_interval import Interval
from b_euler_chart import chart
from b_euler_cone import INERTIA, SHAPE_INERTIA, _add, _coordinates, _cross, _dot, _input, _square
from b_euler_phase import launch


def _expected_launch(e, t, h, slope):
    cosine = (1 - t**2) / (1 + t**2)
    sine = 2 * t / (1 + t**2)
    radius = 1 / (1 + e * cosine)
    radial = e * sine
    a = SHAPE_INERTIA / INERTIA * h**2 * (1 + slope**2)
    return (
        radius - 1,
        radial * (1 - a) / (1 + a),
        F(0),
        F(0),
        2 * radial * h * slope / (1 + a),
        2 * radial * h / (1 + a),
        F(0),
        F(0),
        F(0),
        F(0),
    )


def _transform(rows, *, epsilon=F(0), scale=F(1), translation=(F(0), F(0), F(0))):
    out = []
    for mass, position, velocity in rows:
        pos = (position[0], position[1], F(0))
        vel = (velocity[0], velocity[1], F(0))
        # The cyclic rotation (x,y,z)->(z,x,y) has determinant one.
        pos = (pos[2], pos[0], pos[1])
        vel = (vel[2], vel[0], vel[1])
        # A tiny rational shear makes the spin direction have irrational length.
        pos = (pos[0] + epsilon * pos[1], pos[1], pos[2])
        vel = (vel[0] + epsilon * vel[1], vel[1], vel[2])
        pos = tuple(scale**2 * a + b for a, b in zip(pos, translation, strict=True))
        vel = tuple(a / scale for a in vel)
        out.append((mass, pos, vel))
    return tuple(out)


def _expected_intervals(rows, bits):
    """Evaluate the note's frame formulas with tight outward root intervals."""
    data = _input(rows)
    X, W = _coordinates([position for _, position, _ in data])
    V, U = _coordinates([velocity for _, _, velocity in data])
    axis = _add(_cross(X, V), _cross(W, U), SHAPE_INERTIA / INERTIA)
    s2 = _square(axis)
    projection = _add(X, axis, -_dot(X, axis) / s2)
    projection2 = _square(projection)

    precision = bits + 100
    root_s = Interval(s2, precision).root()
    root_h = Interval(projection2, precision).root()
    root_sh = Interval(s2 * projection2, precision).root()
    return (
        root_h / s2 - 1,
        root_s * _dot(V, projection) / root_h,
        _dot(W, projection) / (s2 * root_h),
        _dot(W, _cross(axis, projection)) / (s2 * root_sh),
        root_s * _dot(U, projection) / root_h + _dot(W, _cross(axis, projection)) / (s2 * root_sh),
        _dot(U, _cross(axis, projection)) / root_h - _dot(W, projection) / (s2 * root_h),
        _dot(X, axis) / (s2 * root_s),
        _dot(V, axis),
        _dot(W, axis) / (s2 * root_s),
        _dot(U, axis),
    )


def _assert_within_chart(values, expected, bits):
    tolerance = F(1, 1 << bits)
    for value, interval in zip(values, expected, strict=True):
        assert isinstance(value, F)
        if isinstance(interval, Interval):
            assert interval.hi - tolerance <= value <= interval.lo + tolerance
        else:
            assert abs(value - interval) <= tolerance


def test_planar_exact_launch_matches_note_coordinates():
    e, t, h, slope = F(1, 10**60), F(1, 2), F(1, 10**10), F(1)
    rows = launch(e, t, h, slope)
    values = chart(rows, 360)
    assert len(values) == 10
    _assert_within_chart(values, _expected_launch(e, t, h, slope), 360)


def test_spatial_rotated_translated_scaled_launch_keeps_the_chart():
    e, t, h, slope = F(1, 10**60), F(1, 2), F(1, 10**10), F(1)
    planar = launch(e, t, h, slope)
    scale = 1 + F(1, 10**60)
    transformed = _transform(
        planar,
        scale=scale,
        translation=(F(1, 7), F(-3, 5), F(2, 9)),
    )
    values = chart(transformed, 360)
    _assert_within_chart(
        values,
        _expected_launch(e, t, h, slope),
        360,
    )


def test_spatial_chart_handles_an_irrational_spin_normal():
    e, t, h, slope = F(1, 10**60), F(1, 2), F(1, 10**10), F(1)
    epsilon = F(1, 10**50)
    rows = _transform(launch(e, t, h, slope), epsilon=epsilon)
    data = _input(rows)
    X, W = _coordinates([position for _, position, _ in data])
    V, U = _coordinates([velocity for _, _, velocity in data])
    axis = _add(_cross(X, V), _cross(W, U), SHAPE_INERTIA / INERTIA)
    s2 = _square(axis)
    assert isqrt(s2.numerator) ** 2 != s2.numerator or isqrt(s2.denominator) ** 2 != s2.denominator
    values = chart(rows, 400)
    _assert_within_chart(values, _expected_intervals(rows, 400), 400)


def test_chart_rejects_rows_outside_the_geometric_domain():
    rows = launch(F(1, 10**20), F(1, 2), F(1, 10**10), 1)
    with pytest.raises(ValueError):
        chart(rows, 80)


@pytest.mark.parametrize("bits", (0, -1))
def test_chart_requires_positive_bits(bits):
    rows = launch(F(1, 10**60), F(1, 2), F(1, 10**10), 1)
    with pytest.raises(ValueError):
        chart(rows, bits)


def test_chart_rejects_boolean_bits_and_float_data():
    rows = launch(F(1, 10**60), F(1, 2), F(1, 10**10), 1)
    with pytest.raises(TypeError):
        chart(rows, True)
    invalid = list(rows)
    mass, position, velocity = invalid[0]
    invalid[0] = (mass, (float(position[0]), *position[1:]), velocity)
    with pytest.raises(TypeError):
        chart(tuple(invalid), 80)
