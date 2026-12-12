"""Full half-period quadrature and checks of the enclosures in note 31."""

import sys
from fractions import Fraction as F
from itertools import pairwise
from math import ceil, floor
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_work_zeros as work


def test_verified_sign_regions():
    rows = work.certify_zeros()
    assert len(rows) == 30
    assert all(x[1] == y[0] for x, y in pairwise(rows))
    for start, stop, component, lo, hi in (
        (0, 50, 3, 20590, 115494),
        (50, 950, 2, 266, 27734),
        (950, 1650, 3, -8618, -272),
        (1650, 2550, 2, -1357, -114),
        (2550, 3142, 3, 324, 1578),
    ):
        ranges = [row[component] for row in rows if start <= row[0] < row[1] <= stop]
        assert floor(1000 * min(x for x, _ in ranges)) == lo
        assert ceil(1000 * max(x for _, x in ranges)) == hi


def test_grid_cannot_skip_a_sign_boundary(monkeypatch):
    edges = tuple(v for v in work.phase_grid() if v != 950)
    monkeypatch.setattr(work, "phase_grid", lambda: edges)
    with pytest.raises(ArithmeticError, match="sign region"):
        work.certify_zeros()


def test_rejects_inexact_or_invalid_phases():
    with pytest.raises(TypeError):
        work.enclose(0, 0.1)
    with pytest.raises(ValueError):
        work.enclose(F(1, 2), 0)
