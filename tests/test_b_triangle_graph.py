"""Exact graph tests for note 161.

The projected force and the analytic bound on all discarded terms are
hand joins to notes 160 and 161. No external sources are used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_high_binding import classify as earlier
from b_triangle_graph import _graph, classify, residual
from b_triangle_refine import refine_rows
from test_b_triangle_refine import _rows

G = F(1, 3)


@pytest.mark.parametrize("reflection", [1, -1])
def test_quadratic_mismatch_after_seven_inconclusive_steps(reflection):
    rows = _rows(0, F(1, 10), reflection)
    assert earlier(rows, G, 1) is None
    assert refine_rows(rows, 7, G, 1) is None
    assert classify(rows, 1, G, 1) is None
    assert classify(rows, 2, G, 1) == "hit"
    quadratic = residual(rows, 2, G, 1)
    cubic = residual(rows, 3, G, 1)
    for (lo, hi), (a, b), lower in zip(quadratic, cubic, (-4167, 109012), strict=True):
        assert lower < lo * 10**88 <= hi * 10**88 < lower + 1
        assert lo < a <= b < hi
        assert (b - a) * 10**20 < hi - lo


def test_equal_mass_quadratic_coefficients():
    # H₂ = (alpha X - Y/2) w - (5/12)(1-ialpha) conjugate(w)².
    real, imag = _graph((F(1),) * 3, 1, 240, 2)
    for poly, index, sign in [
        (real, (0, 0, 2, 0), -1),
        (real, (0, 0, 0, 2), 1),
        (imag, (0, 0, 1, 1), 2),
    ]:
        value = poly[index]
        assert value.lo <= sign * F(5, 12) <= value.hi
    for poly, index, factor in [
        (real, (1, 0, 1, 0), 1),
        (imag, (1, 0, 0, 1), 1),
        (real, (0, 0, 1, 1), F(5, 6)),
        (imag, (0, 0, 2, 0), F(5, 12)),
    ]:
        value = poly[index]
        assert 0 < value.lo**2 <= F(1, 2) * factor**2 <= value.hi**2
    for poly, index in [(real, (0, 1, 1, 0)), (imag, (0, 1, 0, 1))]:
        value = poly[index]
        assert value.lo <= -F(1, 2) <= value.hi


def test_screen_and_order():
    rows = _rows(0, F(1, 10))
    assert classify(rows, 1, G, 2) == "hit"
    with pytest.raises(ValueError, match="screen"):
        residual(rows, 1, G, 2)
    for func in classify, residual:
        for order in 0, True, F(3, 2):
            with pytest.raises(ValueError, match="order"):
                func(rows, order, G, 1)
        with pytest.raises(ValueError, match="binding"):
            func(rows, 2, G, F(1, 2))
        with pytest.raises(TypeError):
            func(rows, 2, 1 / 3, 1)
