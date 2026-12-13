"""Exact cancellation and classifier checks for note-170 launch fixtures."""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_high_binding import classify
from b_tilt_shift import residual
from b_tilt_triples import triples
from tilt_launch import launch


def _data(case):
    rows, gravity, floor = case
    masses = tuple(row[0] for row in rows)
    positions = tuple(row[1] for row in rows)
    velocities = tuple(row[2] for row in rows)
    gm = gravity * sum(masses)
    g, raw_k, y, orientation = triples(masses, positions, velocities, gm, floor)
    return rows, gravity, floor, masses, gm, g, raw_k, y, orientation


def _is_zero_residual(case_data):
    _, _, floor, masses, gm, g, raw_k, y, orientation = case_data
    value = residual(masses, g, raw_k, y, orientation, gm, floor)
    return all(component.sign() == 0 for component in value)


def test_default_and_equal_mass_fixtures_cancel_exactly():
    for case in (launch(), launch(masses=(1, 1, 1), heights=(1, 2))):
        data = _data(case)
        assert all(any(component for component in triple) for triple in data[5:8])
        assert _is_zero_residual(data)


def test_default_and_reversed_rate_launches_are_hits():
    assert classify(*launch()) == "hit"
    assert classify(*launch(rate_factor=-1)) == "hit"


def test_local_scale_detects_a_hit_with_larger_tilt(monkeypatch):
    case = launch(tilt=F(1, 10**43), rate_factor=1)
    assert _is_zero_residual(_data(case))
    assert classify(*case) == "hit"
    monkeypatch.setattr("b_high_binding._local_violation", lambda *args: False)
    assert classify(*case) is None


def test_even_larger_tilt_is_inconclusive_at_first_order():
    case = launch(tilt=F(1, 10**23))
    assert _is_zero_residual(_data(case))
    assert classify(*case) is None
