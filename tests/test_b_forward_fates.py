"""Light checks for the exact forward-fate replay catalog."""

import sys
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_forward_fates as fates


def test_recorded_fates_and_independent_draw_selection():
    assert fates.FATES == {
        829: ("hit", 480, 41787, (0, 1)),
        350: ("departure", 480, 48750, 2),
        317: ("hit", 480, 97083, (0, 2)),
        1991: ("departure", 384, 45000, 2),
        1769: ("departure", 480, 51750, 2),
        1390: ("departure", 480, 48750, 2),
        1639: ("hit", 480, 73915, (0, 2)),
    }
    assert fates._selected(None) == (829, 350, 317, 1991, 1769, 1390, 1639)
    assert fates._selected(350) == (350,)


def test_hit_certificate_requires_strict_bound_below_floor():
    box = SimpleNamespace(least=F(1, 2000), most=F(1, 1500))
    assert fates._strict_hit(((0, 1), box), 829) == (
        (0, 1),
        F(1, 2000),
        F(1, 1500),
    )
    box.most = fates.FLOOR
    with pytest.raises(ArithmeticError, match="strict distance bound"):
        fates._strict_hit(((0, 1), box), 829)


def test_recorded_departure_bounds():
    """Check the exact scan table. Only the slow replay recomputes the motion."""
    assert [n for n, _ in fates.scan_departures()] == [1991, 1769, 1390]
    for number, (bits, steps, elapsed, result) in fates.scan_departures():
        assert fates.FATES[number] == ("departure", bits, steps, result.leaver)
        assert elapsed > 0
        assert result.speed > 0
        assert fates.FLOOR < result.pair_min < result.pair_max
        assert result.far_min > fates.FLOOR
        assert result.spin_loss > 0
