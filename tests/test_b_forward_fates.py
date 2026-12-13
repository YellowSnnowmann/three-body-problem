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
        1799: ("departure", 640, 66500, 0),
    }
    assert fates._selected(None) == (829, 350, 317, 1991, 1769, 1390, 1639, 1799)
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
    departures = list(fates.scan_departures())
    assert [n for n, _ in departures] == [1991, 1769, 1390, 1799]
    for number, (bits, steps, elapsed, result) in departures:
        assert fates.FATES[number] == ("departure", bits, steps, result.leaver)
        assert elapsed > 0
        assert result.speed > 0
        assert fates.FLOOR < result.pair_min < result.pair_max
        assert result.far_min > fates.FLOOR
        assert result.spin_loss > 0

    number, (bits, steps, elapsed, result) = departures[-1]
    assert (number, bits, steps, elapsed, result) == (
        1799,
        640,
        66500,
        F(1856612404888485, 68719476736),
        fates.b_departure.Departure(
            0,
            F(
                284028375167305291834261321038835482850479544551897963894317,
                1606938044258990275541962092341162602522202993782792835301376,
            ),
            F(
                1553807711474622494321014611891152806810460725124191662123205,
                803469022129495137770981046170581301261101496891396417650688,
            ),
            F(
                10295054097316393453410540428948148261082758042213720107591453,
                803469022129495137770981046170581301261101496891396417650688,
            ),
            F(
                1774477019802037213502380408048734527908193666639542433027549893,
                14462442398330912479877658831070463422699826944045135517712384,
            ),
            F(
                35481534432091839572215897626835531556805103973785298295,
                1606938044258990275541962092341162602522202993782792835301376,
            ),
        ),
    )
