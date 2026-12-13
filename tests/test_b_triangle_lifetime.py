"""Time bounds for the launches in note 162.

The comparison of graph error with clearance time is a hand join.
No outside source is used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_triangle_lifetime import lifetime
from test_b_triangle_delayed import GRAVITY, _near_graph_rows
from test_b_triangle_refine import _rows


def test_time_bounds_include_roundoff_and_series_tail():
    rows = _rows(0, F(1, 10))
    assert lifetime(rows, 1, F(1, 3), 1) is None
    lower, upper = lifetime(rows, 2, F(1, 3), 1)
    assert 129 < lower < upper < 144


def test_small_mismatch_delays_first_violation():
    times = []
    for order in (2, 3):
        _, rows = _near_graph_rows(order)
        lower, upper = lifetime(rows, order, GRAVITY, 1)
        assert 0 < lower < upper
        times.append((lower, upper))
    assert 130 < times[0][0] < times[0][1] < 146
    assert 267 < times[1][0] < times[1][1] < 285


def test_missing_time_guarantee():
    rows = _rows(F(1, 2), F(1, 2))
    assert lifetime(rows, 2, F(1, 3), 1) is None
    assert lifetime(rows, 2, F(1, 3), 2) is None
    with pytest.raises(ValueError, match="order"):
        lifetime(rows, 0, F(1, 3), 1)
