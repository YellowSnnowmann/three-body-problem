"""Exact input checks for the binary-clock certificate; the hit join is by hand."""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_binary_clock import hit_within_orbit

MASSES = (F(1, 2), F(1, 2), F(1))
FLOOR = F(1, 1000)


def _radial_rows():
    return (
        (MASSES[0], (F(-1), F(0)), (F(0), F(0))),
        (MASSES[1], (F(1), F(0)), (F(0), F(0))),
        (MASSES[2], (F(100), F(0)), (F(0), F(0))),
    )


def _with_translation_boost(rows, offset, boost):
    return tuple(
        (
            mass,
            tuple(x + offset[i] for i, x in enumerate(position)),
            tuple(x + boost[i] for i, x in enumerate(velocity)),
        )
        for mass, position, velocity in rows
    )


def _scale(rows, length, speed):
    return tuple(
        (
            mass,
            tuple(length * x for x in position),
            tuple(speed * x for x in velocity),
        )
        for mass, position, velocity in rows
    )


def test_low_spin_radial_and_small_spin_hits():
    assert hit_within_orbit(_radial_rows(), floor=FLOOR, gravity=1)

    spinning = (
        (MASSES[0], (F(-1), F(0)), (F(0), F(-1, 200))),
        (MASSES[1], (F(1), F(0)), (F(0), F(1, 200))),
        (MASSES[2], (F(100), F(0)), (F(0), F(0))),
    )
    spin = sum(
        mass * (position[0] * velocity[1] - position[1] * velocity[0])
        for mass, position, velocity in spinning
    )
    assert spin == F(1, 200)
    assert hit_within_orbit(spinning, floor=FLOOR, gravity=1)


def test_irrational_binary_and_outer_lengths_in_space():
    rows = (
        (MASSES[0], (F(-1, 2), F(-1, 2), F(0)), (F(0), F(0), F(0))),
        (MASSES[1], (F(1, 2), F(1, 2), F(0)), (F(0), F(0), F(0))),
        (MASSES[2], (F(100), F(100), F(100)), (F(0), F(0), F(0))),
    )
    assert isqrt(2) ** 2 != 2
    assert isqrt(30000) ** 2 != 30000
    assert hit_within_orbit(rows, floor=FLOOR, gravity=1)


def test_no_claim_for_safe_circular_fast_inbound_or_unbound_binary():
    circular = (
        (MASSES[0], (F(-2), F(0)), (F(0), F(-1, 4))),
        (MASSES[1], (F(2), F(0)), (F(0), F(1, 4))),
        (MASSES[2], (F(100), F(0)), (F(0), F(0))),
    )
    fast_inbound = (
        _radial_rows()[0],
        _radial_rows()[1],
        (MASSES[2], (F(100), F(0)), (F(-100), F(0))),
    )
    unbound_binary = (
        (MASSES[0], (F(-1), F(0)), (F(-1), F(0))),
        (MASSES[1], (F(1), F(0)), (F(1), F(0))),
        (MASSES[2], (F(100), F(0)), (F(0), F(0))),
    )
    assert not hit_within_orbit(circular, floor=FLOOR, gravity=1)
    assert not hit_within_orbit(fast_inbound, floor=FLOOR, gravity=1)
    assert not hit_within_orbit(unbound_binary, floor=FLOOR, gravity=1)


def test_translation_boost_and_units_with_gravity():
    rows = _radial_rows()
    moved = _with_translation_boost(rows, (F(3, 7), F(-5, 11)), (F(4, 9), F(-2, 5)))
    assert hit_within_orbit(moved, floor=FLOOR, gravity=1)

    # x -> 2x, v -> 3v implies t -> 2t/3 and G -> 2*3^2 G.
    scaled = _scale(rows, F(2), F(3))
    assert hit_within_orbit(scaled, floor=2 * FLOOR, gravity=18)


def test_closed_coordinate_intervals_are_supported():
    rows = (
        (MASSES[0], (F(-1), F(0)), (F(0), F(0))),
        (MASSES[1], (F(1), F(0)), (F(0), F(0))),
        (MASSES[2], ((F(100), F(100) + F(1, 10**30)), F(0)), (F(0), F(0))),
    )
    assert hit_within_orbit(rows, floor=FLOOR, gravity=1)


def test_invalid_masses_and_float_data_are_rejected():
    zero_mass = ((F(0), (F(-1), F(0)), (F(0), F(0))), *_radial_rows()[1:])
    negative_mass = ((F(-1), (F(-1), F(0)), (F(0), F(0))), *_radial_rows()[1:])
    float_coordinate = (
        (MASSES[0], (F(-1), F(0)), (F(0), F(0))),
        (MASSES[1], (F(1), F(0)), (F(0), F(0))),
        (MASSES[2], (100.0, F(0)), (F(0), F(0))),
    )
    with pytest.raises(ValueError):
        hit_within_orbit(zero_mass, floor=FLOOR, gravity=1)
    with pytest.raises(ValueError):
        hit_within_orbit(negative_mass, floor=FLOOR, gravity=1)
    with pytest.raises(TypeError):
        hit_within_orbit(float_coordinate, floor=FLOOR, gravity=1)


def test_apocentre_pericentre_hit_and_near_threshold_no_claim():
    binary = (
        (MASSES[0], (F(-1), F(0)), (F(0), F(-1, 4))),
        (MASSES[1], (F(1), F(0)), (F(0), F(1, 4))),
        (MASSES[2], (F(100), F(0)), (F(0), F(0))),
    )
    radius = F(2)
    relative_speed = F(1, 2)
    inverse_axis = 2 / radius - relative_speed**2
    semi_major = 1 / inverse_axis
    specific_energy = relative_speed**2 / 2 - 1 / radius
    angular_squared = (radius * relative_speed) ** 2
    eccentricity_squared = 1 + 2 * specific_energy * angular_squared
    assert inverse_axis == F(3, 4)
    assert semi_major == F(4, 3)
    assert eccentricity_squared == F(1, 4)
    assert semi_major * (1 + F(1, 2)) == radius
    pericentre = semi_major * (1 - F(1, 2))
    assert pericentre == F(2, 3)

    hit_floor = F(3, 4)
    assert hit_floor > pericentre
    assert all(gap > hit_floor for gap in (F(2), F(99), F(101)))
    assert hit_within_orbit(binary, floor=hit_floor, gravity=1)

    near_floor = pericentre + F(1, 10000)
    normalized_floor = near_floor * inverse_axis
    assert F(1, 2) < normalized_floor < F(1, 2) + F(1, 1000)
    assert all(gap > near_floor for gap in (F(2), F(99), F(101)))
    assert not hit_within_orbit(binary, floor=near_floor, gravity=1)
