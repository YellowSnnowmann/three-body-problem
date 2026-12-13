"""Exact spatial critical-energy witnesses from note 67."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_cone as cone
import b_euler_twins as twins
from b_euler_exit import MASSES


@pytest.mark.parametrize(("sign", "answer"), [(1, "escape"), (-1, "hit")])
def test_critical_spatial_twins(sign, answer):
    rows = twins.critical(sign)
    assert tuple(row[0] for row in rows) == MASSES

    spin = [F(0), F(0), F(0)]
    kinetic = F(0)
    for mass, position, velocity in rows:
        x, y, z = position
        u, v, w = velocity
        spin[0] += mass * (y * w - z * v)
        spin[1] += mass * (z * u - x * w)
        spin[2] += mass * (x * v - y * u)
        kinetic += mass * (u * u + v * v + w * w) / 2

    potential = sum(
        MASSES[i] * MASSES[j] / abs(rows[i][1][0] - rows[j][1][0])
        for i in range(3)
        for j in range(i + 1, 3)
    )
    inertia = F(32549, 168100)
    assert tuple(spin) == (0, 0, inertia / 22)
    assert kinetic - potential == -484 * inertia / 2

    gaps = [abs(rows[i][1][0] - rows[j][1][0]) for i in range(3) for j in range(i + 1, 3)]
    assert min(gaps) > F(1, 1000)
    assert all(row[1][1:] == (0, 0) for row in rows)
    transverse = [row[2][1:] for row in rows]
    assert any(a * d - b * c for a, b in transverse for c, d in transverse)
    assert cone.classify(rows) == answer


def test_domain():
    with pytest.raises(ValueError):
        twins.critical(0)
    with pytest.raises(ValueError):
        twins.critical(F(1))
