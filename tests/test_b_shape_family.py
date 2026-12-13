"""Exact tests for the rational-subspace cutoff in note 134."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_shape_family import binding_cutoff


def _basis(rank):
    return tuple(tuple(int(i == j) for j in range(8)) for i in range(rank))


def _row_operated_basis(rank):
    rows = [list(row) for row in _basis(rank)]
    for index in range(rank - 1):
        rows[index][index + 1] += 2
    return tuple(tuple(row) for row in rows)


@pytest.mark.parametrize("rank", (1, 2, 3, 4))
def test_unequal_mass_cutoff_is_positive_small_and_row_space_invariant(rank):
    basis = _basis(rank)
    cutoff = binding_cutoff((1, 2, 3), 1, 1, basis)
    assert isinstance(cutoff, F)
    assert 0 < cutoff <= F(1, 10**40)
    assert binding_cutoff((1, 2, 3), 1, 1, _row_operated_basis(rank)) == cutoff


def test_large_plucker_height_does_not_increase_the_cutoff():
    simple = _basis(1)
    large_height = ((1, 10**30, 0, 0, 0, 0, 0, 0),)
    ordinary = binding_cutoff((1, 2, 3), 1, 1, simple)
    restrictive = binding_cutoff((1, 2, 3), 1, 1, large_height)
    assert isinstance(ordinary, F) and isinstance(restrictive, F)
    assert restrictive <= ordinary


def test_quadratic_frequency_with_exceptional_rank_four():
    rank3 = binding_cutoff((1, 1, 1), F(2, 3), 1, _basis(3))
    rank4 = binding_cutoff((1, 1, 1), F(2, 3), 1, _basis(4))
    assert isinstance(rank3, F) and rank3 > 0
    assert rank4 is None


@pytest.mark.parametrize("rank", (1, 2))
def test_frequency_square_class_three_allows_only_low_ranks(rank):
    cutoff = binding_cutoff((1, 1, 1), 1, 1, _basis(rank))
    assert isinstance(cutoff, F) and cutoff > 0


@pytest.mark.parametrize("rank", (3, 4))
def test_frequency_square_class_three_rejects_high_ranks(rank):
    assert binding_cutoff((1, 1, 1), 1, 1, _basis(rank)) is None


def test_outside_mass_condition_is_inapplicable():
    assert binding_cutoff((1, 2, 100), 1, 1, _basis(2)) is None


def test_height_four_family_containing_equilateral_rotation():
    basis = (
        (2, 0, 1, 0, 0, 0, 0, 0),
        (0, 0, 0, 1, 0, 0, 0, 0),
        (0, 0, 0, 0, 0, 2, 0, 1),
        (0, 0, 0, 0, 0, 0, 1, 0),
    )
    cutoff = binding_cutoff((1, 2, 3), 1, 1, basis)
    assert F(1, 10**264) < cutoff < F(1, 10**263)
