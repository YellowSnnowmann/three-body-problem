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
    }
    assert fates._selected(None) == (829, 350, 317, 1991)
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
