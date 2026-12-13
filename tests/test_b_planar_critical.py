"""Exact planar starts excluded from the degree-four stable arc."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_arc as arc
import b_euler_cone as cone
import b_euler_signature as signature
import b_planar_critical as critical
from b_euler_exit import MASSES


@pytest.mark.parametrize(("sign", "answer"), [(1, "escape"), (-1, "hit")])
def test_planar_critical_witnesses(sign, answer):
    rows = critical.planar_critical(sign)
    data = cone._input(rows)
    assert tuple(row[0] for row in rows) == MASSES
    assert cone.compare(data) == 0
    assert cone.classify(rows) is None
    assert arc.classify(rows) == answer

    positions = [position for _, position, _ in data]
    velocities = [velocity for _, _, velocity in data]
    total = sum(MASSES)
    centre = tuple(
        sum(mass * position[axis] for mass, position in zip(MASSES, positions, strict=True)) / total
        for axis in range(3)
    )
    centre_speed = tuple(
        sum(mass * velocity[axis] for mass, velocity in zip(MASSES, velocities, strict=True))
        / total
        for axis in range(3)
    )
    spin = [F(0), F(0), F(0)]
    for mass, position, velocity in data:
        r = tuple(a - b for a, b in zip(position, centre, strict=True))
        v = tuple(a - b for a, b in zip(velocity, centre_speed, strict=True))
        spin[0] += mass * (r[1] * v[2] - r[2] * v[1])
        spin[1] += mass * (r[2] * v[0] - r[0] * v[2])
        spin[2] += mass * (r[0] * v[1] - r[1] * v[0])
    assert tuple(spin) == (F(0), F(0), cone.INERTIA)

    area = cone._cross(
        tuple(b - a for a, b in zip(positions[0], positions[1], strict=True)),
        tuple(c - a for a, c in zip(positions[0], positions[2], strict=True)),
    )
    assert area != (0, 0, 0)

    invariant = signature.signature(rows)
    offset = invariant.gap_12_squared - F(1, 4)
    centre_area = arc._value(arc.observables(4)[0], offset)
    tolerance = 200 * (abs(offset) / arc.RADIUS) ** 5
    difference = centre_area - invariant.difference_area_squared
    assert (difference - tolerance).sign() > 0 or (difference + tolerance).sign() < 0


def test_sign_domain():
    with pytest.raises(ValueError):
        critical.planar_critical(0)
