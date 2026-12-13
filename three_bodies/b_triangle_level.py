"""Exact scaled energy and spin data for planar triangle starts, note 164.

The reduction to weighted pair differences is joined by hand to note 164.
These rational invariants do not classify the motion. No external sources are
used.
"""

from fractions import Fraction as F
from itertools import combinations

from b_critical_energy import _fraction


def invariants(rows, gravity, floor):
    """Return spin sign, squared speed scale, spin coefficient, speed square, first side.

    Rows are three exact ``(mass, position, velocity)`` triples in the plane.
    Pair weights are ``m_i*m_j / sum(m_i*m_j)`` in index order 01, 02, 12.
    """
    if len(rows) != 3:
        raise ValueError("three planar rows are required")
    masses, positions, velocities = [], [], []
    for row in rows:
        if len(row) != 3 or len(row[1]) != 2 or len(row[2]) != 2:
            raise ValueError("each row needs a mass and planar position and velocity")
        masses.append(_fraction(row[0]))
        positions.append(tuple(_fraction(value) for value in row[1]))
        velocities.append(tuple(_fraction(value) for value in row[2]))
    gravity, floor = _fraction(gravity), _fraction(floor)

    pairs = tuple((i, j, masses[i] * masses[j]) for i, j in combinations(range(3), 2))
    pair_sum = sum(weight for _, _, weight in pairs)
    weights = tuple(weight / pair_sum for _, _, weight in pairs)
    speed_scale2 = floor / (gravity * sum(masses))

    spin = F(0)
    squared_speed = F(0)
    first_side = None
    for index, ((i, j, _), weight) in enumerate(zip(pairs, weights, strict=True)):
        position = tuple(positions[j][axis] - positions[i][axis] for axis in range(2))
        velocity = tuple(velocities[j][axis] - velocities[i][axis] for axis in range(2))
        scaled_position = tuple(value / floor for value in position)
        spin += weight * (scaled_position[0] * velocity[1] - scaled_position[1] * velocity[0])
        squared_speed += weight * sum(value**2 for value in velocity)
        if index == 0:
            first_side = scaled_position

    sign = (spin > 0) - (spin < 0)
    first_side = (first_side[0], sign * first_side[1])
    return sign, speed_scale2, abs(spin), squared_speed * speed_scale2, first_side
