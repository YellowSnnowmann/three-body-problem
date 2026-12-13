"""Exact tilt decomposition checks for the rational triangle in note 166.

The construction of this family and the physical interpretation of its
components are hand joins in note 166. The tests use exact rational data.
"""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_high_binding import classify
from b_radical_sign import radical_sign
from b_triangle_tilt import section


def _case():
    scale = 10**100
    square = 2 * scale**2
    root = isqrt(square)
    gravity = F(root + int(root**2 < square), scale)
    amplitude = F(1, 10**41)
    denominator = (10**41 + 1) ** 2
    numerator = 2 * (scale * 10**41) ** 2
    floor = F(isqrt(numerator // denominator), scale)

    positions = ((0, 0, 0), (1, 1, 0), (1, 0, 1))
    normal = (1, -1, -1)
    rows = []
    for mass, position in zip((1, 2, 3), positions, strict=True):
        rotated = (
            normal[1] * position[2] - normal[2] * position[1],
            normal[2] * position[0] - normal[0] * position[2],
            normal[0] * position[1] - normal[1] * position[0],
        )
        velocity = tuple(
            rotated[axis]
            + amplitude * F(1, 5) * position[axis]
            + amplitude * F(1, 100) * position[0] * normal[axis]
            for axis in range(3)
        )
        rows.append((mass, position, velocity))
    return tuple(rows), gravity, floor, amplitude


def _dot(left, right):
    return sum(a * b for a, b in zip(left, right, strict=True))


def _cross(left, right):
    return (
        left[1] * right[2] - left[2] * right[1],
        left[2] * right[0] - left[0] * right[2],
        left[0] * right[1] - left[1] * right[0],
    )


def _total_speed2(rows, gravity, floor):
    total_mass = sum(mass for mass, _, _ in rows)
    centre_velocity = tuple(
        sum(mass * velocity[axis] for mass, _, velocity in rows) / total_mass for axis in range(3)
    )
    kinetic = (
        sum(
            mass
            * _dot(
                tuple(x - y for x, y in zip(velocity, centre_velocity, strict=True)),
                tuple(x - y for x, y in zip(velocity, centre_velocity, strict=True)),
            )
            for mass, _, velocity in rows
        )
        / 2
    )
    pair_sum = sum(rows[i][0] * rows[j][0] for i, j in ((0, 1), (0, 2), (1, 2)))
    return 2 * floor * kinetic / (gravity * pair_sum)


def test_tilt_section_has_the_expected_exact_components_and_hit():
    rows, gravity, floor, amplitude = _case()
    radius2, transverse2, radial2, tilt2, shape2 = section(rows, gravity, floor)

    low_radius = 1 + F(999, 1000) * amplitude
    high_radius = 1 + F(1001, 1000) * amplitude
    assert low_radius**2 < radius2 < high_radius**2
    assert abs(transverse2 - (1 - amplitude)) < amplitude / 1000
    assert (amplitude / 10) ** 2 < radial2 < (F(13, 100) * amplitude) ** 2
    assert (amplitude / 1000) ** 2 < tilt2 < (amplitude / 100) ** 2
    assert shape2 == 0
    assert all(type(value) is F for value in (radius2, transverse2, radial2, tilt2, shape2))
    assert classify(rows, gravity, floor) == "hit"

    delta = [(F(1), F(1)), (_total_speed2(rows, gravity, floor), F(1)), (-floor, F(2))]
    assert radical_sign(delta) > 0
    assert radical_sign([*delta, (-F(1, 10**40), F(1))]) < 0


def test_section_and_classification_are_boost_invariant():
    rows, gravity, floor, _ = _case()
    boost = (F(7, 3), F(-2, 5), F(11, 7))
    boosted = tuple(
        (mass, position, tuple(v + b for v, b in zip(velocity, boost, strict=True)))
        for mass, position, velocity in rows
    )

    assert section(boosted, gravity, floor) == section(rows, gravity, floor)
    assert classify(boosted, gravity, floor) == classify(rows, gravity, floor) == "hit"


def test_section_rejects_invalid_inputs():
    rows, gravity, floor, _ = _case()
    with pytest.raises(ValueError, match="three spatial"):
        section(rows[:2], gravity, floor)
    with pytest.raises(TypeError):
        section([(1.0, *rows[0][1:]), *rows[1:]], gravity, floor)
    with pytest.raises(ValueError, match="positive"):
        section(rows, 0, floor)
    with pytest.raises(ValueError, match="equilateral"):
        section((rows[0], rows[1], (3, (2, 0, 1), rows[2][2])), gravity, floor)
    with pytest.raises(ValueError, match="spin"):
        section(tuple((mass, position, (0, 0, 0)) for mass, position, _ in rows), gravity, floor)
