"""Exact planar starts for note 158.

The Taylor enclosure, clearance and eventual strict-hit implications are
hand joins to note 158. No outside sources are used.
"""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_high_binding import classify
from b_triangle_refine import refine_rows


def _rows(b, c, reflection=1):
    h, scale = F(1, 10**41), 10**105
    u = F(isqrt(3 * scale**2), 2 * scale)
    s = F(isqrt(2 * scale**2), 2 * scale)
    rows = []
    for x, y in ((0, 0), (1, 0), (F(1, 2), u)):
        q = ((1 + h + c * h) * x, reflection * (1 + h - c * h) * y)
        v = (
            -(1 - h / 2) * y - (b + s * c) * h * x,
            reflection * ((1 - h / 2) * x - (b - s * c) * h * y),
        )
        rows.append((1, q, v))
    return rows


@pytest.mark.parametrize("reflection", [1, -1])
@pytest.mark.parametrize("b,c,count", [(F(19, 20), 1, 1), (F(99, 100), F(-1, 2), 2)])
def test_finite_steps_resolve_earlier_undecided_cases(b, c, count, reflection):
    rows = _rows(b, c, reflection)
    gravity = F(1, 3)
    assert classify(rows, gravity, 1) is None
    assert refine_rows(rows, count - 1, gravity, 1) is None
    assert refine_rows(rows, count, gravity, 1) == "hit"


def test_refinement_checks_domain_and_exact_types():
    rows = _rows(F(19, 20), 1)
    with pytest.raises(TypeError):
        refine_rows(rows, 1, 1 / 3, 1)
    with pytest.raises(ValueError, match="step"):
        refine_rows(rows, -1, F(1, 3), 1)
    with pytest.raises(ValueError, match="binding"):
        refine_rows(rows, 0, F(1, 3), F(1, 2))
    with pytest.raises(ValueError, match="mass"):
        refine_rows([(100, *rows[0][1:]), *rows[1:]], 0, F(1, 3), 1)
    assert refine_rows(rows, 0, F(1, 3), 2) == "hit"
