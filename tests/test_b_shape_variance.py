"""Exact covariance data. The orbit implication is a hand join to note 85."""

import sys
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_high_binding import classify


def _dot(left, right):
    return sum(x * y for x, y in zip(left, right, strict=True))


def _difference(left, right):
    return tuple(x - y for x, y in zip(left, right, strict=True))


def test_positive_covariance_and_shape_variance_force_hit():
    masses = (F(1), F(2), F(3))
    total = sum(masses)
    pairs = tuple(combinations(range(3), 2))
    weights = tuple(masses[i] * masses[j] for i, j in pairs)
    pair_sum = sum(weights)

    floor_root = isqrt(10**120 // 3)
    t = F(floor_root - 1, 10**60)
    u = F(floor_root - 2, 10**60)
    a = 2 * t / (1 - t**2)
    b = 2 * u / (1 - u**2)
    scale = 1 + F(1, 10**50)
    x = scale * b / (a + b)
    raw_positions = ((F(0), F(0), F(0)), (scale, F(0), F(0)), (x, a * x, F(0)))

    k = F(1, 2 * 10**50)
    e = F(1, 10**60)
    h = F(1, 10**55)
    raw_velocities = tuple((-y + k * px + e * px, px + k * y, h * px) for px, y, _ in raw_positions)

    centre = tuple(
        sum(mass * position[axis] for mass, position in zip(masses, raw_positions, strict=True))
        / total
        for axis in range(3)
    )
    drift = tuple(
        sum(mass * velocity[axis] for mass, velocity in zip(masses, raw_velocities, strict=True))
        / total
        for axis in range(3)
    )
    positions = tuple(
        tuple(position[axis] - centre[axis] for axis in range(3)) for position in raw_positions
    )
    velocities = tuple(
        tuple(velocity[axis] - drift[axis] for axis in range(3)) for velocity in raw_velocities
    )

    pair_data = []
    for (i, j), weight in zip(pairs, weights, strict=True):
        place = _difference(positions[i], positions[j])
        speed = _difference(velocities[i], velocities[j])
        pair_data.append((weight, place, speed, _dot(place, place), _dot(place, speed)))

    side_a = scale * b * (1 + t**2) / ((a + b) * (1 - t**2))
    side_b = scale * a * (1 + u**2) / ((a + b) * (1 - u**2))
    lengths = (scale, side_a, side_b)
    assert len(set(lengths)) == 3
    assert all(length > 1 for length in lengths)
    assert tuple(length**2 for length in lengths) == tuple(row[3] for row in pair_data)

    potential = sum(weight / length for weight, length in zip(weights, lengths, strict=True))
    kinetic = sum(
        mass * _dot(velocity, velocity) / 2
        for mass, velocity in zip(masses, velocities, strict=True)
    )
    gravity = 2 * kinetic / potential
    binding = kinetic
    delta = 1 - 2 * binding / (gravity * pair_sum)
    angular = (
        sum(
            mass * (position[1] * velocity[2] - position[2] * velocity[1])
            for mass, position, velocity in zip(masses, positions, velocities, strict=True)
        ),
        sum(
            mass * (position[2] * velocity[0] - position[0] * velocity[2])
            for mass, position, velocity in zip(masses, positions, velocities, strict=True)
        ),
        sum(
            mass * (position[0] * velocity[1] - position[1] * velocity[0])
            for mass, position, velocity in zip(masses, positions, velocities, strict=True)
        ),
    )
    angular_squared = _dot(angular, angular)
    normalized_k = 2 * binding * total * angular_squared / (gravity**2 * pair_sum**3)

    mean_squared_gap = sum(row[0] * row[3] for row in pair_data) / pair_sum
    covariance = (
        sum(
            weight * (squared_gap - mean_squared_gap) * radial_product
            for weight, _, _, squared_gap, radial_product in pair_data
        )
        / pair_sum
    )
    shape_variance = (
        sum(
            weight * (squared_gap - mean_squared_gap) ** 2
            for weight, _, _, squared_gap, _ in pair_data
        )
        / pair_sum
    )

    normal2 = sum(m * v[2] ** 2 for m, v in zip(masses, velocities, strict=True)) / (
        gravity * pair_sum
    )
    assert 0 < delta < F(1, 10**40)
    assert 0 < 10**12 * normal2**2 < shape_variance
    assert covariance > 0
    assert shape_variance > F(1, 10**130)
    assert normalized_k > 1 - delta**2
    assert normalized_k < 1
    assert classify(tuple(zip(masses, positions, velocities, strict=True)), gravity, 1) == "hit"
