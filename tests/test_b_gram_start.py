"""Exact Gram-chart preparation checks for note 173."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from b_clock_interval import Interval
from b_gram_start import prepare
from tilt_launch import launch


def _time_reverse(rows):
    return tuple(
        (mass, position, tuple(-value for value in velocity)) for mass, position, velocity in rows
    )


def _zero_spin_rows():
    masses = (F(9), F(9), F(7))
    positions = ((F(0), F(0)), (F(3), F(0)), (F(0), F(4)))
    distances2 = (F(9), F(16), F(25))
    weights = (F(81), F(63), F(63))
    pair_sum = sum(weights)
    floor = F(4)
    inertia_sum = sum(
        weight * distance2 for weight, distance2 in zip(weights, distances2, strict=True)
    )
    assert inertia_sum == pair_sum * floor**2
    binding_geometry = (
        2
        * floor
        * sum(
            weight / distance for weight, distance in zip(weights, (F(3), F(4), F(5)), strict=True)
        )
        / pair_sum
    )
    kinetic_geometry = inertia_sum / pair_sum
    total_mass = sum(masses)
    delta = F(1, 10**50)
    gravity = floor * kinetic_geometry / (total_mass * (binding_geometry - 1 + delta))
    rows = tuple(
        (mass, position, position) for mass, position in zip(masses, positions, strict=True)
    )
    return rows, gravity, floor


def test_prepare_selects_the_positive_order():
    rows, gravity, floor = launch()
    forward_masses, forward = prepare(rows, gravity, floor, 512)
    reverse_masses, reverse = prepare(_time_reverse(rows), gravity, floor, 512)

    assert forward_masses == (F(1), F(2), F(3))
    assert reverse_masses == (F(1), F(3), F(2))
    assert len(forward) == len(reverse) == 10
    assert all(isinstance(value, Interval) for value in (*forward, *reverse))
    assert all(max(abs(value.lo), abs(value.hi)) < F(1, 10**30) for value in forward + reverse)
    # An interchange restores the same ordered state. Time reversal in
    # general changes the Gram perturbation even after ordering.
    reordered, offsets = prepare((rows[0], rows[2], rows[1]), gravity, floor, 512)
    assert reordered == forward_masses
    assert [(x.lo, x.hi) for x in offsets] == [(x.lo, x.hi) for x in forward]


def test_prepare_screens_and_rejects_domain_failures():
    rows, gravity, floor = launch()
    too_close = (rows[0], rows[1], (rows[2][0], rows[1][1], rows[2][2]))
    half_speed = tuple(
        (mass, position, tuple(value / 2 for value in velocity))
        for mass, position, velocity in rows
    )
    assert prepare(too_close, gravity, floor, 128) is None
    assert prepare(half_speed, gravity, floor, 128) is None
    assert prepare(*_zero_spin_rows(), bits=128) is None

    bad_mass = tuple(
        (10 if index == 2 else mass, position, velocity)
        for index, (mass, position, velocity) in enumerate(rows)
    )
    with pytest.raises(ValueError, match="mass band"):
        prepare(bad_mass, gravity, floor, 128)
    with pytest.raises(TypeError):
        prepare(((1.0, *rows[0][1:]), *rows[1:]), gravity, floor, 128)
    with pytest.raises(ValueError, match="positive"):
        prepare(rows, 0, floor, 128)
    with pytest.raises(ValueError, match="dimension"):
        prepare(((1, (0, 0), (0, 0)), *rows[1:]), gravity, floor, 128)


def test_positive_binding_outside_band_is_rejected():
    rows, gravity, floor = launch(scale=F(1, 10**20))
    with pytest.raises(ValueError, match="positive binding band"):
        prepare(rows, gravity, floor, 128)
