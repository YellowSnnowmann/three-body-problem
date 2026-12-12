"""Arithmetic exclusion of rational states on the large orbits of note 42."""

import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "three_bodies"))

from b_level_radicals import audit, rank, shapes


def test_rank_counts_independent_generators():
    assert rank([1, 9, F(4, 9)]) == 0
    assert rank([2, 3, 6]) == 2
    assert rank([2, 3, F(6, 5)]) == 3
    with pytest.raises(ValueError):
        rank([2, 3.0])
    with pytest.raises(ValueError):
        shapes([1, 2, 3], [1, 1, 1], False)


def test_shape_candidates_and_degree_divisors():
    ranks, counts, divisors = audit()
    assert Counter(ranks.values()) == {3: 194, 2: 1}
    assert ranks[1694] == 2
    assert Counter(counts.values()) == {1: 129, 2: 62, 3: 1, 4: 2}
    assert Counter(divisors.values()) == {4: 19, 2: 1}
    assert divisors[1694, (0, 2)] == 2
