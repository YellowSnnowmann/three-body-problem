"""Exact handover-gate examples. The derivation is joined by reading."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import any_start_map
import b_handover_gate as handover


@pytest.mark.parametrize(
    ("number", "middle", "cutoff", "binding_floor", "gap_ceiling"),
    [
        (101, 1, F(39, 100), F(7, 100), F(654, 1000)),
        (551, 2, F(42, 100), F(9, 100), F(484, 1000)),
        (1059, 0, F(16, 100), F(1, 100), F(157, 1000)),
        (1561, 1, F(34, 100), F(3, 100), F(181, 1000)),
    ],
)
def test_named_starts_clear_the_exact_gate(number, middle, cutoff, binding_floor, gap_ceiling):
    result = handover.gate(any_start_map.draw("litmas", number), middle, cutoff)
    assert result is not None
    assert result.middle == middle
    assert isinstance(result.ratio, F)
    assert isinstance(result.binding_fraction, F)
    assert isinstance(result.gap, F)
    assert result.binding_fraction > binding_floor
    assert result.gap < gap_ceiling


def test_gate_is_invariant_under_common_position_and_velocity_shifts():
    rows = any_start_map.draw("litmas", 1059)
    position_shift = (F(7), F(-3), F(2))
    velocity_shift = (F(2, 5), F(-1, 7), F(3, 11))
    shifted = [
        (
            mass,
            tuple(x + offset for x, offset in zip(place, position_shift, strict=True)),
            tuple(x + offset for x, offset in zip(velocity, velocity_shift, strict=True)),
        )
        for mass, place, velocity in rows
    ]
    cutoff = F(16, 100)
    original = handover.gate(rows, 0, cutoff)
    translated = handover.gate(shifted, 0, cutoff)
    assert translated == original


def test_gate_rejects_invalid_middle_cutoff_and_inexact_rows():
    rows = any_start_map.draw("litmas", 101)
    for middle in (-1, 3, 1.0, True):
        with pytest.raises((TypeError, ValueError)):
            handover.gate(rows, middle, F(39, 100))
    for cutoff in (F(0), F(1), F(-1, 2), F(3, 2)):
        with pytest.raises(ValueError):
            handover.gate(rows, 1, cutoff)
    with pytest.raises(TypeError):
        handover.gate(rows, 1, 0.39)

    inexact_rows = list(rows)
    mass, place, velocity = inexact_rows[0]
    inexact_rows[0] = (float(mass), place, velocity)
    with pytest.raises(TypeError):
        handover.gate(inexact_rows, 1, F(39, 100))


def test_positive_width_around_each_exchange():
    for number, i, t, bound in (
        (101, 1, 40, 68),
        (551, 2, 42, 90),
        (1059, 0, 18, 5),
        (1561, 1, 36, 30),
    ):
        rows = any_start_map.draw("litmas", number)
        result = handover.gate(rows, i, F(t, 100), excess=F(1, 500))
        assert result.binding_fraction > F(bound, 1000)
    with pytest.raises(ValueError):
        handover.gate(rows, i, F(t, 100), excess=-1)


def test_fixed_floor_blocks_an_exchange_after_rational_rescaling():
    from b_confined_pair import diameter
    from b_match_level import levels

    rows = any_start_map.draw("litmas", 1059)

    def scaled(s):
        return [(m, tuple(x / s**2 for x in p), tuple(x * s for x in u)) for m, p, u in rows]

    assert handover.confinement(rows, 0, F(4, 25)) is None
    pair, width, bound = handover.confinement(scaled(13), 0, F(4, 25))
    assert pair == (0, 1) and width < F(12, 1000) and bound is None
    assert all(x.b.lo > F(1, 1000) for x in levels(scaled(13))[:2])
    pair, width, bound = handover.confinement(scaled(16), 0, F(4, 25))
    assert pair == (0, 1) and width < F(8, 1000) and bound < F(289, 1000)
    assert diameter(scaled(16)) is None
    first, alternative, _ = levels(scaled(16))
    assert first.b.hi < F(1, 1000) < alternative.b.lo


def test_unequal_elliptic_family_with_a_safe_member_and_an_open_euler_order():
    from b_confined_pair import diameter
    from j_monotone_map import angular_momentum_squared
    from what_could_be_kept_map import energy

    m = (F(33872, 19479), F(592, 19479), F(1776, 19479))
    positions = (F(0), F(1), F(4, 3))
    acc = [
        sum(m[j] * (y - x) / abs(y - x) ** 3 for j, y in enumerate(positions) if i != j)
        for i, x in enumerate(positions)
    ]
    assert all(g - acc[0] == -x for g, x in zip(acc, positions, strict=True))
    floor = F(1, 1000)
    for speed in (F(101, 100), F(26, 25)):
        rows = [(a, (x / 324, 0), (0, 18 * speed * x)) for a, x in zip(m, positions, strict=True)]
        binding = -energy(rows)
        assert m[0] * m[1] < 2 * binding.lo * floor < 2 * binding.hi * floor < m[0] * m[2]
        assert F(1, 3 * 324) > floor and 1 < speed**2 < 2
        assert (F(4, 3 * 324) * speed**2 / (2 - speed**2)) < F(1, 200)
        assert diameter(rows) is None
        cert = handover.gate(rows, 0, F(1, 5))
        assert cert.gap < F(84, 100000) and cert.binding_fraction > F(7, 100)
        pair, width, bound = handover.confinement(rows, 0, F(1, 5))
        assert pair == (0, 1) and width < F(9, 1000) and bound < F(6, 5)
        # K/(M I U²) at the collinear central shape is below one.
        potential = m[0] * m[1] + F(3, 4) * m[0] * m[2] + 3 * m[1] * m[2]
        inertia = (m[0] * m[1] + F(16, 9) * m[0] * m[2] + m[1] * m[2] / 9) / sum(m)
        assert inertia == potential
        assert 2 * binding.hi * angular_momentum_squared(rows) < inertia * potential**2
