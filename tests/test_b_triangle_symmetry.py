"""Permutation checks for the triangle graph residual in note 161.

The mass-weighted shape basis changes under permutations; this test checks
that its squared residual norm still has a common rational enclosure. No
outside source is used.
"""

import sys
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import b_triangle_graph
from test_b_triangle_refine import _rows


def _square_bounds(bounds):
    lo, hi = bounds
    square_lo = F(0) if lo <= 0 <= hi else min(lo**2, hi**2)
    return square_lo, max(lo**2, hi**2)


def _squared_norm_bounds(residual):
    squared = tuple(_square_bounds(component) for component in residual)
    return sum(lo for lo, _ in squared), sum(hi for _, hi in squared)


def test_unequal_mass_triangle_graph_is_permutation_invariant():
    raw_rows = _rows(0, F(1, 10))
    rows = tuple((mass, *row[1:]) for mass, row in zip((1, 2, 3), raw_rows, strict=True))
    norm_bounds = []

    for permutation in permutations(range(3)):
        permuted = tuple(rows[index] for index in permutation)
        assert b_triangle_graph.classify(permuted, 2, F(1, 6), 1) == "hit"
        norm_bounds.append(_squared_norm_bounds(b_triangle_graph.residual(permuted, 2, F(1, 6), 1)))

    common_lower = max(lower for lower, _ in norm_bounds)
    common_upper = min(upper for _, upper in norm_bounds)
    assert common_lower <= common_upper
