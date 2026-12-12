"""Cross-check the packed rank against explicit Taylor convolutions and elimination."""

import sys
from fractions import Fraction
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_orbit_jets as jets
import b_polynomial_rank as ranks
from any_start_map import draw


@pytest.mark.parametrize("number, degree, order", [(376, 2, 93), (1772, 3, 65), (1102, 1, 18)])
def test_packed_elimination_matches_plain_arithmetic(number, degree, order):
    rows = draw("litmas", number)
    p, roots, _, matrix = jets.jet_matrix(rows, degree, order)
    series = jets._jets(rows, p, roots, order)
    assert ranks.jet_rank(series, degree, p) == jets._rank(matrix, p)


def test_dense_packed_convolution_and_repeated_columns():
    p, n = 65539, 37
    # Dense high digits stress the carry bound. The first series is a local
    # coordinate since its linear coefficient is a unit, so its powers span.
    series = [[p - 1] * n] * 2
    assert ranks.jet_rank(series, 8, p) == 9
    with pytest.raises(ValueError, match="reduced"):
        ranks.jet_rank([[0, p]], 2, p)


def test_centre_angular_momentum_ignores_drift():
    rows = [(Fraction(1, 3), [i, 4], [2, 3]) for i in range(3)]
    assert not ranks.nonzero_spin(rows)
    rows[0][2][1] += 1
    assert ranks.nonzero_spin(rows)


@pytest.mark.parametrize("number, d, degree, rank", [(1320, 3, 4, 1550), (1772, 2, 6, 2508)])
def test_named_start(number, d, degree, rank):
    result = ranks.certify(number)
    assert (result.dimension, result.degree, result.rank) == (d, degree, rank)
    assert result.prime > result.order + 1
