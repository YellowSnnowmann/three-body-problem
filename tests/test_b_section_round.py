"""Algebraic section constraints only; physical interpretation joins by reading to note 142."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_section_round import round_section


def _cross(left, right):
    return (
        left[1] * right[2] - left[2] * right[1],
        left[2] * right[0] - left[0] * right[2],
        left[0] * right[1] - left[1] * right[0],
    )


def _angular(n, f, q, u, y, velocity):
    inner = _cross(q, u)
    outer = _cross(y, velocity)
    return tuple(n * inner[i] + f * outer[i] for i in range(3))


def test_off_axis_rounding_preserves_angular_momentum_and_section():
    n, f, radius = F(2), F(3), F(5, 2)
    q = (F(2, 3), F(-1, 2), F(3, 4))
    u = (F(-2, 5), F(7, 6), F(1, 3))
    direction = (F(2, 3), F(1, 3), F(2, 3))
    target = (F(3, 2), F(-7, 4), F(11, 5))

    result = round_section(n, f, radius, target, q, u, direction, F(2, 7), 32)
    q_new, u_new, y_new, velocity_new = result

    assert all(isinstance(value, F) for vector in result for value in vector)
    assert sum(value * value for value in y_new) == radius**2
    assert _angular(n, f, q_new, u_new, y_new, velocity_new) == target


def test_planar_input_with_normal_angular_momentum_stays_planar():
    q = (F(1), F(2), F(0))
    u = (F(-1), F(1), F(0))
    target = (F(0), F(0), F(4))
    q_new, u_new, y_new, v_new = round_section(
        F(1), F(1), F(3), target, q, u, (F(3, 5), F(4, 5), F(0)), F(2), 16
    )

    assert q_new[2] == u_new[2] == y_new[2] == v_new[2] == 0
    assert sum(value * value for value in y_new) == 9
    assert _angular(F(1), F(1), q_new, u_new, y_new, v_new) == target


def test_collinear_binary_and_outer_positions_allow_transverse_velocity():
    q = (F(2), F(0), F(0))
    u = (F(0), F(1), F(0))
    target = (F(0), F(0), F(5))
    q_new, u_new, y_new, v_new = round_section(
        F(1), F(2), F(3), target, q, u, (F(1), F(0), F(0)), F(1), 8
    )

    assert y_new[1:] == (F(0), F(0))
    assert sum(value * value for value in y_new) == 9
    assert _angular(F(1), F(2), q_new, u_new, y_new, v_new) == target


def test_rounding_error_at_a_consistent_target():
    n, f, radius = F(1), F(2), F(4)
    q = F(2, 7), F(-3, 8), F(4, 9)
    u = F(-1, 6), F(5, 11), F(3, 10)
    direction = F(3, 5), F(4, 5), F(0)
    y = tuple(radius * x for x in direction)
    velocity = F(3, 13), F(8, 19), F(-5, 7)
    radial = sum(a * b for a, b in zip(direction, velocity, strict=True))
    target = _angular(n, f, q, u, y, velocity)
    for mesh in (64, 1001, 10**10):
        result = round_section(n, f, radius, target, q, u, direction, radial, mesh)
        assert _angular(n, f, *result) == target
        for actual, desired in zip(result, (q, u, y, velocity), strict=True):
            assert all(abs(a - b) < F(100, mesh) for a, b in zip(actual, desired, strict=True))


def test_float_input_and_rank_failure_are_rejected():
    with pytest.raises(TypeError):
        round_section(1.0, 1, 1, (0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 0, 0), 0, 8)

    with pytest.raises(ValueError, match="all constraint coefficients are zero"):
        round_section(1, 1, 1, (0, 0, 0), (0, 0, 0), (0, 0, 0), (1, 0, 0), 0, 8)
