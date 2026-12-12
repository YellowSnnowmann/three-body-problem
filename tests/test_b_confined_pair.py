"""Exact component and matching hypotheses for note 92.

I read the tests in b_match_level. The physical bound and existence of
other motions on the level are hand joins to notes 41, 42 and 92.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))
from b_confined_pair import diameter
from b_match_level import levels
from b_return_graph import verify_rank
from what_could_be_kept_map import energy


def _example():
    gap, speed = F(51, 50000), F(623, 20)
    return [
        (F(989, 1000), (-gap / 990, 0), (0, -speed / 990)),
        (F(1, 1000), (989 * gap / 990, 0), (0, 989 * speed / 990)),
        (F(1, 100), (F(1, 10), 0), (0, F(16, 5))),
    ]


def test_inaccessible_match():
    rows = _example()
    binding = -energy(rows)
    assert F(533248, 10**6) < binding.lo <= binding.hi < F(533249, 10**6)
    pair, other, _ = levels(rows)
    assert pair.pair == (0, 1) and pair.b.hi < F(1, 1000)
    assert other.pair == (0, 2) and other.qualifies()
    assert other.b.lo > F(9, 1000) and other.h_min.lo > 41
    assert F(5532, 10000) < diameter(rows) < F(5533, 10000)
    # The separated component is node 0. Allow every transition inside
    # its complement, including an arbitrary number of marked returns.
    edges = [(0, 0, False), (1, 1, False), (1, 1, True)]
    assert verify_rank(2, 0, edges, (0, None))
    assert not verify_rank(2, 1, edges, (0, None))


def test_no_diameter_claim_without_component_and_binding_tests():
    rows = _example()
    assert diameter(rows, floor=F(1, 2000)) is None
    assert diameter(rows[::-1]) is None
    assert diameter([(m, x, (0, 0)) for m, x, _ in rows]) is None
    assert diameter(rows, floor=F(1, 500)) is None
    with pytest.raises(TypeError):
        diameter(rows, floor=0.001)
