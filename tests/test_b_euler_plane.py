"""Exact velocity and position planes for the Euler family in note 147.

The physical interpretation and graph estimates are hand joins to notes
138 and 147. No external sources were used.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_coordinates
import b_euler_phase
import b_euler_phase_jet
import b_euler_plane
from b_euler_phase import INERTIA, SECOND_INERTIA

E1 = (1, 0, 0, 0)
E2 = (0, 1, 0, 0)
E3 = (0, 0, 1, 0)
E4 = (0, 0, 0, 1)


def test_degree_four_criterion_on_coordinate_planes():
    assert not b_euler_plane.degree_four(E1, E4)
    assert not b_euler_plane.degree_four(E2, E3)
    assert b_euler_plane.degree_four(E3, E4)
    assert b_euler_plane.degree_four(E1, E2)
    assert not b_euler_plane.degree_four((0, 0, 0, 0), E2)
    assert not b_euler_plane.degree_four(E1, E1)


def test_standard_velocity_plane_agrees_with_note_146_launch():
    n = 10**60
    e = F(1, n)
    t = F(2, 3) + F(1, n + 1)
    h = F(1, 100) - F(1, n + 3)
    slope = b_euler_phase_jet.critical_slope(e)
    cosine = (1 - t**2) / (1 + t**2)
    sine = 2 * t / (1 + t**2)
    x = e * cosine
    p = e * sine
    a = SECOND_INERTIA / INERTIA * h**2 * (1 + slope**2)
    y = p * (1 - a) / (1 + a)
    u = 2 * p * h * slope / (1 + a)
    w = 2 * p * h / (1 + a)

    assert b_euler_plane.launch(x, y, u, w, E3, E4) == b_euler_coordinates.launch(x, y, u, w)
    assert b_euler_plane.launch(x, y, u, w, E3, E4) == b_euler_phase.launch(e, t, h, slope)


def test_position_plane_both_fates_preserve_spin_and_noncollinearity():
    n = 10**60
    w = F(1, n)
    for u, fate in ((w, "escape"), (-w, "hit")):
        rows = b_euler_plane.launch(0, 0, u, w, E1, E2)
        assert b_euler_plane.classify(0, 0, u, w, E1, E2) == fate

        angular_momentum = sum(
            mass * (position[0] * velocity[1] - position[1] * velocity[0])
            for mass, position, velocity in rows
        )
        assert angular_momentum == INERTIA / 22

        first, second, third = (position for _, position, _ in rows)
        area = (second[0] - first[0]) * (third[1] - first[1]) - (second[1] - first[1]) * (
            third[0] - first[0]
        )
        assert area != 0


def test_plane_api_rejects_float_and_malformed_inputs():
    with pytest.raises(TypeError):
        b_euler_plane.launch(0.0, 0, 0, 0, E1, E2)
    with pytest.raises(TypeError):
        b_euler_plane.degree_four((1.0, 0, 0, 0), E2)
    with pytest.raises(ValueError):
        b_euler_plane.launch(-1, 0, 0, 0, E1, E2)
    with pytest.raises(ValueError):
        b_euler_plane.launch(0, 0, 0, 0, (1, 0, 0), E2)
