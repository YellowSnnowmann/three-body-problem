"""Exact shape and signed-energy checks for the note 140 grazing census.

The relation between the energy conjugates and the long-run sample is a hand
join in note 140. The seeded generator uses floats only to select its exact
rational inputs.
"""

import sys
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))
import any_start_map
import b_grazing_conjugate
import b_spins_map
from b_level_radicals import rank
from what_could_be_kept_map import PAIRS, _Iv, energy

_PLANAR = (
    89,
    98,
    192,
    262,
    317,
    341,
    376,
    415,
    726,
    799,
    816,
    979,
    1098,
    1101,
    1171,
    1185,
    1278,
    1394,
    1484,
    1500,
    1505,
    1561,
    1743,
    1772,
    1777,
    1783,
    1798,
    1916,
    1944,
    1987,
)
_NONPOSITIVE_E = {
    (220, (0, 2)),
    (726, (1, 2)),
    (882, (0, 1)),
    (1484, (0, 2)),
    (1557, (0, 1)),
    (1783, (0, 2)),
    (1916, (0, 2)),
}


def _squared_gaps(rows):
    return tuple(
        sum((x - y) ** 2 for x, y in zip(rows[i][1], rows[j][1], strict=True)) for i, j in PAIRS
    )


def _is_rational_square(value):
    return (
        isqrt(value.numerator) ** 2 == value.numerator
        and isqrt(value.denominator) ** 2 == value.denominator
    )


def test_rank_dimension_and_pair_e_signs_for_all_195_starts():
    fates = b_spins_map.fates()
    assert len(fates) == 195
    ranks, dimensions, nonpositive = {}, {}, set()
    rational_gaps = []

    for number in sorted(fates):
        rows = any_start_map.draw("litmas", number)
        dimensions[number] = len(rows[0][1])
        squares = _squared_gaps(rows)
        ranks[number] = rank(squares)
        rational_gaps.extend(
            (number, pair, square)
            for pair, square in zip(PAIRS, squares, strict=True)
            if _is_rational_square(square)
        )

        energy_ball = energy(rows)
        for i, j in PAIRS:
            eccentricity = F(1) + energy_ball * F(1, 500) / (rows[i][0] * rows[j][0])
            assert eccentricity.lo > 0 or eccentricity.hi < 0
            if eccentricity.hi < 0:
                nonpositive.add((number, (i, j)))

    assert Counter(ranks.values()) == {3: 194, 2: 1}
    assert ranks[1694] == 2
    assert all(value == 3 for number, value in ranks.items() if number != 1694)
    assert Counter(dimensions.values()) == {2: 30, 3: 165}
    assert tuple(number for number in sorted(dimensions) if dimensions[number] == 2) == _PLANAR
    assert nonpositive == _NONPOSITIVE_E
    assert sum(dimensions[number] == 2 for number, _ in nonpositive) == 4
    assert sum(dimensions[number] == 3 for number, _ in nonpositive) == 3

    # One exception: sample 1694 has a rational 0-1 gap; all other gaps are irrational.
    assert rational_gaps == [(1694, (0, 1), F(1565001, 1000000))]


def test_positive_conjugate_census_for_all_195_starts():
    fates = b_spins_map.fates()
    results = {
        number: b_grazing_conjugate.positive_conjugate(any_start_map.draw("litmas", number))
        for number in sorted(fates)
    }
    assert len(results) == 195
    assert all(type(result) is bool and result for result in results.values())


def test_rational_three_four_five_triangle_has_no_positive_conjugate():
    rows = (
        (F(1), (F(0), F(0)), (F(0), F(0))),
        (F(1), (F(3), F(0)), (F(0), F(0))),
        (F(1), (F(0), F(4)), (F(0), F(0))),
    )
    assert energy(rows).hi < 0
    assert all(_is_rational_square(value) for value in _squared_gaps(rows))
    assert not b_grazing_conjugate.positive_conjugate(rows)


def test_dependent_nonrational_distance_classes_can_have_positive_conjugate():
    rows = (
        (F(1), (F(0), F(0), F(0)), (F(0), F(0), F(0))),
        (F(1), (F(-5), F(-4), F(-3)), (F(0), F(0), F(0))),
        (F(1), (F(2), F(-2), F(-2)), (F(0), F(0), F(0))),
    )
    squares = _squared_gaps(rows)
    assert squares == (F(50), F(12), F(54))
    assert rank(squares) == 2
    assert all(not _is_rational_square(value) for value in squares)
    assert energy(rows).hi < 0
    assert b_grazing_conjugate.positive_conjugate(rows)


def test_pole_equality_is_excluded_for_all_positive_pair_eccentricities():
    d = F(1, 1000)
    signs = Counter()
    positive_pairs = 0
    for number in sorted(b_spins_map.fates()):
        rows = any_start_map.draw("litmas", number)
        masses = tuple(row[0] for row in rows)
        total = sum(masses)
        spin_squared = b_spins_map.total_spin_squared(rows)
        energy_ball = energy(rows)
        for i, j in PAIRS:
            mi, mj = masses[i], masses[j]
            pair_mass = mi * mj
            e = _Iv(1) + energy_ball * F(1, 500) / pair_mass
            if e.hi <= 0:
                continue
            assert e.lo > 0
            positive_pairs += 1

            pair_total = mi + mj
            reduced = pair_mass / pair_total
            far_reduced = pair_total * (total - pair_total) / total
            asymmetry = (mi - mj) / pair_total
            e_squared = e.square()
            expression = (
                25
                * asymmetry**2
                * (1 + e)
                * (4 + 3 * e_squared).square()
                * (spin_squared / (pair_total * d) - reduced**2 * (1 + e))
                - 16 * (far_reduced * total / pair_total) ** 2 * (1 - e).square() * (e + 4).square()
            )
            assert expression.lo > 0 or expression.hi < 0
            signs["positive" if expression.lo > 0 else "negative"] += 1

    assert positive_pairs == 578
    assert signs == {"positive": 556, "negative": 22}


def test_positive_conjugate_rejects_collisions_and_float_inputs():
    collision = (
        (F(1), (F(0), F(0)), (F(0), F(0))),
        (F(1), (F(0), F(0)), (F(0), F(0))),
        (F(1), (F(1), F(0)), (F(0), F(0))),
    )
    with pytest.raises(ValueError, match="coincident"):
        b_grazing_conjugate.positive_conjugate(collision)

    inexact = (
        (F(1), (0.5, F(0)), (F(0), F(0))),
        (F(1), (F(1), F(0)), (F(0), F(0))),
        (F(1), (F(0), F(1)), (F(0), F(0))),
    )
    with pytest.raises(TypeError, match="integer or Fraction"):
        b_grazing_conjugate.positive_conjugate(inexact)
