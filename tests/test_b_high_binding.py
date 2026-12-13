"""Exact comparisons, with the orbit implications joined by hand in notes 79 to 84."""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))
from b_high_binding import _sign, classify


def _dot3(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _cross3(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _sub3(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def test_square_class_cancellation():
    assert not _sign([(F(3), F(8)), (F(-6), F(2))])
    assert _sign([(F(1), F(3)), (F(-1), F(2)), (F(-1, 4), F(1))]) == 1
    assert _sign([(F(3), F(8)), (F(-6), F(2)), (-F(1, 10**80), F(1))]) == -1


def test_binding_and_input_checks():
    rest = [(1, (0, 0), (0, 0)), (1, (1, 0), (0, 0)), (1, (0, 1), (0, 0))]
    assert classify(rest, floor=1) == "hit"
    assert classify(rest, floor=F(1, 10)) is None
    with pytest.raises(TypeError):
        classify(rest, floor=0.5)
    with pytest.raises(ValueError):
        classify(rest, gravity=0)
    with pytest.raises(ValueError):
        classify(rest[:2])


def test_positive_delta_outside_the_size_barrier():
    # The gaps are 2, 5/4, 5/4. Thus W = 27/20 and delta = 1/10.
    rows = [(1, (0, 0), (F(3, 2), 0)), (1, (2, 0), (0, 0)), (1, (1, F(3, 4)), (0, 0))]
    assert classify(rows, floor=1) == "hit"


def test_safe_collinear_rotation():
    # The exact rotating collinear solution of note 65 has minimum gap 1/2.
    from b_euler_exit import MASSES, _vectors

    rows = [(m, (x, 0, 0), (0, x, 0)) for m, x in zip(MASSES, _vectors()[0], strict=True)]
    assert classify(rows, floor=F(49, 100)) is None


def test_spatial_low_spin_triangle_hits():
    masses = (F(1), F(2), F(3))
    total = sum(masses)
    pairs = ((0, 1), (0, 2), (1, 2))
    weights = tuple(masses[i] * masses[j] for i, j in pairs)
    pair_sum = sum(weights)
    p = min(weights) / pair_sum
    t = F(isqrt(10**120 // 3) - 1, 10**60)
    r = 1 + F(1, 10**50)
    raw_positions = (
        (F(0), F(0), F(0)),
        (r, F(0), F(0)),
        (r / 2, r * t / (1 - t**2), F(0)),
    )
    raw_velocities = tuple((-y, x, x) for x, y, _ in raw_positions)
    centre = tuple(
        sum(m * q[a] for m, q in zip(masses, raw_positions, strict=True)) / total for a in range(3)
    )
    drift = tuple(
        sum(m * v[a] for m, v in zip(masses, raw_velocities, strict=True)) / total for a in range(3)
    )
    positions = tuple(_sub3(q, centre) for q in raw_positions)
    velocities = tuple(_sub3(v, drift) for v in raw_velocities)
    equal_side = r * (1 + t**2) / (2 * (1 - t**2))
    distances = (r, equal_side, equal_side)
    assert all(distance > 1 for distance in distances)

    potential = sum(w / d for w, d in zip(weights, distances, strict=True))
    kinetic = sum(m * _dot3(v, v) / 2 for m, v in zip(masses, velocities, strict=True))
    gravity = 2 * kinetic / potential
    delta = 1 - potential / pair_sum
    size = sum(w * d**2 for w, d in zip(weights, distances, strict=True)) / pair_sum - 1
    angular = tuple(
        sum(m * _cross3(q, v)[a] for m, q, v in zip(masses, positions, velocities, strict=True))
        for a in range(3)
    )
    angular_squared = _dot3(angular, angular)
    normalized_k = 2 * kinetic * total * angular_squared / (gravity**2 * pair_sum**3)

    assert 0 < delta < F(1, 10**48)
    assert 0 <= size < 4 * p**2 * delta / (p - delta) ** 2
    assert normalized_k < F(9, 10)
    rows = list(zip(masses, positions, velocities, strict=True))
    assert classify(rows, gravity=gravity, floor=1) == "hit"


def test_irrational_equilateral_rotation_stays():
    masses = (1, 2, 3)
    positions = ((0, 0, 0), (1, 1, 0), (1, 0, 1))
    normal = (1, -1, -1)
    velocities = tuple(_cross3(normal, q) for q in positions)
    gravity_scale, floor_scale = 10**60, 10**45
    gravity = F(isqrt(2 * gravity_scale**2) + 1, gravity_scale)
    floor = F(isqrt(2 * floor_scale**2) - 1, floor_scale)

    assert gravity**2 > 2
    assert floor > 0 and floor**2 < 2
    pairs = (
        (positions[0], positions[1]),
        (positions[0], positions[2]),
        (positions[1], positions[2]),
    )
    assert all(_dot3(_sub3(a, b), _sub3(a, b)) == 2 for a, b in pairs)

    # For pericentre 2/(2G-sqrt(2)) > d, compare positive rationals
    # after squaring 2dG-2 < d sqrt(2).
    difference = 2 * floor * gravity - 2
    assert difference > 0
    assert difference**2 < 2 * floor**2

    rows = list(zip(masses, positions, velocities, strict=True))
    assert classify(rows, gravity=gravity, floor=floor) == "stay"


def test_tilted_rational_equilateral_start_hits():
    masses = (1, 2, 3)
    positions = ((0, 0, 0), (1, 1, 0), (1, 0, 1))
    normal = (1, -1, -1)
    tilt = F(1, 10**50)
    velocities = tuple(
        tuple(spin[axis] + tilt * position[0] * normal[axis] for axis in range(3))
        for position in positions
        for spin in (_cross3(normal, position),)
    )
    gravity_scale, floor_scale = 10**60, 10**45
    gravity = F(isqrt(2 * gravity_scale**2) + 1, gravity_scale)
    floor = F(isqrt(2 * floor_scale**2) - 1, floor_scale)
    pairs = ((0, 1), (0, 2), (1, 2))
    assert all(
        _dot3(_sub3(positions[i], positions[j]), _sub3(positions[i], positions[j])) == 2
        for i, j in pairs
    )
    relative = _sub3(velocities[1], velocities[0])
    assert _dot3(relative, normal) == 3 * tilt

    rows = list(zip(masses, positions, velocities, strict=True))
    assert classify(rows, gravity=gravity, floor=floor) == "hit"
