"""An exact moderate-delta hit example for the quarter-turn test in note 82."""

import sys
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_high_binding import classify


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _difference(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def test_exact_moderate_delta_quarter_turn_hit():
    masses = (F(1), F(2), F(3))
    total = sum(masses)
    floor = F(1)
    r = 1 + F(1, 10**7)
    t = F(isqrt(10**28 // 3), 10**14)
    raw_positions = ((F(0), F(0)), (r, F(0)), (r / 2, r * t / (1 - t**2)))
    radial_speed = F(1, 10**4)
    raw_velocities = tuple(
        (-position[1] + radial_speed * position[0], position[0] + radial_speed * position[1])
        for position in raw_positions
    )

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

    pair_data = []
    for i, j in combinations(range(3), 2):
        place = _difference(positions[i], positions[j])
        speed = _difference(velocities[i], velocities[j])
        pair_data.append((masses[i] * masses[j], place, speed, _dot(place, place)))

    long_side = r * (1 + t**2) / (2 * (1 - t**2))
    lengths = (r, long_side, long_side)
    assert all(length > floor for length in lengths)
    pair_sum = sum(weight for weight, *_ in pair_data)
    potential = sum(
        weight / length for (weight, *_), length in zip(pair_data, lengths, strict=True)
    )
    kinetic = sum(
        mass * _dot(velocity, velocity) / 2
        for mass, velocity in zip(masses, velocities, strict=True)
    )
    gravity = 2 * kinetic / potential
    binding = kinetic
    delta = 1 - 2 * binding * floor / (gravity * pair_sum)
    p = min(weight for weight, *_ in pair_data) / pair_sum
    angular_momentum = sum(
        mass * (position[0] * velocity[1] - position[1] * velocity[0])
        for mass, position, velocity in zip(masses, positions, velocities, strict=True)
    )
    normalized_k = 2 * binding * total * angular_momentum**2 / (gravity**2 * pair_sum**3)

    # Strict shape and size hypotheses used by the quarter-turn estimate.
    assert p > F(1, 10)
    assert pair_sum > total**2 / 5
    assert F(1, 10**8) < delta < F(1, 10**6)
    y = sum(w * r2 for w, _, _, r2 in pair_data) / pair_sum - 1
    assert 0 < y < 4 * p**2 * delta / (p - delta) ** 2
    assert normalized_k > 1 - 200 * delta / p
    assert normalized_k < 1

    # For the first pair, square the positive-denominator comparison exactly.
    _, place, speed, _ = pair_data[0]
    gm = gravity * total
    speed_size_error = abs(floor * _dot(speed, speed) / gm - 1)
    assert speed_size_error < 21 * delta / p
    radial_dot = abs(_dot(place, speed))
    assert radial_dot**2 > (29 * delta / p) ** 2 * gm

    rows = tuple(zip(masses, positions, velocities, strict=True))
    assert classify(rows, gravity=gravity, floor=floor) == "hit"
