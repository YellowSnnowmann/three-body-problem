"""Finite modular checks of the polar sum in note 177. The link to the clock is by hand."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_axis_weights import conjectured_residue, legendre_values, residue


@pytest.mark.parametrize("masses", [(1, 1, 1), (1, 2, 3), (2, 3, 5), (1, 3, 4)])
@pytest.mark.parametrize("prime", [11, 13, 17, 19, 23])
def test_three_contributions_match_closed_conjecture(masses, prime):
    assert residue(*masses, prime) == conjectured_residue(*masses, prime)


def test_legendre_values_and_endpoint_conventions():
    values = legendre_values(11)
    assert values[0] == values[-1] == 10
    assert values[1:4] == (6, 8, 5)


def test_non_good_primes_and_mass_parameters_are_rejected():
    with pytest.raises(ValueError, match="prime"):
        residue(1, 2, 3, 15)
    with pytest.raises(ValueError, match="prime"):
        residue(1, 2, 3, 7)
    with pytest.raises(ValueError, match="mass parameters"):
        residue(1, 2, 11, 11)
    with pytest.raises(ValueError, match="denominator"):
        residue(F(1, 11), 2, 3, 11)
