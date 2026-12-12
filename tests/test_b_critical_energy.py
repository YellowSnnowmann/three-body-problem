"""Exact critical-energy comparisons at the rotating Euler configuration."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_critical_energy import compare
from b_euler_exit import MASSES, _vectors


def _rows(scale=F(1), offset=F(0), translation=(0, 0, 0), boost=(0, 0, 0)):
    x, _ = _vectors()
    return [
        _row(mass, position, index, scale, offset, translation, boost)
        for index, (mass, position) in enumerate(zip(MASSES, x, strict=True))
    ]


def _row(mass, position, index, scale, offset, translation, boost):
    velocity = (0, position, 0)
    position = scale * position + (offset if index == 2 else 0)
    coordinates = (position, 0, 0)
    return (
        mass,
        tuple(a + b for a, b in zip(coordinates, translation, strict=True)),
        tuple(a + b for a, b in zip(velocity, boost, strict=True)),
    )


def test_rotating_euler_shape_is_equality():
    assert compare(_rows()) == 0


def test_tiny_position_perturbations_have_both_signs():
    epsilon = F(1, 10**6)
    assert compare(_rows(offset=epsilon)) == -1
    assert compare(_rows(scale=1 + epsilon)) == 1


def test_irrational_gaps_are_enclosed_until_sign_is_decided():
    rows = [
        (F(1), (F(0), F(0), F(0)), (F(0), F(0), F(0))),
        (F(1), (F(1), F(0), F(0)), (F(0), F(0), F(0))),
        (F(1), (F(0), F(1), F(0)), (F(0), F(0), F(0))),
    ]
    assert compare(rows) == 1


def test_very_small_irrational_gap_does_not_make_a_zero_lower_bound():
    epsilon = F(1, 10**50)
    rows = [
        (F(1), (F(0), F(0), F(0)), (F(0), F(0), F(0))),
        (F(1), (epsilon, F(0), F(0)), (F(0), F(1), F(0))),
        (F(1), (F(0), epsilon, F(0)), (F(0), F(0), F(1))),
    ]
    assert compare(rows) == 1


def test_translation_and_boost_do_not_change_the_comparison():
    base = _rows()
    moved = _rows(translation=(F(7, 3), F(-5, 2), F(11)), boost=(F(13), F(-17, 5), F(19, 7)))
    assert compare(base) == compare(moved) == 0


def test_requires_exact_three_dimensional_input():
    bad = _rows()
    bad[0] = (MASSES[0], (0.0, 0, 0), (0, 0, 0))
    with pytest.raises(TypeError, match="integers or fractions"):
        compare(bad)
