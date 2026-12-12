"""Arithmetic and immediate escape checks for note 44.

Full verification including trajectory prefixes uses b_level_escape.py --replay.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "three_bodies"))

import any_start_map
import b_level_escape as escape
import b_match_level
import what_could_be_kept_map as kept
from j_monotone_map import angular_momentum_squared


def test_single_pair_reverses_relative_radial_speed():
    start = [(1, [0, 0], [3, 4]), (2, [1, 0], [0, 5]), (1, [0, 2], [1, 2])]
    expected = [(1, [0, 0], [-1, 4]), (2, [1, 0], [2, 5]), (1, [0, 2], [1, 2])]
    assert escape.reflect(start, (1, 0, 0)) == expected
    assert escape.reflect(start, (F(-2, 5), 0, 0)) == expected


def test_all_reflections_preserve_positions_energy_and_spin():
    trials = {**escape.WITNESSES, **{n: v[1:] for n, v in escape.PREFIXES.items()}}
    assert len(trials) == 179 and len(escape.PREFIXES) == 134
    for number, weights in trials.items():
        rows = any_start_map.draw("litmas", number)
        new = escape.reflect(rows, weights)
        assert new != rows and escape.reflect(new, weights) == rows
        assert [r[:2] for r in rows] == [r[:2] for r in new]
        assert angular_momentum_squared(rows) == angular_momentum_squared(new)
        old_energy, new_energy = kept.energy(rows), kept.energy(new)
        assert old_energy.lo == new_energy.lo < 0
        assert old_energy.hi == new_energy.hi < 0
    matched = {n for n, (_, accepted) in b_match_level.scan().items() if accepted}
    assert len(matched) == 20 and matched - trials.keys() == {1126}


def test_all_immediate_departures():
    assert len(escape.WITNESSES) == 45
    for number, weights in escape.WITNESSES.items():
        proof = escape.verify(number, weights)
        assert proof.speed > 0
        assert min(proof.far_min, proof.pair_min) > F(1, 1000)


def test_prefix_cannot_be_omitted():
    steps, *weights = escape.PREFIXES[1772]
    assert steps == 16
    with pytest.raises(ArithmeticError, match="unconfirmed"):
        escape.verify(1772, weights)


def test_reject_degenerate_direction_and_float_inputs():
    rows = any_start_map.draw("litmas", 1557)
    with pytest.raises(ValueError, match="zero reflection"):
        escape.reflect(rows, (0, 0, 0))
    with pytest.raises(TypeError):
        escape.reflect(rows, (0, 1, 1.0))
    with pytest.raises(ValueError, match="step count"):
        escape.verify(1557, (0, 1, 4), -1)
