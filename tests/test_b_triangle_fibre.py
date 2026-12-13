"""A rational velocity reflection across a fixed position fibre, note 163.

The pair-coordinate reflection and its preservation of kinetic energy and
spin are hand joins to note 163. The lifetime enclosures are computed by the
note 162 interval routine; no external source is used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_high_binding
from b_triangle_lifetime import lifetime
from test_b_triangle_delayed import FLOOR, GRAVITY, _near_graph_rows

MASSES = (F(1), F(2), F(3))
WEIGHTS = (F(2, 11), F(3, 11), F(6, 11))


def _inner(left, right):
    left_21 = (left[2] - left[0], left[3] - left[1])
    right_21 = (right[2] - right[0], right[3] - right[1])
    return (
        WEIGHTS[0] * (left[0] * right[0] + left[1] * right[1])
        + WEIGHTS[1] * (left[2] * right[2] + left[3] * right[3])
        + WEIGHTS[2] * (left_21[0] * right_21[0] + left_21[1] * right_21[1])
    )


def _scale(value, vector):
    return tuple(value * coordinate for coordinate in vector)


def _subtract(left, right):
    return tuple(a - b for a, b in zip(left, right, strict=True))


def _add(left, right):
    return tuple(a + b for a, b in zip(left, right, strict=True))


def _project(vector, axis):
    return _scale(_inner(vector, axis) / _inner(axis, axis), axis)


def _relative(rows):
    q10 = tuple(rows[1][1][i] - rows[0][1][i] for i in range(2))
    q20 = tuple(rows[2][1][i] - rows[0][1][i] for i in range(2))
    v10 = tuple(rows[1][2][i] - rows[0][2][i] for i in range(2))
    v20 = tuple(rows[2][2][i] - rows[0][2][i] for i in range(2))
    return (*q10, *q20), (*v10, *v20)


def _reflect_velocities(rows):
    position, velocity = _relative(rows)
    j = (-position[1], position[0], -position[3], position[2])
    residual = _subtract(velocity, _project(velocity, j))
    e = (F(1), F(0), F(0), F(0))
    direction = _subtract(_subtract(e, _project(e, j)), _project(e, residual))
    line = _add(direction, _scale(20, residual))
    reflected = _subtract(velocity, _scale(2 * _inner(velocity, line) / _inner(line, line), line))

    total = sum(MASSES)
    centre_velocity = tuple(
        sum(MASSES[i] * rows[i][2][axis] for i in range(3)) / total for axis in range(2)
    )
    velocity0 = tuple(
        centre_velocity[axis]
        - (MASSES[1] * reflected[axis] + MASSES[2] * reflected[axis + 2]) / total
        for axis in range(2)
    )
    velocity1 = tuple(velocity0[axis] + reflected[axis] for axis in range(2))
    velocity2 = tuple(velocity0[axis] + reflected[axis + 2] for axis in range(2))
    new_velocities = (velocity0, velocity1, velocity2)
    return tuple(
        (mass, position, new_velocities[index]) for index, (mass, position, _) in enumerate(rows)
    )


def _kinetic(rows):
    return sum(mass * sum(value**2 for value in velocity) for mass, _, velocity in rows) / 2


def _centre_velocity(rows):
    total = sum(MASSES)
    return tuple(sum(MASSES[i] * rows[i][2][axis] for i in range(3)) / total for axis in range(2))


def _spin(rows):
    return sum(
        rows[i][0]
        * rows[j][0]
        * (
            (rows[j][1][0] - rows[i][1][0]) * (rows[j][2][1] - rows[i][2][1])
            - (rows[j][1][1] - rows[i][1][1]) * (rows[j][2][0] - rows[i][2][0])
        )
        for i, j in ((0, 1), (0, 2), (1, 2))
    )


def test_fibre_reflection_preserves_invariants_and_separates_lifetimes():
    _, primary = _near_graph_rows(3)
    secondary = _reflect_velocities(primary)

    assert tuple(row[1] for row in secondary) == tuple(row[1] for row in primary)
    assert _centre_velocity(secondary) == _centre_velocity(primary)
    assert _kinetic(secondary) == _kinetic(primary)
    assert _spin(secondary) == _spin(primary)

    primary_lifetime = lifetime(primary, 3, GRAVITY, FLOOR)
    secondary_lifetime = lifetime(secondary, 2, GRAVITY, FLOOR)
    assert primary_lifetime is not None and secondary_lifetime is not None
    assert 268 < primary_lifetime[0] < primary_lifetime[1] < 284
    assert 129 < secondary_lifetime[0] < secondary_lifetime[1] < 145
    assert secondary_lifetime[1] < primary_lifetime[0]
    assert b_high_binding.classify(secondary, GRAVITY, FLOOR) is None
