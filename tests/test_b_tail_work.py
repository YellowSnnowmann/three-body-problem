"""Exact instantaneous Kepler-energy derivative signs for the three-body tail."""

import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_tail_work as tail


def _collinear_rows(velocities):
    return [(F(1), (F(x), F(0)), (F(v), F(0))) for x, v in zip((0, 1, 3), velocities, strict=True)]


def test_exact_collinear_examples_include_both_signs_and_equalities():
    # For the ordered positions 0, 1, 3, the third-body tidal accelerations
    # on pairs 01, 02, 12 have signs +, -, +.
    assert tail.initial_signs(_collinear_rows((0, 1, 3))) == (1, -1, 1)
    assert tail.initial_signs(_collinear_rows((0, -1, -3))) == (-1, 1, -1)
    assert tail.initial_signs(_collinear_rows((0, 0, 1))) == (0, -1, 1)
    assert tail.initial_signs(_collinear_rows((7, 7, 7))) == (0, 0, 0)


def test_signs_are_invariant_under_common_translation_and_velocity():
    rows = _collinear_rows((0, 1, 3))
    shift = (F(13, 7), F(-9, 4))
    drift = (F(-5, 3), F(11, 8))
    moved = [
        (
            mass,
            tuple(x + dx for x, dx in zip(place, shift, strict=True)),
            tuple(v + dv for v, dv in zip(velocity, drift, strict=True)),
        )
        for mass, place, velocity in rows
    ]
    assert tail.initial_signs(moved) == tail.initial_signs(rows) == (1, -1, 1)


def test_rejects_inexact_inputs_and_coincident_positions():
    rows = _collinear_rows((0, 1, 3))
    inexact = list(rows)
    inexact[0] = (1.0, rows[0][1], rows[0][2])
    with pytest.raises(TypeError):
        tail.initial_signs(inexact)

    coincident = [*rows]
    coincident[1] = (coincident[1][0], coincident[0][1], coincident[1][2])
    with pytest.raises(ValueError):
        tail.initial_signs(coincident)


def test_initial_sign_zero_counts_for_all_195_draws():
    assert tail.sample_counts() == Counter({0: 195, 1: 0, 2: 0, 3: 0})
