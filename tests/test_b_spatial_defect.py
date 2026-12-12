"""Exact input inequalities only; the defect's hit implication is a hand join to note 81."""

import sys
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_high_binding import classify


def _dot(left, right):
    return sum(x * y for x, y in zip(left, right, strict=True))


def _cross(left, right):
    return (
        left[1] * right[2] - left[2] * right[1],
        left[2] * right[0] - left[0] * right[2],
        left[0] * right[1] - left[1] * right[0],
    )


def _subtract(left, right):
    return tuple(x - y for x, y in zip(left, right, strict=True))


def test_spatial_defect_input_inequalities():
    masses = (F(1), F(2), F(3))
    total_mass = sum(masses)
    pair_indices = tuple(combinations(range(3), 2))
    pair_weights = tuple(masses[i] * masses[j] for i, j in pair_indices)
    pair_sum = sum(pair_weights)
    p = min(pair_weights) / pair_sum
    root_floor = isqrt(10**120 // 3)
    t = F(root_floor - 1, 10**60)
    r = 1 + F(1, 10**50)
    h = F(1, 10**59)

    raw_positions = (
        (F(0), F(0), F(0)),
        (r, F(0), F(0)),
        (r / 2, r * t / (1 - t**2), F(0)),
    )
    raw_velocities = tuple(
        (-position[1], position[0], h * position[0]) for position in raw_positions
    )
    centre = tuple(
        sum(mass * position[axis] for mass, position in zip(masses, raw_positions, strict=True))
        / total_mass
        for axis in range(3)
    )
    drift = tuple(
        sum(mass * velocity[axis] for mass, velocity in zip(masses, raw_velocities, strict=True))
        / total_mass
        for axis in range(3)
    )
    positions = tuple(_subtract(position, centre) for position in raw_positions)
    velocities = tuple(_subtract(velocity, drift) for velocity in raw_velocities)

    equal_side = r * (1 + t**2) / (2 * (1 - t**2))
    distances = (r, equal_side, equal_side)
    distances_squared = tuple(
        _dot(
            _subtract(raw_positions[i], raw_positions[j]),
            _subtract(raw_positions[i], raw_positions[j]),
        )
        for i, j in pair_indices
    )
    assert tuple(distance**2 for distance in distances) == distances_squared
    assert all(distance > 1 for distance in distances)

    potential_sum = sum(
        weight / distance for weight, distance in zip(pair_weights, distances, strict=True)
    )
    kinetic = sum(
        mass * _dot(velocity, velocity) / 2
        for mass, velocity in zip(masses, velocities, strict=True)
    )
    gravity = 2 * kinetic / potential_sum
    energy = kinetic - gravity * potential_sum
    binding = -energy
    angular = tuple(
        sum(
            mass * _cross(position, velocity)[axis]
            for mass, position, velocity in zip(masses, positions, velocities, strict=True)
        )
        for axis in range(3)
    )
    angular_squared = _dot(angular, angular)
    delta = 1 - 2 * binding / (gravity * pair_sum)
    size = (
        sum(weight * distance**2 for weight, distance in zip(pair_weights, distances, strict=True))
        / pair_sum
        - 1
    )
    normalized_k = 2 * binding * total_mass * angular_squared / (gravity**2 * pair_sum**3)
    defect = total_mass / pair_sum * sum(
        mass * _dot(position, angular) ** 2 / angular_squared
        for mass, position in zip(masses, positions, strict=True)
    ) + 1 / (gravity * pair_sum) * sum(
        mass * _dot(velocity, angular) ** 2 / angular_squared
        for mass, velocity in zip(masses, velocities, strict=True)
    )
    rows = list(zip(masses, positions, velocities, strict=True))
    assert classify(rows, gravity=gravity, floor=1) == "hit"
    ratio = defect / (1 - normalized_k)

    assert gravity == 2 * kinetic / potential_sum
    assert energy == -kinetic and binding == kinetic
    assert 0 < delta < F(1, 10**48)
    assert 0 <= size < 4 * p**2 * delta / (p - delta) ** 2
    assert 1 - delta**2 < normalized_k < 1
    assert F(131, 100) < ratio < F(132, 100)
    assert defect > (1 + F(1, 10**6)) * (1 - normalized_k)
