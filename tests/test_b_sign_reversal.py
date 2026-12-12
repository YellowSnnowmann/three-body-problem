"""Check both energy signs and the comparison bounds of note 43."""

import sys
from dataclasses import replace
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_sign_reversal as signs


def test_two_signs_change_on_the_way_to_the_turn():
    x, y, z, w = signs.check(signs.records())
    assert 784 < x.time < 785 and 793 < y.time < 794
    assert x.radius.lo > 11 * x.gap.hi
    assert x.kepler.lo > 0 > y.kepler.hi and x.margin.hi < 0 < y.margin.lo
    assert x.radius.hi < y.radius.lo < z.radius.lo < w.radius.lo
    assert all(s.speed.lo > 0 for s in (x, y, z, w))


def test_reject_other_draw_or_displaced_observation():
    boxes = signs.records()
    boxes[0]["number"] = 554
    with pytest.raises(ArithmeticError, match="four draw 1181"):
        signs.check(boxes)
    boxes = signs.records()
    boxes[1]["time"] = "795"
    with pytest.raises(ArithmeticError, match="time to turn"):
        signs.check(boxes)
    boxes = signs.records()
    boxes[-1]["time"] = "100000"
    with pytest.raises(ArithmeticError, match="overlap"):
        signs.check(boxes)


def test_reject_excess_spin_loss_or_excess_binding():
    boxes = signs.records()
    x, _, _, w = signs.check(boxes)
    trip = signs.sample.verify(boxes[-1])
    rows = signs.any_start_map.draw("litmas", 1181)
    with pytest.raises(ArithmeticError, match="outer angular momentum"):
        signs._descent(rows, x, w, replace(trip, spin_loss=F(1, 100)))
    with pytest.raises(ArithmeticError, match="re-entry"):
        signs._descent(rows, x, w, replace(trip, binding_back=signs.kept._Iv(F(1, 1000))))


def test_perturbed_family_of_many_outward_reversals():
    m = F(985, 4704) * F(8, 17) ** 2 - F(115, 2352) * F(15, 17) ** 2 - F(1, 200)
    assert signs.reversal_count(10**8) == 550798
    for scale in (10**8 + 1, 10**9, 10**120):
        assert signs.reversal_count(scale) == m * scale**2 // 60_000_000
    for scale in (False, 10**8 - 1, 1e8):
        with pytest.raises(ValueError):
            signs.reversal_count(scale)
