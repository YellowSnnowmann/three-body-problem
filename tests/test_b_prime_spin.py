"""Exact centre-frame checks for the prime-order binary launch family."""

from fractions import Fraction as F
from itertools import product

import pytest

MASSES = (F(1, 4), F(3, 4), F(1))
DIRECTION = (F(0), F(3, 5), F(4, 5))
TANGENT = (F(0), F(4, 5), F(-3, 5))
BINARY_RADIUS = (F(1), F(0), F(0))
BINARY_TANGENT = (F(0), F(1), F(0))


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def _scale(c, a):
    return tuple(c * x for x in a)


def _launch(N, w):
    Y = _scale(N**2, DIRECTION)
    V = _add(_scale(w / N, DIRECTION), _scale(F(1, 4 * N**2), TANGENT))
    binary_centre = _scale(F(-1, 2), Y)
    third_position = _scale(F(1, 2), Y)
    positions = (
        _add(binary_centre, _scale(F(-3, 4), BINARY_RADIUS)),
        _add(binary_centre, _scale(F(1, 4), BINARY_RADIUS)),
        third_position,
    )
    velocities = (
        _add(_scale(F(-1, 2), V), _scale(F(-3, 4), BINARY_TANGENT)),
        _add(_scale(F(-1, 2), V), _scale(F(1, 4), BINARY_TANGENT)),
        _scale(F(1, 2), V),
    )
    momenta = tuple(
        _scale(mass, velocity) for mass, velocity in zip(MASSES, velocities, strict=True)
    )
    return Y, V, positions, velocities, momenta


@pytest.mark.parametrize(("N", "w"), tuple(product((3, 100, 10**8), (F(1), F(2)))))
def test_centre_frame_angular_momentum_is_fixed(N, w):
    Y, V, positions, velocities, momenta = _launch(F(N), w)
    centre = tuple(
        sum(mass * position[axis] for mass, position in zip(MASSES, positions, strict=True))
        for axis in range(3)
    )
    total_momentum = tuple(sum(momentum[axis] for momentum in momenta) for axis in range(3))
    assert centre == (0, 0, 0)
    assert total_momentum == (0, 0, 0)

    angular = tuple(
        sum(
            _cross(position, momentum)[axis]
            for position, momentum in zip(positions, momenta, strict=True)
        )
        for axis in range(3)
    )
    assert _dot(DIRECTION, TANGENT) == 0
    assert _dot(DIRECTION, DIRECTION) == 1
    assert _dot(TANGENT, TANGENT) == 1
    assert _cross(DIRECTION, TANGENT) == (-1, 0, 0)
    assert _cross(BINARY_RADIUS, BINARY_TANGENT) == (0, 0, 1)
    assert _cross(Y, V) == (F(-1, 4), 0, 0)
    assert angular == (F(-1, 8), 0, F(3, 16))

    kinetic = sum(
        _dot(momentum, momentum) / (2 * mass)
        for mass, momentum in zip(MASSES, momenta, strict=True)
    )
    expected = F(3, 32) + w**2 / (4 * N**2) + F(1, 64 * N**4)
    assert kinetic == expected

    binary_centre = _scale(F(-1, 2), Y)
    binary_speed = _scale(F(-1, 2), V)
    inner_spin = tuple(
        sum(
            _cross(
                _add(positions[index], _scale(-1, binary_centre)),
                _scale(MASSES[index], _add(velocities[index], _scale(-1, binary_speed))),
            )[axis]
            for index in (0, 1)
        )
        for axis in range(3)
    )
    assert inner_spin == (0, 0, F(3, 16))
    inner_kinetic = sum(
        _dot(
            _add(velocities[index], _scale(-1, binary_speed)),
            _add(velocities[index], _scale(-1, binary_speed)),
        )
        * MASSES[index]
        / 2
        for index in (0, 1)
    )
    assert inner_kinetic == F(3, 32)

    distances_squared = [
        _dot(
            _add(positions[i], _scale(-1, positions[j])),
            _add(positions[i], _scale(-1, positions[j])),
        )
        for i in range(3)
        for j in range(i + 1, 3)
    ]
    assert min(distances_squared) > F(1, 1000) ** 2


@pytest.mark.parametrize("N", (3, 100, 10**8))
def test_point_mass_escape_boundary(N):
    N = F(N)
    w_squared = 4 - F(1, 16 * N**2)
    # |V|² = w²/N² + 1/(16N⁴), so the monopole parameter is 2.
    speed_squared = w_squared / N**2 + F(1, 16 * N**4)
    assert N**2 * speed_squared / 2 == 2
    assert speed_squared / 4 == 1 / N**2
    assert F(3, 32) + speed_squared / 4 == F(3, 32) + 1 / N**2
