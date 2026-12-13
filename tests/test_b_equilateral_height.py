"""Exact denominator and radical-threshold checks for equilateral height."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_equilateral_height as height

Q = ((F(1, 7), F(-2, 5)), (F(3, 7), F(-1, 5)), (F(-1, 7), F(4, 5)))
V = ((F(2, 9), F(1, 6)), (F(7, 9), F(-1, 3)), (F(-1, 9), F(5, 6)))
D = F(1, 2)


@pytest.mark.parametrize(
    ("gm", "expected_denominator", "expected_power"),
    [
        (F(1, 8), 315, 2),  # Ω² = 1
        (F(3, 8), 945, 2),  # Ω² = 3
        (F(1, 4), 630, 4),  # Ω² = 2
    ],
)
def test_grid_bound_denominators_and_all_square_classes(gm, expected_denominator, expected_power):
    denominator, power, minimum = height.grid_bound(Q, V, gm, D)
    assert denominator == expected_denominator
    assert power == expected_power
    assert minimum == F(1, (2 * expected_denominator) ** expected_power)


def test_grid_bound_ignores_common_translation_and_accepts_padded_planar_inputs():
    gm = F(3, 8)
    original = height.grid_bound(Q, V, gm, D)
    q_shift, v_shift = (F(11, 3), F(-5, 7)), (F(-2, 9), F(13, 4))
    shifted_q = tuple(tuple(x + y for x, y in zip(row, q_shift, strict=True)) for row in Q)
    shifted_v = tuple(tuple(x + y for x, y in zip(row, v_shift, strict=True)) for row in V)
    padded_q = tuple((*row, F(0)) for row in Q)
    padded_v = tuple((*row, F(0)) for row in V)
    shifted_padded_q = tuple((*row, F(0)) for row in shifted_q)
    shifted_padded_v = tuple((*row, F(0)) for row in shifted_v)

    assert height.grid_bound(shifted_q, shifted_v, gm, D) == original
    assert height.grid_bound(padded_q, padded_v, gm, D) == original
    assert height.grid_bound(shifted_padded_q, shifted_padded_v, gm, D) == original


def test_violation_uses_strict_cutoffs_on_both_power_branches():
    gm = F(1, 8)
    denominator, power, minimum = height.grid_bound(Q, V, gm, D)
    assert power == 2
    boundary = F(1, 2000 * denominator)
    below = boundary * (1 - F(1, 10**8))
    above = boundary * (1 + F(1, 10**8))
    assert height.violation(Q, V, gm, D, ((below, 1),))
    assert not height.violation(Q, V, gm, D, ((boundary, 1),))
    assert not height.violation(Q, V, gm, D, ((above, 1),))

    gm = F(1, 4)
    denominator, power, minimum = height.grid_bound(Q, V, gm, D)
    assert power == 4
    low, high = F(0), F(1)
    while high - low > F(1, 10**40):
        middle = (low + high) / 2
        if 10**11 * middle**3 < minimum:
            low = middle
        else:
            high = middle
    assert height.violation(Q, V, gm, D, ((low, 1),))
    assert not height.violation(Q, V, gm, D, ((high, 1),))


def test_rejects_bad_dimensions_nonplanar_data_and_inexact_values():
    with pytest.raises(ValueError):
        height.grid_bound(Q[:2], V, 1, D)
    with pytest.raises(ValueError):
        height.grid_bound(Q, ((0, 0), (1, 0, 0), (0, 1)), 1, D)
    with pytest.raises(ValueError):
        height.grid_bound(Q, V, 1, 0)
    with pytest.raises(ValueError):
        height.grid_bound(Q, V, 0, D)

    nonplanar = ((0, 0, 1), (1, 0, 0), (0, 1, 0))
    with pytest.raises(ValueError):
        height.grid_bound(nonplanar, ((0, 0, 0),) * 3, 1, D)
    inexact_q = ((0.0, 0), *Q[1:])
    with pytest.raises(TypeError):
        height.grid_bound(inexact_q, V, 1, D)
    with pytest.raises(TypeError):
        height.grid_bound(Q, V, 1.0, D)
    with pytest.raises(TypeError):
        height.violation(Q, V, 1, D, ((0.1, 1),))
