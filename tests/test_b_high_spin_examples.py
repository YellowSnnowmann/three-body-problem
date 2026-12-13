"""Exact input inequalities only; the hit implication is a hand join to note 80."""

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
    return left[0] * right[1] - left[1] * right[0]


def _subtract(left, right):
    return tuple(x - y for x, y in zip(left, right, strict=True))


def _example(k):
    masses = (F(1), F(2), F(3))
    root_floor = isqrt(10**120 // 3)
    t = F(root_floor, 10**60)
    r = 1 + F(1, 10**50)
    raw_positions = ((F(0), F(0)), (r, F(0)), (r / 2, r * t / (1 - t**2)))
    raw_velocities = tuple(
        (-position[1] + k * position[0], position[0] + k * position[1])
        for position in raw_positions
    )
    total_mass = sum(masses)
    centre = tuple(
        sum(mass * position[axis] for mass, position in zip(masses, raw_positions, strict=True))
        / total_mass
        for axis in range(2)
    )
    drift = tuple(
        sum(mass * velocity[axis] for mass, velocity in zip(masses, raw_velocities, strict=True))
        / total_mass
        for axis in range(2)
    )
    positions = tuple(_subtract(position, centre) for position in raw_positions)
    velocities = tuple(_subtract(velocity, drift) for velocity in raw_velocities)
    assert velocities == tuple(
        (-position[1] + k * position[0], position[0] + k * position[1]) for position in positions
    )
    distances_squared = tuple(
        _dot(
            _subtract(raw_positions[i], raw_positions[j]),
            _subtract(raw_positions[i], raw_positions[j]),
        )
        for i, j in combinations(range(3), 2)
    )
    distances = (r, r * (1 + t**2) / (2 * (1 - t**2)), r * (1 + t**2) / (2 * (1 - t**2)))
    assert tuple(distance**2 for distance in distances) == distances_squared

    pair_weights = tuple(masses[i] * masses[j] for i, j in combinations(range(3), 2))
    pair_sum = sum(pair_weights)
    potential_sum = sum(
        weight / distance for weight, distance in zip(pair_weights, distances, strict=True)
    )
    kinetic = sum(
        mass * _dot(velocity, velocity) / 2
        for mass, velocity in zip(masses, velocities, strict=True)
    )
    angular_momentum = sum(
        mass * _cross(position, velocity)
        for mass, position, velocity in zip(masses, positions, velocities, strict=True)
    )
    gravity = 2 * kinetic / potential_sum
    energy = kinetic - gravity * potential_sum
    binding = -energy
    delta = 1 - 2 * binding / (gravity * pair_sum)
    y = (
        sum(weight * distance**2 for weight, distance in zip(pair_weights, distances, strict=True))
        / pair_sum
        - 1
    )
    p = min(pair_weights) / pair_sum
    normalized_k = 2 * binding * total_mass * angular_momentum**2 / (gravity**2 * pair_sum**3)
    rows = list(zip(masses, positions, velocities, strict=True))
    assert classify(rows, gravity=gravity, floor=1) == "hit"
    return distances, kinetic, potential_sum, gravity, energy, binding, delta, y, p, normalized_k


def test_exact_high_spin_hit_input_inequalities():
    d = F(1)
    for distance in _example(F(0))[0]:
        assert distance > d

    for k in (F(0), F(1, 2 * 10**50), F(3, 10**50)):
        _, kinetic, potential, gravity, energy, binding, delta, y, p, normalized_k = _example(k)
        assert gravity == 2 * kinetic / potential
        assert energy == -kinetic
        assert binding == kinetic
        assert 0 < delta < F(1, 10**48)
        assert y < 4 * p**2 * delta / (p - delta) ** 2
        if k == 0:
            assert normalized_k > 1
        elif k == F(1, 2 * 10**50):
            assert 1 - delta**2 < normalized_k < 1
        else:
            assert normalized_k < 1 - delta**2
