"""Physical inputs and the exits of note 138, with an exact spin correction."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_cone as cone
import b_euler_jet
import b_euler_space
from b_euler_phase import MASSES, SHAPE, XI, launch
from b_euler_refine import _ceil_log, refine_rows


def _spatial(offset, speed):
    ratio = cone.SHAPE_INERTIA / cone.INERTIA
    return [
        (
            m,
            ((x + w * offset) / 484, 0, 0),
            (0, 22 * x, 22 * (w - ratio * x * offset) * speed),
        )
        for m, x, w in zip(MASSES, XI, SHAPE, strict=True)
    ]


@pytest.mark.parametrize("coefficient, outcome", [(0, "escape"), (-10, "hit")])
def test_out_of_plane_velocity_can_reverse_the_radial_verdict(coefficient, outcome):
    speed = F(1, 10**40)
    rows = _spatial(coefficient * speed**2, speed)
    assert cone.classify(rows) is None
    assert b_euler_jet.classify(rows) is None
    assert b_euler_space.classify(rows) is None
    assert refine_rows(rows, 12) is None
    assert refine_rows(rows, 280) == outcome


def test_orbit_and_planar_perturbations():
    assert refine_rows(_spatial(0, 0), 12) == "stay"
    for slope, outcome in [(-1, "hit"), (1, "escape")]:
        rows = launch(F(1, 10**41), F(1, 2), F(1, 100), slope)
        assert refine_rows(rows, 160) == outcome


def test_domain():
    with pytest.raises(ValueError):
        refine_rows(_spatial(0, 1), 100)
    with pytest.raises(TypeError):
        refine_rows(_spatial(0, 0), 2.0)
    with pytest.raises(ValueError):
        refine_rows(_spatial(0, 0), 0)


def test_exact_logarithmic_horizon():
    for p in range(1, 33):
        for q in range(1, 33):
            k = _ceil_log(F(p, q))
            assert F(2) ** (k - 1) < F(p, q) <= F(2) ** k
