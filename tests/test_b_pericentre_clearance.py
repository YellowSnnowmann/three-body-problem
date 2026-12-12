"""Exact examples for the pericentre clearance classification in note 103.

Joins by reading: note 103's energy and pericentre argument. The hand proof
and its global conclusion are not checked here. No outside sources are used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_pericentre_clearance as clearance


def _rows(n, U, D):
    T = 2 * n**2
    q = 1 + F(1, T**3)
    u = 1 + F(U, T**3)
    outer_radius = F(T, 2)
    outer_speed = F(2, n) * (1 + F(D, T**2))
    return [
        (F(1, 2), (-q / 2, F(0)), (F(0), -u / 2)),
        (F(1, 2), (q / 2, F(0)), (F(0), u / 2)),
        (F(1), (outer_radius, F(0)), (F(0), outer_speed)),
    ]


def _shift_to_3d(rows):
    position_shift = (F(7), F(-11), F(5))
    velocity_shift = (F(3, 5), F(-2, 7), F(9, 11))
    return [
        (
            mass,
            (position[0] + position_shift[0], position[1] + position_shift[1], position_shift[2]),
            (velocity[0] + velocity_shift[0], velocity[1] + velocity_shift[1], velocity_shift[2]),
        )
        for mass, position, velocity in rows
    ]


def test_bounded_until_breach_exact_clearance_and_permutation_invariance():
    n = 10**161
    slack = F(1, 2)
    T = 2 * n**2
    P = F(T)
    gap = slack / P**3
    expected_diameter = 16 * 10 / gap
    rows = _rows(n, F(15, 2), 0)
    result = clearance.classify(rows, gravity=1, cutoff=1, slack=slack)

    assert result == {
        "kind": "bounded_until_breach",
        "pair": (0, 1),
        "diameter": expected_diameter,
    }
    shuffled = _shift_to_3d(rows[2:] + rows[:2])
    assert clearance.classify(shuffled, gravity=1, cutoff=1, slack=slack) == {
        "kind": "bounded_until_breach",
        "pair": (1, 2),
        "diameter": expected_diameter,
    }


def test_hit_and_hit_or_escape_exact_boundaries():
    n = 10**161
    assert clearance.classify(_rows(n, F(-1, 2), F(15, 128)), cutoff=1) == {
        "kind": "hit",
        "pair": (0, 1),
    }
    assert clearance.classify(_rows(n, F(-1, 2), F(1, 8)), cutoff=1) == {
        "kind": "hit_or_escape",
        "pair": (0, 1),
    }


def test_energy_failure_small_H_and_inexact_inputs_are_rejected():
    n = 10**161
    assert clearance.classify(_rows(n, F(15, 2), F(1, 8)), cutoff=1) is None
    assert clearance.classify(_rows(2, F(15, 2), 0), cutoff=1) is None

    rows = _rows(n, F(15, 2), 0)
    with pytest.raises(TypeError):
        clearance.classify(rows, cutoff=1, slack=0.5)
    inexact_rows = [*rows]
    inexact_rows[0] = (0.5, rows[0][1], rows[0][2])
    with pytest.raises(TypeError):
        clearance.classify(inexact_rows, cutoff=1)


def test_polar_spin_projection_changes_the_test_at_equal_distances():
    # Length and mass units are d. The inner spin points along the first axis.
    n = 10**161
    T = 2 * n**2
    d = F(1, 1000)
    q = d * (1 + F(1, T**3))
    u = 1 - F(6, T**3)
    speed = F(2, n) * (1 + F(15, 128 * T**2))
    pair = [(d / 2, (0, 0, -q / 2), (0, u / 2, 0)), (d / 2, (0, 0, q / 2), (0, -u / 2, 0))]
    along = [*pair, (d, (d * T / 2, 0, 0), (0, speed, 0))]
    across = [*pair, (d, (0, d * T / 2, 0), (-speed, 0, 0))]
    assert clearance.classify(along)["kind"] == "hit_or_escape"
    assert clearance.classify(across)["kind"] == "hit"


def test_exact_slack_range():
    rows = _rows(10**161, F(15, 2), 0)
    assert clearance.classify(rows, cutoff=1, slack=F(1, 10**80)) is None
    for invalid in [0, -1, F(3, 2)]:
        with pytest.raises(ValueError):
            clearance.classify(rows, cutoff=1, slack=invalid)
