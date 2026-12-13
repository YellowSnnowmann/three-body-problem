"""Exact input checks. The planar force argument in note 86 is a hand join."""

import sys
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_high_binding import _rate_obstruction, classify


def _dot(left, right):
    return sum(x * y for x, y in zip(left, right, strict=True))


def _difference(left, right):
    return tuple(x - y for x, y in zip(left, right, strict=True))


def _example():
    masses = (F(1), F(2), F(3))
    total = sum(masses)
    pairs = tuple(combinations(range(3), 2))
    weights = tuple(masses[i] * masses[j] for i, j in pairs)
    pair_sum = sum(weights)

    root = isqrt(10**120 // 3)
    t = F(root - 1, 10**60)
    u = F(root - 2, 10**60)
    a = 2 * t / (1 - t**2)
    b = 2 * u / (1 - u**2)
    scale = 1 + F(1, 10**50)
    x = scale * b / (a + b)
    raw_positions = ((F(0), F(0)), (scale, F(0)), (x, a * x))

    k = F(1, 2 * 10**50)
    e = -F(1, 10**60)
    raw_velocities = tuple((-y + k * px + e * px, px + k * y) for px, y in raw_positions)
    centre = tuple(
        sum(mass * position[axis] for mass, position in zip(masses, raw_positions, strict=True))
        / total
        for axis in range(2)
    )
    drift = tuple(
        sum(mass * velocity[axis] for mass, velocity in zip(masses, raw_velocities, strict=True))
        / total
        for axis in range(2)
    )
    positions = tuple(
        tuple(position[axis] - centre[axis] for axis in range(2)) for position in raw_positions
    )
    velocities = tuple(
        tuple(velocity[axis] - drift[axis] for axis in range(2)) for velocity in raw_velocities
    )

    side_a = scale * b * (1 + t**2) / ((a + b) * (1 - t**2))
    side_b = scale * a * (1 + u**2) / ((a + b) * (1 - u**2))
    lengths = (scale, side_a, side_b)
    pair_data = []
    for (i, j), weight in zip(pairs, weights, strict=True):
        place = _difference(positions[i], positions[j])
        speed = _difference(velocities[i], velocities[j])
        pair_data.append((weight, place, speed, _dot(place, place), _dot(place, speed)))

    potential = sum(weight / length for weight, length in zip(weights, lengths, strict=True))
    kinetic = sum(
        mass * _dot(velocity, velocity) / 2
        for mass, velocity in zip(masses, velocities, strict=True)
    )
    gravity = 2 * kinetic / potential
    delta = 1 - 2 * kinetic / (gravity * pair_sum)
    angular_momentum = sum(
        mass * (position[0] * velocity[1] - position[1] * velocity[0])
        for mass, position, velocity in zip(masses, positions, velocities, strict=True)
    )
    normalized_k = 2 * kinetic * total * angular_momentum**2 / (gravity**2 * pair_sum**3)
    mean_gap_squared = sum(data[0] * data[3] for data in pair_data) / pair_sum
    covariance = (
        sum(
            weight * (gap_squared - mean_gap_squared) * radial_product
            for weight, _, _, gap_squared, radial_product in pair_data
        )
        / pair_sum
    )
    rates = tuple(
        radial_product / gap_squared for _, _, _, gap_squared, radial_product in pair_data
    )
    mean_rate = sum(weight * rate for weight, rate in zip(weights, rates, strict=True)) / pair_sum
    rate_variance = (
        sum(weight * (rate - mean_rate) ** 2 for weight, rate in zip(weights, rates, strict=True))
        / pair_sum
    )
    rows = tuple(zip(masses, positions, velocities, strict=True))
    return rows, gravity, delta, normalized_k, covariance, rate_variance, lengths


def test_negative_planar_correlation_with_nonzero_shape_turn():
    rows, gravity, delta, normalized_k, covariance, rate_variance, lengths = _example()

    assert len(set(lengths)) == 3
    assert all(length > 1 for length in lengths)
    assert 0 < delta < F(1, 10**40)
    assert normalized_k > 1 - delta**2
    assert normalized_k < 1
    assert covariance < 0
    assert rate_variance > 0

    assert classify(rows, gravity=gravity, floor=1) == "hit"


def test_rational_mass_root_area_formula():
    # For equal masses B = Id/2. The gap and rate vectors meet at 120 degrees.
    g = (F(1), F(-1), F(0))
    k = (F(0), F(1), F(-1))
    assert _rate_obstruction((F(1),) * 3, g, k, F(1)) == F(-37, 4)
    assert _rate_obstruction((F(1),) * 3, g, k, F(2)) == F(-5, 2)


def test_planar_motion_in_space():
    rows, gravity, *_ = _example()
    for y, z in ((F(3, 5), F(4, 5)), (F(isqrt(10**400 // 2), 10**200),) * 2):
        # The second embedding very slightly changes lengths and has an
        # irrational unit normal. Both sets of physical inputs are rational.
        lifted = [(m, (a, y * b, z * b), (u, y * v, z * v)) for m, (a, b), (u, v) in rows]
        assert classify(lifted, gravity=gravity, floor=1) == "hit"
