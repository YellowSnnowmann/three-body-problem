"""Exact invariant-level tilt family checks for note 167.

Projection and reflection in the mass metric are the construction's hand
joins to note 167. All tested quantities use rational arithmetic.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from b_high_binding import classify
from b_triangle_tilt import section
from test_b_triangle_tilt import _case


def _dot(left, right):
    return sum(a * b for a, b in zip(left, right, strict=True))


def _cross(left, right):
    return (
        left[1] * right[2] - left[2] * right[1],
        left[2] * right[0] - left[0] * right[2],
        left[0] * right[1] - left[1] * right[0],
    )


def _subtract(left, right):
    return tuple(a - b for a, b in zip(left, right, strict=True))


def _mean(vectors, masses):
    total = sum(masses)
    return tuple(
        sum(mass * vector[axis] for mass, vector in zip(masses, vectors, strict=True)) / total
        for axis in range(3)
    )


def _center(vectors, masses):
    centre = _mean(vectors, masses)
    return tuple(_subtract(vector, centre) for vector in vectors)


def _inner(left, right, masses):
    return sum(
        mass * _dot(a, b)
        for mass, a, b in zip(masses, _center(left, masses), _center(right, masses), strict=True)
    )


def _kinetic(rows):
    masses = tuple(F(mass) for mass, _, _ in rows)
    velocities = tuple(tuple(map(F, velocity)) for _, _, velocity in rows)
    return (
        sum(
            mass * _dot(velocity, velocity)
            for mass, velocity in zip(masses, _center(velocities, masses), strict=True)
        )
        / 2
    )


def _spin(rows):
    masses = tuple(F(mass) for mass, _, _ in rows)
    positions = tuple(tuple(map(F, position)) for _, position, _ in rows)
    velocities = tuple(tuple(map(F, velocity)) for _, _, velocity in rows)
    centered_positions = _center(positions, masses)
    centered_velocities = _center(velocities, masses)
    result = [F(0), F(0), F(0)]
    for mass, position, velocity in zip(
        masses, centered_positions, centered_velocities, strict=True
    ):
        cross = _cross(position, velocity)
        result = [a + mass * b for a, b in zip(result, cross, strict=True)]
    return tuple(result)


def _reflect_shape_velocity(rows, amplitude):
    masses = tuple(F(mass) for mass, _, _ in rows)
    positions = tuple(tuple(map(F, position)) for _, position, _ in rows)
    velocities = tuple(tuple(map(F, velocity)) for _, _, velocity in rows)
    q = _center(positions, masses)
    v = _center(velocities, masses)
    normal = _cross(_subtract(positions[1], positions[0]), _subtract(positions[2], positions[0]))
    rotation = tuple(_cross(normal, vector) for vector in q)

    seed = ((F(0), F(0), F(0)), (F(1), F(1), F(0)), (F(0), F(0), F(0)))
    seed = _center(seed, masses)
    dilation = _inner(seed, q, masses) / _inner(q, q, masses)
    spin = _inner(seed, rotation, masses) / _inner(rotation, rotation, masses)
    direction = tuple(
        tuple(seed[i][axis] - dilation * q[i][axis] - spin * rotation[i][axis] for axis in range(3))
        for i in range(3)
    )
    assert _inner(direction, q, masses) == 0
    assert _inner(direction, rotation, masses) == 0

    t = amplitude / 10000
    reflection_normal = tuple(
        tuple(direction[i][axis] + t * q[i][axis] for axis in range(3)) for i in range(3)
    )
    coefficient = (
        2
        * _inner(v, reflection_normal, masses)
        / _inner(reflection_normal, reflection_normal, masses)
    )
    reflected = tuple(
        tuple(v[i][axis] - coefficient * reflection_normal[i][axis] for axis in range(3))
        for i in range(3)
    )
    velocity_centre = _mean(velocities, masses)
    boosted_back = tuple(
        tuple(reflected[i][axis] + velocity_centre[axis] for axis in range(3)) for i in range(3)
    )
    return tuple((mass, position, boosted_back[i]) for i, (mass, position, _) in enumerate(rows))


def test_reflected_launch_stays_on_same_energy_and_spin_level():
    rows, gravity, floor, amplitude = _case()
    reflected = _reflect_shape_velocity(rows, amplitude)

    assert _spin(reflected) == _spin(rows)
    assert _kinetic(reflected) == _kinetic(rows)
    assert classify(reflected, gravity, floor) == "hit"

    _, _, _, tilt2, shape2 = section(reflected, gravity, floor)
    assert F(1, 10**8) * tilt2**2 <= shape2 <= 10**4 * tilt2**2
