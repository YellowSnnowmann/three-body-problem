"""Exact Plücker-coordinate checks for the hand family-height join."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_family_height import plucker_height


def test_known_primitive_plucker_height():
    rows = (
        (F(1, 2), F(1, 3), 0, 0, 0, 0, 0, 0),
        (0, F(1, 4), F(1, 5), 0, 0, 0, 0, 0),
    )
    # The nonzero minors are 1/8, 1/10, 1/15. Clearing and primitive
    # normalization gives 15, 12, 8.
    assert plucker_height(rows) == 15


def test_rational_basis_changes_preserve_height():
    rows = (
        (F(1, 2), F(1, 3), 0, 0, 0, 0, 0, 0),
        (0, F(1, 4), F(1, 5), 0, 0, 0, 0, 0),
    )
    first, second = rows
    changed = (
        tuple(2 * x + 3 * y for x, y in zip(first, second, strict=True)),
        tuple(-x + 2 * y for x, y in zip(first, second, strict=True)),
    )
    assert plucker_height(changed) == plucker_height(rows)
    assert plucker_height(tuple(tuple(F(7, 11) * x for x in row) for row in rows)) == 15


@pytest.mark.parametrize("size", (1, 2, 3, 4))
def test_standard_independent_rows(size):
    rows = tuple(tuple(int(column == row) for column in range(8)) for row in range(size))
    assert plucker_height(rows) == 1


def test_rejects_dependent_rows_bad_dimensions_and_inexact_values():
    with pytest.raises(ValueError, match="independent"):
        plucker_height(((1, 0, 0, 0, 0, 0, 0, 0),) * 2)
    with pytest.raises(ValueError):
        plucker_height(())
    with pytest.raises(ValueError):
        plucker_height(((1,) * 8,) * 5)
    with pytest.raises(ValueError):
        plucker_height(((1, 2, 3),))
    with pytest.raises(TypeError):
        plucker_height(((1, 2, 3, 4, 5, 6, 7, 0.5),))
    with pytest.raises(TypeError):
        plucker_height(((True, 0, 0, 0, 0, 0, 0, 0),))
