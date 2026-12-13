"""Exact clearance checks for the near-circular triangle margins in note 159.

The connection from the scalar clearance to the geometric hit is a hand join
in note 159. No outside sources are used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import b_high_binding
from test_b_triangle_refine import _rows


def test_triangle_margin_refines_near_circular_cases(monkeypatch):
    b = F(999999, 1000000)
    for c in (F(1), F(-1, 2)):
        for reflection in (1, -1):
            rows = _rows(b, c, reflection)
            assert b_high_binding.classify(rows, F(1, 3), 1) == "hit"
            with monkeypatch.context() as patch:
                patch.setattr(b_high_binding, "_clearance_violation", lambda *args: False)
                assert b_high_binding.classify(rows, F(1, 3), 1) is None


def test_clearance_violation_compares_both_sides_and_equality_exactly():
    k = [(F(3, 4), F(1))]
    variance = F(1)

    assert b_high_binding._clearance_violation([(F(1, 2), F(1))], k, variance)
    assert b_high_binding._clearance_violation([(F(1, 2) + F(1, 5000), F(1))], k, variance)
    assert not b_high_binding._clearance_violation([(F(1, 2) + F(1, 2500), F(1))], k, variance)
