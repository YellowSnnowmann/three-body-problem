"""Finite exact interval covers for the return-symbol survivor set."""

import sys
from fractions import Fraction as F
from itertools import pairwise
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1] / "three_bodies"
sys.path.insert(0, str(HERE))

import b_survivor_cover as cover  # noqa: E402


def test_resolution_cutoff_tail_cluster_and_depth() -> None:
    assert cover.survivor_cover(1, 1, F(1, 16), 1) == cover.SurvivorCover(1, 2, 0)
    # At Q=8: N=1, the tail costs 33 and shell 0 costs 5.
    assert cover.survivor_cover(1, 1, F(1, 16), 8) == cover.SurvivorCover(8, 38, 2)


def test_synthetic_bounds_grow_subquadratically_on_sampled_scales() -> None:
    rows = [cover.survivor_cover(1, 1, F(1, 100), Q) for Q in (64, 256, 1024)]
    assert all(a.count < b.count for a, b in pairwise(rows))
    assert all(F(row.count, row.Q**2) < F(1, 5) for row in rows)
    assert all(a.count * b.Q**2 > b.count * a.Q**2 for a, b in pairwise(rows))
    assert [row.max_generations for row in rows] == [2, 3, 4]


def test_rejects_invalid_constants_and_float_inputs() -> None:
    with pytest.raises(ValueError, match="positive integers"):
        cover.survivor_cover(0, 1, F(1, 100), 10)
    with pytest.raises(ValueError, match="positive integer"):
        cover.survivor_cover(1, 1, F(1, 100), 0)
    with pytest.raises(TypeError, match="Fraction"):
        cover.survivor_cover(1, 1, 0.01, 10)
    with pytest.raises(ValueError, match="0 < r < 1"):
        cover.survivor_cover(1, 1, 1, 10)
    with pytest.raises(ValueError, match=r"8\*A\*r"):
        cover.survivor_cover(1, 1, F(1, 8), 10)
