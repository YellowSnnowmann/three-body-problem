"""Launch comparisons for the two real candidates in note 163.

Strict convexity, existence on both branches and the weak floor along the
resulting motions are hand joins to note 163. No outside sources are used.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_triangle_coordinates import coordinates
from b_triangle_graph import residual
from test_b_triangle_delayed import FLOOR, GRAVITY, _near_graph_rows


def test_initial_bounds_for_two_real_survivors():
    a, rows = _near_graph_rows(3)
    orientation, h, x, y, w, _ = coordinates(rows, GRAVITY, FLOOR, 640)
    assert orientation == 1
    assert h.lo > 1
    assert max(abs(t - 1 - a) for t in (h.square().lo, h.square().hi)) < a / 1000
    assert max(abs(x.lo), abs(x.hi)) < a / 1000
    u = y / h
    assert 99 * a / 1000 < u.lo <= u.hi < 101 * a / 1000
    assert sum(max(abs(z.lo), abs(z.hi)) for z in w) < 51 * a / 1000
    bounds = residual(rows, 3, GRAVITY, FLOOR)
    assert sum(max(abs(lo), abs(hi)) for lo, hi in bounds) < 2 * a**3
