"""Exact refinement tests for the Euler phase boundary in note 138."""

import sys
from fractions import Fraction as F
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_euler_phase as phase
import b_euler_phase_jet as jet
import b_euler_refine as refine_module

E = F(1, 10**40)
T = F(1, 2)
H = F(1, 100)
DENOMINATOR = 10**66
LOWER_SLOPE = F(
    -854116054271090717484823164025587768122953458730794199689718346054,
    DENOMINATOR,
)
UPPER_SLOPE = F(
    -854116054271090717484823164025587768122953458730794199689718326054,
    DENOMINATOR,
)


def test_existing_exit_signs_still_hold_away_from_the_boundary():
    assert refine_module.refine(E, T, H, -1, 10**40) == "hit"
    assert refine_module.refine(E, T, H, 1, 10**40) == "escape"
    assert phase.quick_exit(E, T, H, -1) == "hit"
    assert phase.quick_exit(E, T, H, 1) == "escape"
    assert jet.quadratic_exit(E, T, H, -1) == "hit"
    assert jet.quadratic_exit(E, T, H, 1) == "escape"


def test_refinement_resolves_slopes_too_close_for_the_earlier_exits():
    assert phase.quick_exit(E, T, H, LOWER_SLOPE) is None
    assert phase.quick_exit(E, T, H, UPPER_SLOPE) is None
    assert jet.quadratic_exit(E, T, H, LOWER_SLOPE) is None
    assert jet.quadratic_exit(E, T, H, UPPER_SLOPE) is None
    assert refine_module.refine(E, T, H, LOWER_SLOPE, 210) == "hit"
    assert refine_module.refine(E, T, H, UPPER_SLOPE, 210) == "escape"


def test_coarse_refinement_can_leave_the_near_boundary_unresolved():
    assert refine_module.refine(E, T, H, LOWER_SLOPE, 12) is None


@pytest.mark.parametrize("bits", (0, -1))
def test_refinement_requires_positive_bit_count(bits):
    with pytest.raises(ValueError):
        refine_module.refine(E, T, H, LOWER_SLOPE, bits)


@pytest.mark.parametrize("bits", (True, 1.5, "12"))
def test_refinement_rejects_non_integer_bit_count(bits):
    with pytest.raises(TypeError):
        refine_module.refine(E, T, H, LOWER_SLOPE, bits)


@pytest.mark.parametrize(
    "args",
    (
        (F(0), T, H, LOWER_SLOPE),
        (F(1, 10**39), T, H, LOWER_SLOPE),
        (E, F(1, 3), H, LOWER_SLOPE),
        (E, T, F(0), LOWER_SLOPE),
        (E, T, H, F(3)),
    ),
)
def test_refinement_rejects_parameters_outside_the_margin_domain(args):
    with pytest.raises(ValueError):
        refine_module.refine(*args, 210)


@pytest.mark.parametrize("index", range(4))
def test_refinement_rejects_float_inputs(index):
    args = [E, T, H, LOWER_SLOPE]
    args[index] = 0.5
    with pytest.raises(TypeError):
        refine_module.refine(*args, 210)
